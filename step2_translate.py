import os
import sys
import time
import json
import argparse
import re
from pathlib import Path


# 1. 输入：step1 生成的英文纯文本
INPUT_FILE = r"E:\study\语音识别\项目四\llm_course_pipeline\output\01_english_plain.txt"

# 2. 输出目录（产物会写到这里）
OUTPUT_DIR = r"E:\study\语音识别\项目四\llm_course_pipeline\output"

# 3. step3 用的 1000 字片段输出位置
EXCERPT_FILE = r"E:\study\语音识别\项目四\llm_course_pipeline\output\02_chinese_1000.txt"


DEEPSEEK_API_KEY  = "ollama"                         # Ollama 本地不需要真实 key，随便填
DEEPSEEK_BASE_URL = "http://localhost:11434/v1"      # Ollama OpenAI 兼容接口
DEEPSEEK_MODEL    = "qwen3:4b"                       # 本地已拉的模型名（2026-06-17 确认）

# 每次翻译的段落数（避免单次请求 token 超限）
CHUNK_SIZE = 15   # 每批 15 段（约 400-600 词）


# ─── 专业术语对照表（保证翻译一致性） ───────────────────────────────
TERM_MAP = {
    "Transformer": "Transformer",
    "transformer": "Transformer",
    "attention": "注意力机制",
    "self-attention": "自注意力机制",
    "token": "Token",
    "tokenization": "分词（Tokenization）",
    "embedding": "嵌入向量（Embedding）",
    "pre-training": "预训练",
    "fine-tuning": "微调（Fine-tuning）",
    "GPT": "GPT",
    "BERT": "BERT",
    "autoregressive": "自回归",
    "language model": "语言模型",
    "large language model": "大语言模型（LLM）",
    "prompt": "提示词（Prompt）",
    "few-shot": "少样本（Few-shot）",
    "zero-shot": "零样本（Zero-shot）",
    "perplexity": "困惑度（Perplexity）",
    "softmax": "Softmax",
    "layer normalization": "层归一化（Layer Norm）",
    "gradient descent": "梯度下降",
    "loss function": "损失函数",
    "cross-entropy": "交叉熵损失",
    "neural network": "神经网络",
    "dataset": "数据集",
    "benchmark": "基准测试",
    "inference": "推理",
    "hallucination": "幻觉（Hallucination）",
}


# ─── 翻译/润色 prompt 模板 ───────────────────────────────────────────
def build_translate_prompt(en_text: str) -> str:
    """
    极简翻译 prompt（适配本地 4B 小模型）：
    - 1.5B 模型测试表明：6 条规则 + 长 prompt 会导致模型"任务理解失败"
    - 4B 模型虽然强一些，但保留极简 prompt 仍能获得更稳定、更快的翻译
    - 术语对照直接嵌在规则里，避免大段术语表干扰模型判断
    """
    return f"""请将以下斯坦福大学 CS324《大语言模型》课程讲稿片段翻译为简体中文。

要求：
- 专业术语按以下对照翻译（首次出现保留英文）：Transformer→Transformer、attention→注意力机制、self-attention→自注意力机制、token→Token、embedding→嵌入向量、pre-training→预训练、fine-tuning→微调、large language model→大语言模型（LLM）、perplexity→困惑度、softmax→Softmax
- 去除"um, uh, like, you know, basically, actually"等口语语气词
- 英文长句拆分为 80 字以内的中文短句，方便朗读
- 段与段之间空一行
- 直接输出中文翻译，不要任何解释或前缀

原文：
{en_text}
"""


def build_polish_prompt(zh_text: str) -> str:
    return f"""你是一位专业的中文课程讲稿编辑，负责将翻译稿优化为适合 TTS 语音合成的配音稿。

## 优化任务
对以下中文翻译稿进行配音优化处理。

## 优化要求
1. **语音节奏**：每句话控制在 30-50 字，过长的句子在语义断点处分割
2. **停顿标记**：在段落之间插入 `[停顿]` 标记（TTS 引擎会在此处暂停）
3. **重点强调**：关键概念（如 Transformer、注意力机制）前可加"我们今天要介绍的是"等过渡语
4. **连贯性**：段落之间添加适当的衔接词（"接下来"、"因此"、"值得注意的是"）
5. **去除重复**：删去明显重复的表达
6. **保留专业性**：不要过度口语化，保持学术课程的严谨感

## 待优化的翻译稿
{zh_text}

## 输出格式
直接输出优化后的配音稿，`[停顿]` 标记单独占一行。
"""


# ─── 工具函数 ────────────────────────────────────────────────────────
def load_english_segments(filepath: str) -> list:
    """读取英文纯文本，按行分段（过滤空行）"""
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f.readlines()]
    return [l for l in lines if l]


def chunk_segments(segments: list, chunk_size: int) -> list:
    return [segments[i:i+chunk_size] for i in range(0, len(segments), chunk_size)]


def strip_think_tags(text: str) -> str:
    """
    剥离 qwen3 等思考模型输出的 <think>...</think> 推理过程
    qwen3 默认会先输出推理块再输出正式答案，TTS 稿不需要这块内容
    """
    # 去掉完整的 <think>...</think> 块（支持跨行）
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    # 兜底：去掉未闭合的 <think> 块（极少见）
    text = re.sub(r'<think>.*$', '', text, flags=re.DOTALL)
    return text.strip()


def call_deepseek(client, prompt: str, max_retries: int = 3) -> str:
    """调用 DeepSeek / Ollama API，带重试机制 + think 标签剥离"""
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model=DEEPSEEK_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=4096,
            )
            raw = response.choices[0].message.content.strip()
            return strip_think_tags(raw)
        except Exception as e:
            err_str = str(e)
            if "rate limit" in err_str.lower() or "429" in err_str:
                wait = 2 ** attempt * 5
                print(f"  [WARN] 触发速率限制，等待 {wait}s 后重试...")
                time.sleep(wait)
            elif attempt < max_retries - 1:
                print(f"  [WARN] API 调用失败（尝试 {attempt+1}/{max_retries}）：{e}")
                time.sleep(3)
            else:
                raise RuntimeError(f"API 调用失败（已重试 {max_retries} 次）：{e}")
    return ""


def count_chinese_chars(text: str) -> int:
    return len(re.findall(r'[\u4e00-\u9fff]', text))


def extract_1000_chars(text: str, target: int = 1000) -> str:
    """从中文文本中截取约 target 个汉字的片段（从开头截取，在句号处断开）"""
    clean = re.sub(r'\[.*?\]', '', text)
    clean = re.sub(r'\n+', '\n', clean).strip()

    chars = 0
    result = []
    for line in clean.split('\n'):
        line = line.strip()
        if not line:
            continue
        result.append(line)
        chars += count_chinese_chars(line)
        if chars >= target:
            break

    return '\n\n'.join(result)


# ─── 主流程 ──────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Step2: LLM 翻译 + 文字优化")
    parser.add_argument("--input",   default=INPUT_FILE,       help="英文纯文本绝对路径")
    parser.add_argument("--api_key", default=DEEPSEEK_API_KEY, help="DeepSeek API Key")
    parser.add_argument("--skip_translate", action="store_true",
                        help="跳过翻译（直接对 02_chinese_raw.md 做润色）")
    args = parser.parse_args()

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 检查依赖
    try:
        from openai import OpenAI
    except ImportError:
        print("[ERROR] 缺少 openai 包，请运行：pip install openai")
        sys.exit(1)

    # 检查 API Key（Ollama 本地模式不需要有效 key）
    api_key = args.api_key
    if not api_key:
        print("[ERROR] API Key 为空，Ollama 本地模式填 'ollama' 即可")
        sys.exit(1)

    client = OpenAI(api_key=api_key, base_url=DEEPSEEK_BASE_URL)

    # ─────────────────────────────────────────────
    # 阶段一：翻译
    # ─────────────────────────────────────────────
    raw_zh_path = os.path.join(OUTPUT_DIR, "02_chinese_raw.md")

    if not args.skip_translate:
        if not os.path.exists(args.input):
            print(f"[ERROR] 找不到输入文件：{args.input}")
            print("  请先运行 step1_transcribe.py")
            sys.exit(1)

        print(f"[STEP 1/3] 读取英文转写文件：{args.input}")
        segments = load_english_segments(args.input)
        chunks   = chunk_segments(segments, CHUNK_SIZE)
        print(f"  共 {len(segments)} 段，分 {len(chunks)} 批翻译（每批 {CHUNK_SIZE} 段）")

        all_zh_parts = []
        for idx, chunk in enumerate(chunks):
            en_block = "\n".join(chunk)
            prompt   = build_translate_prompt(en_block)
            print(f"  翻译第 {idx+1}/{len(chunks)} 批...", end="", flush=True)
            t0 = time.time()
            zh_block = call_deepseek(client, prompt)
            elapsed  = time.time() - t0
            han_n    = count_chinese_chars(zh_block)

            # 0 汉字兜底：模型偶发任务理解失败，自动用更短 prompt 重试 1 次
            if han_n == 0 and idx < len(chunks) - 1:
                print(f" ✗ 0 汉字，简化 prompt 重试...", end="", flush=True)
                short_prompt = f"请把以下英文翻译为中文（保留专业术语，删去 um/uh/like 等口语词）：\n\n{en_block}"
                t1 = time.time()
                zh_block = call_deepseek(client, short_prompt)
                elapsed  = time.time() - t1
                han_n    = count_chinese_chars(zh_block)
                print(f" 重试后 {han_n} 汉字", end="", flush=True)

            print(f" 完成（{elapsed:.1f}s，{han_n} 汉字）")
            all_zh_parts.append(zh_block)
            if idx < len(chunks) - 1:
                time.sleep(1)

        raw_zh_text = "\n\n---\n\n".join(all_zh_parts)
        with open(raw_zh_path, "w", encoding="utf-8") as f:
            f.write("# 斯坦福 CS324 大语言模型课程 — 第一讲 中文翻译\n\n")
            f.write("> 翻译模型：DeepSeek，仅作学习用途\n\n---\n\n")
            f.write(raw_zh_text)
        zh_char_count = count_chinese_chars(raw_zh_text)
        print(f"\n[OK] 原始翻译已保存：{raw_zh_path}（{zh_char_count} 汉字）")

    else:
        print(f"[SKIP] 跳过翻译，直接读取：{raw_zh_path}")
        with open(raw_zh_path, "r", encoding="utf-8") as f:
            raw_zh_text = f.read()

    # ─────────────────────────────────────────────
    # 阶段二：TTS 配音稿优化（本地小模型跳过，直接用翻译原文）
    # ─────────────────────────────────────────────
    # deepseek-r1:1.5b 上下文仅 4096 token，润色 prompt 本身就占 ~300 token，
    # 加上内容必然超限。对于本地小模型，直接把翻译原文当 TTS 稿使用，效果足够。
    print(f"\n[STEP 2/3] TTS 配音稿处理（本地模型模式：跳过 LLM 润色，直接清理格式）...")

    # 清理 markdown 符号，只保留纯中文段落
    clean_lines = []
    for line in raw_zh_text.split("\n"):
        line = line.strip()
        # 跳过标题行、分隔线、引用行
        if not line or line.startswith("#") or line.startswith(">") or line == "---":
            continue
        # 去掉 markdown 粗体 **...**
        line = re.sub(r'\*+([^*]+)\*+', r'\1', line)
        clean_lines.append(line)

    tts_md_text = "\n\n".join(clean_lines)

    tts_path = os.path.join(OUTPUT_DIR, "02_chinese_tts.md")
    with open(tts_path, "w", encoding="utf-8") as f:
        f.write("# 斯坦福 CS324 大语言模型课程 — 第一讲 TTS 配音稿\n\n")
        f.write("> 本文件为直接翻译版（本地模型模式，未经 LLM 润色）\n\n---\n\n")
        f.write(tts_md_text)
    print(f"[OK] TTS 配音稿已保存：{tts_path}（{count_chinese_chars(tts_md_text)} 汉字）")

    # ─────────────────────────────────────────────
    # 阶段三：截取 ~1000 字用于声音克隆
    # ─────────────────────────────────────────────
    print(f"\n[STEP 3/3] 截取 ~1000 字配音片段...")
    excerpt = extract_1000_chars(tts_md_text, target=1000)
    excerpt_char_count = count_chinese_chars(excerpt)

    with open(EXCERPT_FILE, "w", encoding="utf-8") as f:
        f.write(excerpt)
    print(f"[OK] 1000 字片段已保存：{EXCERPT_FILE}（实际 {excerpt_char_count} 汉字）")

    print(f"\n{'='*50}")
    print("  翻译完成！")
    print(f"  01 英文转写  → {INPUT_FILE}")
    print(f"  02 中文翻译  → {raw_zh_path}")
    print(f"  03 TTS 配音稿 → {tts_path}")
    print(f"  04 1000字片段 → {EXCERPT_FILE}")
    print(f"{'='*50}")
    print(f"\n下一步（在自己电脑运行）：python step3_voice_clone.py")


if __name__ == "__main__":
    main()
