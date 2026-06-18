"""
项目四 step3 失败诊断 - 一次性排查所有可能原因
"""
import os
import sys
import traceback

# 让 matcha 能被找到
MATCHA_PARENT = r'E:\study\语音识别\项目四\CosyVoice\third_party\Matcha-TTS'
if os.path.isdir(MATCHA_PARENT) and MATCHA_PARENT not in sys.path:
    sys.path.insert(0, MATCHA_PARENT)

import numpy as np
import torch

OK = "[OK]"
FAIL = "[FAIL]"

print("=" * 70)
print("Project 4 step3 diagnostic")
print("=" * 70)

# ============ 1. 参考音频 ============
print("\n[1] Reference audio ref_processed.wav")
REF_AUDIO = r'E:\study\语音识别\项目四\llm_course_pipeline\reference_audio\ref_processed.wav'
try:
    import soundfile as sf
    wav, sr = sf.read(REF_AUDIO)
    print(f"  {OK} shape={wav.shape} sr={sr} max={np.abs(wav).max():.6f} "
          f"mean={wav.mean():.6f} dur={len(wav)/sr:.2f}s")
    if np.abs(wav).max() < 1e-6:
        print(f"  [WARN] audio is all zeros!")
except Exception as e:
    print(f"  {FAIL} {e}")
    traceback.print_exc()

# ============ 2. matcha ============
print("\n[2] matcha module")
try:
    from matcha.models.components.flow_matching import BASECFM
    print(f"  {OK} matcha importable")
except Exception as e:
    print(f"  {FAIL} {e}")

# ============ 3. 权重文件 ============
print("\n[3] Pretrained weights")
PRETRAINED_DIR = r'E:\study\语音识别\项目四\CosyVoice\pretrained_models\CosyVoice-300M'
for w in ['flow.pt', 'llm.pt', 'hift.pt', 'campplus.onnx', 'speech_tokenizer_v1.onnx']:
    p = os.path.join(PRETRAINED_DIR, w)
    if os.path.exists(p):
        size_mb = os.path.getsize(p) / 1024 / 1024
        print(f"  {OK} {w:30s} {size_mb:8.1f} MB")
    else:
        print(f"  {FAIL} {w:30s} NOT FOUND")

# ============ 4. flow.pt ============
print("\n[4] flow.pt contents")
try:
    ckpt = torch.load(os.path.join(PRETRAINED_DIR, 'flow.pt'),
                      map_location='cpu', weights_only=False)
    print(f"  {OK} keys={len(ckpt)} sample={list(ckpt.keys())[:3]}")
    for k, v in list(ckpt.items())[:3]:
        if isinstance(v, torch.Tensor):
            print(f"    {k}: shape={tuple(v.shape)} "
                  f"mean={v.float().mean().item():.4f} std={v.float().std().item():.4f}")
except Exception as e:
    print(f"  {FAIL} {e}")
    traceback.print_exc()

# ============ 5. llm.pt ============
print("\n[5] llm.pt contents")
try:
    ckpt = torch.load(os.path.join(PRETRAINED_DIR, 'llm.pt'),
                      map_location='cpu', weights_only=False)
    print(f"  {OK} keys={len(ckpt)} sample={list(ckpt.keys())[:3]}")
except Exception as e:
    print(f"  {FAIL} {e}")

# ============ 6. CosyVoice import ============
print("\n[6] CosyVoice AutoModel import")
sys.path.insert(0, r'E:\study\语音识别\项目四\CosyVoice')
sys.path.insert(0, r'E:\study\语音识别\项目四\CosyVoice\third_party\Matcha-TTS')
try:
    from cosyvoice.cli.cosyvoice import AutoModel
    print(f"  {OK} AutoModel importable")
except Exception as e:
    print(f"  {FAIL} {e}")
    traceback.print_exc()

# ============ 7. 真实推理 ============
print("\n[7] Real inference (1 segment)")
try:
    from cosyvoice.cli.cosyvoice import AutoModel
    import torchaudio

    cosyvoice = AutoModel(model_dir=PRETRAINED_DIR)

    # prompt_wav 必须是文件路径字符串，不是 array
    prompt_text = "你好,这是一段测试。"
    tts_text = "今天天气真不错。"

    for i, output in enumerate(cosyvoice.inference_zero_shot(
        tts_text=tts_text,
        prompt_text=prompt_text,
        prompt_wav=REF_AUDIO,  # 传路径，不是 array
        stream=False,
    )):
        s = output['tts_speech']
        print(f"  seg {i}: shape={tuple(s.shape)} "
              f"max={s.abs().max().item():.6f} "
              f"mean={s.mean().item():.6f} "
              f"std={s.std().item():.6f}")
        if i >= 1:
            break
except Exception as e:
    print(f"  {FAIL} {e}")
    traceback.print_exc()

print("\n" + "=" * 70)
print("Diagnostic done.")
print("=" * 70)
