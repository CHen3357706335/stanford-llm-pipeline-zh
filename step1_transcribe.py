"""
步骤 1：使用 Whisper 模型将斯坦福 LLM 课程音频转写为英文文字
基于 speech_trans_text 目录已有的 Whisper 推理引擎

使用方式：
    python step1_transcribe.py
    python step1_transcribe.py --model small --device cpu
    python step1_transcribe.py --model medium --device cuda

输出：
    output/01_english_raw.md    — 带时间戳的英文原始转写
    output/01_english_plain.txt — 纯文本（供步骤2使用）
    output/01_english_raw.json  — 原始 JSON（调试用）
"""

import sys
import os
import argparse
import json
import shutil

# ╔════════════════════════════════════════════════════════════════════╗
# ║          路径配置（全部用绝对路径，修改这里即可）                  ║
# ╚════════════════════════════════════════════════════════════════════╝

# 1. speech_trans_text 源码目录（Whisper 推理引擎所在）
WHISPER_SRC = r"E:\study\语音识别\项目四\speech_trans_text"

# 2. 输入：音频文件绝对路径
AUDIO_PATH = r"E:\study\语音识别\项目四\llm_course_pipeline\斯坦福llm01.m4a"

# 3. 输出目录（产物会写到这里）
OUTPUT_DIR = r"E:\study\语音识别\项目四\llm_course_pipeline\output"

# 4. Whisper 模型缓存目录（首次运行会下载到这）
MODEL_DIR = r"E:\study\语音识别\项目四\llm_course_pipeline\whisper_models"

# 5. ffmpeg 候选位置（按优先级查找，完全不依赖系统 PATH）
FFMPEG_CANDIDATES = [
    r"E:\study\语音识别\项目四\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe",
    r"E:\study\语音识别\项目四\llm_course_pipeline\ffmpeg-8.1-essentials_build\bin\ffmpeg.exe",
    r"C:\Windows\System32\ffmpeg.exe",
    r"C:\ffmpeg\bin\ffmpeg.exe",
    r"D:\ffmpeg\bin\ffmpeg.exe",
]

# ╔════════════════════════════════════════════════════════════════════╗
# ║                          模型配置                                  ║
# ╚════════════════════════════════════════════════════════════════════╝

MODEL_SIZE = "medium"          # tiny / base / small / medium / large-v2
# DEVICE 会在 import torch 之后真正赋值（见下方）

# LLM 课程专业术语提示（提升专业词汇识别率）
INITIAL_PROMPT = (
    "This is a Stanford University lecture on large language models. "
    "Keywords: Transformer, attention, token, tokenization, embedding, "
    "GPT, BERT, fine-tuning, pre-training, neural network, gradient descent, "
    "softmax, layer normalization, self-attention, cross-entropy, perplexity, "
    "autoregressive, masked language model, prompt engineering, few-shot learning."
)


# ─── 路径生效：把 speech_trans_text 加入搜索路径 ────────────────────────
if not os.path.isdir(WHISPER_SRC):
    print(f"[ERROR] speech_trans_text 目录不存在：{WHISPER_SRC}")
    sys.exit(1)
sys.path.insert(0, WHISPER_SRC)

import torch                                  # noqa: E402  必须在 sys.path.insert 后
from init_model import load_model             # noqa: E402
from transcribe import transcribe             # noqa: E402

# 真正判断设备（在 import torch 之后）
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


# ─── ffmpeg 查找 ───────────────────────────────────────────────────────
def find_ffmpeg():
    """按候选位置 + PATH 顺序查找 ffmpeg.exe，找到返回绝对路径"""
    for p in FFMPEG_CANDIDATES:
        if os.path.isfile(p):
            return p
    p = shutil.which("ffmpeg")
    return p


def ensure_ffmpeg():
    """确保 ffmpeg 可用：找到则把它的目录临时加到当前进程 PATH"""
    ffmpeg = find_ffmpeg()
    if ffmpeg is None:
        print("[ERROR] 没找到 ffmpeg.exe！")
        print("  解决（二选一）：")
        print(f"    1) 把 ffmpeg.exe 放到 {FFMPEG_CANDIDATES[0]}")
        print("    2) 把 ffmpeg.exe 拷贝到 C:\\Windows\\System32\\")
        sys.exit(1)
    ffmpeg_dir = os.path.dirname(ffmpeg)
    os.environ["PATH"] = ffmpeg_dir + os.pathsep + os.environ.get("PATH", "")
    print(f"[OK] ffmpeg 找到：{ffmpeg}")
    return ffmpeg


# ─── 工具函数 ──────────────────────────────────────────────────────────
def format_time(seconds: float) -> str:
    """秒 → HH:MM:SS"""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def segments_to_markdown(segments: list) -> str:
    """segments → 带时间戳的 Markdown"""
    lines = [
        "# 斯坦福 CS324 大语言模型课程 — 第一讲 英文原始转写\n",
        f"> 音频文件：`{os.path.basename(AUDIO_PATH)}`\n",
        "> 转写模型：OpenAI Whisper\n\n",
        "---\n",
    ]
    for seg in segments:
        start = format_time(seg['start'])
        end = format_time(seg['end'])
        text = seg['text'].strip()
        if not text:
            continue
        lines.append(f"**[{start} → {end}]**\n\n{text}\n\n")
    return "".join(lines)


# ─── 主流程 ────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Step1: Whisper 语音转写")
    parser.add_argument("--audio", default=AUDIO_PATH, help="音频文件绝对路径")
    parser.add_argument("--model", default=MODEL_SIZE, help="Whisper 模型大小")
    parser.add_argument("--device", default=DEVICE, help="cuda / cpu")
    args = parser.parse_args()

    # 0. 检查 ffmpeg
    print("[STEP] 检查 ffmpeg...")
    ensure_ffmpeg()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(MODEL_DIR, exist_ok=True)

    # 1. 检查音频文件
    if not os.path.exists(args.audio):
        print(f"[ERROR] 音频文件不存在：{args.audio}")
        sys.exit(1)
    print(f"[INFO] 音频文件：{args.audio}")
    print(f"[INFO] 使用设备：{args.device.upper()}")

    # 2. 加载 Whisper 模型
    print(f"\n[STEP] 加载 Whisper {args.model} 模型（首次运行会自动下载）...")
    try:
        model = load_model(
            name=args.model,
            device=args.device,
            download_root=MODEL_DIR,
        )
        print(f"[OK] 模型加载成功，设备：{next(model.parameters()).device}")
    except Exception as e:
        print(f"[ERROR] 模型加载失败：{e}")
        print("  提示：检查网络，或手动下载 .pt 文件放到 whisper_models 目录")
        sys.exit(1)

    # 3. 转写
    print(f"\n[STEP] 开始转写音频...")
    try:
        result = transcribe(
            model=model,
            audio=args.audio,
            language="en",
            initial_prompt=INITIAL_PROMPT,
            verbose=True,
            beam_size=5,
            temperature=0.0,
            condition_on_previous_text=True,
            no_speech_threshold=0.6,
            compression_ratio_threshold=2.4,
            fp16=True if args.device == "cuda" else False,
        )
    except Exception as e:
        print(f"\n[ERROR] 转写失败：{e}")
        print("  常见原因：")
        print("    1. m4a 格式 → 需要 ffmpeg（脚本会自动找，但路径要对）")
        print("    2. 显存不足 → 换 small 模型，或 --device cpu")
        sys.exit(1)

    # 4. 保存输出（全部用绝对路径）
    segments = result["segments"]
    full_text = result["text"].strip()

    md_path = os.path.join(OUTPUT_DIR, "01_english_raw.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(segments_to_markdown(segments))
    print(f"\n[OK] 带时间戳 Markdown：{md_path}")

    txt_path = os.path.join(OUTPUT_DIR, "01_english_plain.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        for seg in segments:
            text = seg["text"].strip()
            if text:
                f.write(text + "\n")
    print(f"[OK] 纯文本：{txt_path}")

    json_path = os.path.join(OUTPUT_DIR, "01_english_raw.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            {"text": full_text, "segments": segments, "language": result["language"]},
            f, ensure_ascii=False, indent=2,
        )
    print(f"[OK] 原始 JSON：{json_path}")

    # 5. 统计
    total_chars = len(full_text)
    total_segs = len([s for s in segments if s["text"].strip()])
    duration = segments[-1]["end"] if segments else 0
    print(f"\n{'='*50}")
    print(f"  转写完成！")
    print(f"  音频时长  ：{format_time(duration)}")
    print(f"  有效段数  ：{total_segs}")
    print(f"  总字符数  ：{total_chars}")
    print(f"{'='*50}")
    print(f"\n下一步：运行 python step2_translate.py")


if __name__ == "__main__":
    main()
