"""
步骤 3：使用 CosyVoice 进行声音克隆，将中文配音稿转换为你自己的声音

【在自己电脑上运行！需要 GPU，显存 ≥ 3GB】

使用方式：
    python step3_voice_clone.py
    python step3_voice_clone.py --ref_audio D:\my_voice.wav --text "你好"

前置条件：
    1. 已运行 step2_translate.py，生成 1000 字配音片段
    2. 已录制自己的参考音频（wav, 16kHz, 单声道, 10-30 秒）
    3. 已安装 CosyVoice
    4. 已下载 CosyVoice-300M 模型

安装步骤（在自己电脑执行一次）：
    git clone https://github.com/FunAudioLLM/CosyVoice.git D:\\CosyVoice
    cd D:\\CosyVoice
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    pip install modelscope
    python -c "from modelscope import snapshot_download; snapshot_download('iic/CosyVoice-300M', local_dir='D:/CosyVoice/pretrained_models/CosyVoice-300M')"

输出：
    output/03_clone_final.wav  — 合并后的完整克隆音频
    output/03_segments/        — 逐段克隆片段
"""

import os
import sys
import re
import argparse
import time

# ╔════════════════════════════════════════════════════════════════════╗
# ║          路径配置（全部用绝对路径，修改这里即可）                  ║
# ╚════════════════════════════════════════════════════════════════════╝

# 1. CosyVoice 仓库路径（克隆到自己电脑后修改）
COSYVOICE_DIR = r"E:\study\语音识别\项目四\CosyVoice"   # ← 修改为你的 CosyVoice 路径

# 2. CosyVoice 模型路径
MODEL_PATH = r"E:\study\语音识别\项目四\CosyVoice\pretrained_models\CosyVoice-300M"

# 3. 参考音频目录（你自己录的声音放这里）
REF_AUDIO_DIR = r"E:\study\语音识别\项目四\llm_course_pipeline\reference_audio"
REF_AUDIO_DEFAULT = "reference.wav"   # ← 你的参考音频文件名

# 4. 配音文本（step2 生成的 1000 字）
TEXT_FILE = r"E:\study\语音识别\项目四\llm_course_pipeline\output\02_chinese_1000.txt"

# 5. 输出目录
OUTPUT_DIR = r"E:\study\语音识别\项目四\llm_course_pipeline\output"
SEG_DIR    = r"E:\study\语音识别\项目四\llm_course_pipeline\output\03_segments"
FINAL_WAV  = r"E:\study\语音识别\项目四\llm_course_pipeline\output\03_clone_final.wav"

# 每段最大字数
MAX_CHARS_PER_SEGMENT = 80


# ─── 环境检查 ────────────────────────────────────────────────────────
def check_cosyvoice_installed() -> bool:
    """检查 CosyVoice 仓库是否存在"""
    cosyvoice_src = os.path.join(COSYVOICE_DIR, "cosyvoice")
    if not os.path.exists(cosyvoice_src):
        print(f"[ERROR] 找不到 CosyVoice 目录：{COSYVOICE_DIR}")
        print("\n请先安装 CosyVoice：")
        print("  1. git clone https://github.com/FunAudioLLM/CosyVoice.git D:\\CosyVoice")
        print("  2. cd D:\\CosyVoice")
        print("  3. pip install -r requirements.txt")
        print("  4. 下载模型（见脚本顶部注释）")
        print(f"\n下载完成后修改 step3_voice_clone.py 顶部的 COSYVOICE_DIR 变量")
        return False
    return True


def check_model_exists() -> bool:
    """检查模型文件是否存在"""
    if not os.path.exists(MODEL_PATH):
        print(f"[ERROR] 找不到 CosyVoice-300M 模型：{MODEL_PATH}")
        print("\n请运行：")
        print(f"  python -c \"from modelscope import snapshot_download; "
              f"snapshot_download('iic/CosyVoice-300M', local_dir=r'{MODEL_PATH}')\"")
        return False
    return True


def check_ref_audio(path: str) -> bool:
    if not os.path.exists(path):
        print(f"[ERROR] 找不到参考音频：{path}")
        print("\n参考音频录制要求：")
        print("  • 时长：10-30 秒（15-20 秒最佳）")
        print("  • 格式：WAV，16kHz，单声道")
        print("  • 环境：安静房间，无背景噪音")
        print("  • 工具：手机录音APP（iPhone 备忘录 / 安卓录音机）")
        print(f"\n将录制好的音频命名为 {REF_AUDIO_DEFAULT}，放入：{REF_AUDIO_DIR}")
        return False
    return True


# ─── 参考音频预处理 ──────────────────────────────────────────────────
def preprocess_ref_audio(input_path: str, output_path: str):
    """转换为 CosyVoice 要求格式：16kHz, 单声道, 16bit WAV"""
    try:
        import soundfile as sf
        import numpy as np

        audio, sr = sf.read(input_path)
        if audio.ndim > 1:
            audio = audio.mean(axis=1)

        if sr != 16000:
            try:
                import librosa
                audio = librosa.resample(audio.astype(np.float32), orig_sr=sr, target_sr=16000)
                sr = 16000
            except ImportError:
                print(f"  [WARN] 未装 librosa，跳过重采样（原始 {sr}Hz）")

        sf.write(output_path, audio, sr, subtype='PCM_16')
        print(f"  [OK] 参考音频预处理完成：{output_path}（{sr}Hz，{len(audio)/sr:.1f}s）")
        return output_path
    except Exception as e:
        print(f"  [WARN] 预处理失败（{e}），使用原始文件")
        return input_path


# ─── 文本切分 ────────────────────────────────────────────────────────
def split_text_for_tts(text: str, max_chars: int = MAX_CHARS_PER_SEGMENT) -> list:
    """
    切分逻辑：
    1. 先按 [停顿] 切
    2. 再按句号/问号/感叹号切
    3. 超长再按逗号强制切
    """
    text = re.sub(r'\[停顿\]', '\n', text)
    text = re.sub(r'#+\s+', '', text)
    text = re.sub(r'>\s+', '', text)
    text = re.sub(r'\*+([^*]+)\*+', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    text = re.sub(r'\n+', '\n', text).strip()

    segments = []
    for para in text.split('\n'):
        para = para.strip()
        if not para:
            continue

        sentences = re.split(r'(?<=[。！？…])', para)
        buf = ""
        for sent in sentences:
            sent = sent.strip()
            if not sent:
                continue
            if len(buf) + len(sent) <= max_chars:
                buf += sent
            else:
                if buf:
                    segments.append(buf)
                if len(sent) > max_chars:
                    sub = re.split(r'(?<=[，、；])', sent)
                    sub_buf = ""
                    for s in sub:
                        if len(sub_buf) + len(s) <= max_chars:
                            sub_buf += s
                        else:
                            if sub_buf:
                                segments.append(sub_buf)
                            sub_buf = s
                    if sub_buf:
                        segments.append(sub_buf)
                    buf = ""
                else:
                    buf = sent
        if buf:
            segments.append(buf)

    segments = [s for s in segments if len(re.findall(r'[\u4e00-\u9fff]', s)) >= 5]
    return segments


# ─── 主流程 ──────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Step3: CosyVoice 声音克隆")
    parser.add_argument("--ref_audio",  default=None,        help="参考音频绝对路径")
    parser.add_argument("--text",       default=None,        help="配音文本（默认读 1000 字文件）")
    parser.add_argument("--model_dir",  default=MODEL_PATH,  help="CosyVoice 模型绝对路径")
    parser.add_argument("--max_segments", default=None, type=int, help="最多跑前 N 段（CPU 调试用）")
    args = parser.parse_args()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(SEG_DIR,    exist_ok=True)
    os.makedirs(REF_AUDIO_DIR, exist_ok=True)

    # 1. 环境检查
    if not check_cosyvoice_installed():
        sys.exit(1)
    if not check_model_exists():
        sys.exit(1)

    sys.path.insert(0, COSYVOICE_DIR)
    third_party = os.path.join(COSYVOICE_DIR, "third_party", "Matcha-TTS")
    if os.path.exists(third_party):
        sys.path.insert(0, third_party)

    # 2. 参考音频
    if args.ref_audio:
        ref_audio_path = args.ref_audio
    else:
        wav_files = [f for f in os.listdir(REF_AUDIO_DIR)
                     if f.lower().endswith(('.wav', '.mp3'))]
        if not wav_files:
            check_ref_audio(os.path.join(REF_AUDIO_DIR, REF_AUDIO_DEFAULT))
            sys.exit(1)
        if REF_AUDIO_DEFAULT in wav_files:
            ref_audio_path = os.path.join(REF_AUDIO_DIR, REF_AUDIO_DEFAULT)
        else:
            ref_audio_path = os.path.join(REF_AUDIO_DIR, wav_files[0])
        print(f"[INFO] 自动选择参考音频：{ref_audio_path}")

    if not check_ref_audio(ref_audio_path):
        sys.exit(1)

    processed_ref = os.path.join(REF_AUDIO_DIR, "ref_processed.wav")
    preprocess_ref_audio(ref_audio_path, processed_ref)

    # 2.5 用 Whisper 转写参考音频，得到 prompt_text（zero-shot 必须）
    prompt_text_path = os.path.join(REF_AUDIO_DIR, "ref_prompt_text.txt")
    if os.path.exists(prompt_text_path):
        with open(prompt_text_path, "r", encoding="utf-8") as f:
            REF_PROMPT_TEXT = f.read().strip()
        print(f"[INFO] 从缓存读取 prompt_text: {REF_PROMPT_TEXT[:60]}...")
    else:
        print(f"\n[STEP] 用 Whisper 转写参考音频（首次约需 30 秒）...")
        try:
            import whisper
            # 用 tiny 模型即可，参考音频就 20 秒
            wmodel = whisper.load_model("tiny", device="cpu")
            result = wmodel.transcribe(processed_ref, language="zh", fp16=False)
            REF_PROMPT_TEXT = result["text"].strip()
            with open(prompt_text_path, "w", encoding="utf-8") as f:
                f.write(REF_PROMPT_TEXT)
            print(f"[OK] prompt_text: {REF_PROMPT_TEXT}")
        except Exception as e:
            print(f"[WARN] Whisper 转写失败: {e}")
            print(f"  请手动在 {prompt_text_path} 写入参考音频对应的文字")
            REF_PROMPT_TEXT = ""

    # 3. 配音文本
    if args.text:
        tts_text = args.text
    else:
        if not os.path.exists(TEXT_FILE):
            print(f"[ERROR] 找不到配音文本：{TEXT_FILE}")
            print("  请先运行 step2_translate.py")
            sys.exit(1)
        with open(TEXT_FILE, "r", encoding="utf-8") as f:
            tts_text = f.read()

    segments = split_text_for_tts(tts_text)
    if args.max_segments is not None:
        segments = segments[:args.max_segments]
        print(f"[INFO] 限制为前 {args.max_segments} 段（CPU 调试用）")
    print(f"\n[INFO] 配音文本共 {len(segments)} 段")
    for i, s in enumerate(segments[:3]):
        print(f"  示例片段 {i+1}：{s[:50]}...")

    # 4. 加载模型
    print(f"\n[STEP] 加载 CosyVoice-300M 模型（首次约需 1 分钟）...")
    try:
        from cosyvoice.cli.cosyvoice import CosyVoice
        cosyvoice = CosyVoice(args.model_dir)
        print("[OK] 模型加载成功")
    except ImportError as e:
        print(f"[ERROR] 导入 CosyVoice 失败：{e}")
        print("  请确认已在 CosyVoice 目录中执行：pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] 模型加载失败：{e}")
        sys.exit(1)

    # 5. 读参考音频
    try:
        import torchaudio
        import torch
        ref_speech, ref_sr = torchaudio.load(processed_ref)
        if ref_sr != 16000:
            ref_speech = torchaudio.functional.resample(ref_speech, ref_sr, 16000)
        if ref_speech.shape[0] > 1:
            ref_speech = ref_speech.mean(dim=0, keepdim=True)
        print(f"[INFO] 参考音频时长：{ref_speech.shape[1]/16000:.1f}s")
    except Exception as e:
        print(f"[ERROR] 读取参考音频失败：{e}")
        sys.exit(1)

    # 6. 逐段合成
    print(f"\n[STEP] 开始声音克隆（共 {len(segments)} 段）...")
    generated_wavs = []

    for idx, seg_text in enumerate(segments):
        seg_path = os.path.join(SEG_DIR, f"seg_{idx+1:03d}.wav")
        print(f"  [{idx+1:3d}/{len(segments)}] {seg_text[:40]}...", end="", flush=True)
        t0 = time.time()

        try:
            for output in cosyvoice.inference_zero_shot(
                tts_text=seg_text,
                prompt_text=REF_PROMPT_TEXT,
                prompt_wav=processed_ref,
                stream=False,
            ):
                # tts_speech shape: [1, N] (2D) or [1, 1, N] (3D)
                speech = output['tts_speech']
                if speech.dim() == 3:
                    speech = speech.squeeze(0)  # [1,1,N] -> [1,N]
                torchaudio.save(seg_path, speech, cosyvoice.sample_rate)
            generated_wavs.append(seg_path)
            elapsed = time.time() - t0
            print(f" ✓ ({elapsed:.1f}s)")
        except Exception as e:
            print(f" ✗ 失败：{e}")
            continue

    if not generated_wavs:
        print("\n[ERROR] 所有片段均合成失败，请检查配置")
        sys.exit(1)

    # 7. 合并
    print(f"\n[STEP] 合并 {len(generated_wavs)} 个音频片段...")
    try:
        import torchaudio
        import torch

        all_waves = []
        sample_rate = None
        silence = torch.zeros(1, int(16000 * 0.4))

        for wav_path in generated_wavs:
            wave, sr = torchaudio.load(wav_path)
            if sample_rate is None:
                sample_rate = sr
            elif sr != sample_rate:
                wave = torchaudio.functional.resample(wave, sr, sample_rate)
            all_waves.append(wave)
            all_waves.append(silence)

        merged = torch.cat(all_waves, dim=1)
        torchaudio.save(FINAL_WAV, merged, sample_rate)

        duration = merged.shape[1] / sample_rate
        print(f"[OK] 合并完成！")
        print(f"  输出文件：{FINAL_WAV}")
        print(f"  音频时长：{duration:.1f}s（{duration/60:.1f} 分钟）")

    except Exception as e:
        print(f"[ERROR] 合并失败：{e}")
        print(f"  各段文件保存在：{SEG_DIR}")

    # 8. 汇总
    print(f"\n{'='*55}")
    print("  声音克隆完成！")
    print(f"  参考音频  ：{ref_audio_path}")
    print(f"  合成段数  ：{len(generated_wavs)}/{len(segments)}")
    print(f"  各段输出  ：{SEG_DIR}")
    print(f"  最终 WAV  ：{FINAL_WAV}")
    print(f"{'='*55}")


if __name__ == "__main__":
    main()
