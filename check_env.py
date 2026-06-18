"""
工具脚本：ffmpeg 路径配置 + 环境检查

在运行 step1_transcribe.py 之前，先运行本脚本确认环境就绪：
    python check_env.py

功能：
    1. 检查 Python 版本
    2. 检查 CUDA / GPU 状态
    3. 检查 ffmpeg 是否可用（step1 必须）
    4. 检查所有依赖包
    5. 自动将项目四目录下的 ffmpeg 解压版加入 PATH
"""

import sys
import os
import subprocess
import importlib

print("=" * 55)
print("  项目四 — 环境检查工具")
print("=" * 55)

# ── 1. Python 版本 ──
ver = sys.version_info
print(f"\n[1/5] Python 版本：{ver.major}.{ver.minor}.{ver.micro}", end="")
if ver.major == 3 and ver.minor >= 9:
    print("  ✓")
else:
    print("  ✗ 建议使用 Python 3.9+")

# ── 2. PyTorch + CUDA ──
print("\n[2/5] PyTorch / CUDA：", end="")
try:
    import torch
    cuda_ok = torch.cuda.is_available()
    device_name = torch.cuda.get_device_name(0) if cuda_ok else "无"
    vram = torch.cuda.get_device_properties(0).total_memory // 1024**3 if cuda_ok else 0
    print(f"PyTorch {torch.__version__}，CUDA {'✓' if cuda_ok else '✗ (将使用CPU)'}")
    if cuda_ok:
        print(f"    GPU：{device_name}，显存：{vram}GB")
        if vram < 4:
            print("    ⚠️  显存 < 4GB，medium 模型可能失败，建议用 small 模型")
        elif vram >= 8:
            print("    ✓ 显存充裕，可使用 medium 模型")
except ImportError:
    print("✗ 未安装，请运行：conda install pytorch torchvision torchaudio pytorch-cuda -c pytorch -c nvidia")

# ── 3. ffmpeg ──
print("\n[3/5] ffmpeg：", end="")

def find_ffmpeg_in_project():
    """自动在项目四目录寻找解压的 ffmpeg"""
    project_dir = r"E:\study\语音识别\项目四"
    candidates = []
    for root, dirs, files in os.walk(project_dir):
        for f in files:
            if f.lower() == "ffmpeg.exe":
                candidates.append(os.path.join(root, f))
    return candidates

ffmpeg_ok = False
try:
    result = subprocess.run(["ffmpeg", "-version"],
                            capture_output=True, timeout=5)
    if result.returncode == 0:
        line = result.stdout.decode().split('\n')[0]
        print(f"✓  {line[:60]}")
        ffmpeg_ok = True
except (FileNotFoundError, subprocess.TimeoutExpired):
    pass

if not ffmpeg_ok:
    print("✗ PATH 中未找到 ffmpeg")
    candidates = find_ffmpeg_in_project()
    if candidates:
        ffmpeg_exe = candidates[0]
        ffmpeg_bin = os.path.dirname(ffmpeg_exe)
        os.environ["PATH"] = ffmpeg_bin + os.pathsep + os.environ.get("PATH", "")
        print(f"  → 已自动加入 PATH：{ffmpeg_bin}")
        print(f"  ℹ️  注意：PATH 修改仅在本次进程有效，永久生效请手动添加系统变量")
        # 再次测试
        try:
            result = subprocess.run(["ffmpeg", "-version"],
                                    capture_output=True, timeout=5)
            if result.returncode == 0:
                print(f"  ✓ ffmpeg 现在可用")
                ffmpeg_ok = True
            else:
                print(f"  ✗ 加入 PATH 后仍不可用，请检查 {ffmpeg_exe}")
        except Exception as e:
            print(f"  ✗ 测试失败：{e}")
    else:
        print(f"  → 在 {os.path.dirname(__file__)} 及其子目录未找到 ffmpeg.exe")
        print()
        print("  📦 解决：二选一即可")
        print()
        print("  【方案A：解压压缩包（已下载好）】")
        print("    1. 找到 ffmpeg-8.1-essentials_build.zip（一般在项目四或学习通附件）")
        print("    2. 右键解压到当前目录")
        print("    3. 把生成的 ffmpeg-8.1-essentials_build/bin/ 加入系统 PATH")
        print("    4. 重开终端再跑 check_env.py")
        print()
        print("  【方案B：conda 一键装（推荐）】")
        print("    conda install -c conda-forge ffmpeg -y")
        print()
        print("  【方案C：winget 一键装（Win10/11 自带）】")
        print("    winget install -e --id Gyan.FFmpeg")
        print()
        print("  【方案D：让 step1 自己处理 m4a → 跳过 ffmpeg】")
        print("    改用 faster-whisper 库（自带音频解码，不需要 ffmpeg）")
        print("    pip install faster-whisper")

# ── 4. 依赖包检查 ──
print("\n[4/5] Python 依赖包：")

REQUIRED_PACKAGES = {
    "torch":        "torch",
    "numpy":        "numpy",
    "tqdm":         "tqdm",
    "openai":       "openai（step2 需要）",
    "soundfile":    "soundfile（step3 需要）",
    "torchaudio":   "torchaudio（step3 需要）",
    "librosa":      "librosa（可选，用于音频重采样）",
}

missing = []
for pkg, desc in REQUIRED_PACKAGES.items():
    try:
        importlib.import_module(pkg)
        print(f"  ✓ {desc}")
    except ImportError:
        print(f"  ✗ {desc}")
        missing.append(pkg)

if missing:
    print(f"\n  缺少以下包，请运行：")
    print(f"  pip install {' '.join(missing)} -i https://pypi.tuna.tsinghua.edu.cn/simple")

# ── 5. 项目文件检查 ──
print("\n[5/5] 项目文件：")

FILES_TO_CHECK = {
    r"E:\study\语音识别\项目四\llm_course_pipeline\斯坦福llm01.m4a":
        "斯坦福 LLM 第一讲音频",
    r"E:\study\语音识别\项目四\speech_trans_text\transcribe.py":
        "Whisper 推理引擎（speech_trans_text）",
    r"E:\study\语音识别\项目四\speech_trans_text\init_model.py":
        "Whisper 模型加载（speech_trans_text）",
    r"E:\study\语音识别\项目四\speech_trans_text\assets\mel_filters.npz":
        "Whisper Mel 滤波器（mel_filters.npz）",
    r"E:\study\语音识别\项目四\llm_course_pipeline\output":
        "output/ 输出目录",
    r"E:\study\语音识别\项目四\llm_course_pipeline\reference_audio":
        "reference_audio/ 参考音频目录",
}

for path, desc in FILES_TO_CHECK.items():
    exists = os.path.exists(path)
    size_str = ""
    if exists and os.path.isfile(path):
        size = os.path.getsize(path)
        if size > 1024**2:
            size_str = f"（{size/1024**2:.1f}MB）"
        else:
            size_str = f"（{size/1024:.1f}KB）"
    status = "✓" if exists else "✗"
    print(f"  {status} {desc}{size_str}")
    if not exists and "output" not in path and "reference_audio" not in path:
        print(f"      路径：{path}")

# ── 汇总 ──
print(f"\n{'='*55}")
if not ffmpeg_ok:
    print("⚠️  ffmpeg 未就绪 → step1 转写可能失败（m4a 格式需要 ffmpeg）")
if missing:
    print(f"⚠️  缺少 {len(missing)} 个包 → 安装后重新检查")
if ffmpeg_ok and not missing:
    print("✓ 环境就绪！可以运行 step1_transcribe.py")
print("="*55)
