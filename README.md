# 斯坦福 LLM 课程音频处理全流程

> 广东白云学院 人工智能学院 · 语音识别与语音合成技术 · 项目四  
> 课程：斯坦福 CS324《大语言模型》第一讲  
> 作者：**陈晓杨** · 学号 **202302020706** · **23 人工智能 3 班**

---

## 📌 项目简介

本项目实现一条完整的 **"英文课程音频 → 中文声音克隆配音"** 自动化流水线：

```
斯坦福 CS324 LLM 第一讲音频（.m4a，~95 分钟）
              ↓  Step 1：Whisper 英文转写
       01_english_raw.md / .txt
              ↓  Step 2：Ollama qwen3:4b 本地翻译 + TTS 优化
       02_chinese_tts.md / 02_chinese_1000.txt
              ↓  Step 3：CosyVoice-300M 零样本声音克隆
       03_clone_final.wav（~1000 字，~5 分钟）
```

### 🎯 三大任务

| 任务 | 输入 | 输出 | 工具 |
|------|------|------|------|
| **任务一：英文转写** | `斯坦福llm01.m4a` | 英文文本（带时间戳） | OpenAI Whisper medium |
| **任务二：中英翻译** | 英文文本 | 中文学术风格 TTS 稿 | 本地 Ollama qwen3:4b |
| **任务三：声音克隆** | 1000 字中文稿 + 自己的声音 | 克隆音频 | CosyVoice-300M 零样本 |

---

## ✨ 效果展示

| 产物 | 文件 | 说明 |
|------|------|------|
| 英文转写 | `output/01_english_raw.md` | 95 分钟课程转写文本（带时间戳） |
| 中英翻译 | `output/02_chinese_tts.md` | 完整中文翻译 |
| 1000 字 TTS 稿 | `output/02_chinese_1000.txt` | 配音输入 |
| 克隆音频（分段） | `output/03_segments/seg_001.wav` ~ `seg_007.wav` | 7 段共 79.1 秒，22050 Hz |
| 克隆音频（合并） | `output/03_clone_final.wav` | 7 段合并 + 静音，最终输出 |

> 🎙️ **参考音频**：自己录制（10 秒中文自我介绍）  
> 🧠 **翻译模型**：本地 Ollama qwen3:4b（Q4_K_M 量化，2.5 GB）  
> 🔊 **声音克隆**：阿里达摩院 CosyVoice-300M 零样本

---

## 🛠️ 技术栈

| 模块 | 技术 | 备注 |
|------|------|------|
| 语音转写 | OpenAI Whisper (medium) | 95 分钟音频，CPU 跑约 30 分钟 |
| LLM 翻译 | Ollama + qwen3:4b | 本地部署，零费用，零网络延迟 |
| 声音克隆 | CosyVoice-300M | 阿里达摩院，零样本，2 GB 权重 |
| 音频处理 | ffmpeg / torchaudio / soundfile | 格式转换、重采样、片段合并 |
| 辅助工具 | Whisper tiny / modelscope | 参考音频转写、模型下载 |
| Python | 3.9 / 3.10 | Miniconda 管理 |
| GPU | RTX 4060 8 GB | 个人 PC；CPU 也可跑但慢（RTF ≈ 20） |

---

## 📂 文件结构

```
llm_course_pipeline/
├── README.md              ← 本文件
├── check_env.py           # 环境检查（先运行这个）
├── step1_transcribe.py    # 任务1：Whisper 英文转写
├── step2_translate.py     # 任务2：Ollama qwen3:4b 翻译 + TTS 优化
├── step3_voice_clone.py   # 任务3：CosyVoice 零样本声音克隆
├── test.py                # CosyVoice 环境诊断脚本（7 步）
├── requirements.txt       # Python 依赖
├── reference_audio/       # 自己录制的参考音频
│   ├── ref_processed.wav
│   └── ref_prompt_text.txt
├── output/                # 所有产物
│   ├── 01_english_raw.md
│   ├── 01_english_plain.txt
│   ├── 02_chinese_raw.md
│   ├── 02_chinese_tts.md
│   ├── 02_chinese_1000.txt
│   ├── 03_clone_final.wav
│   └── 03_segments/       # 逐段合成片段
└── logs/                  # 运行日志
```

---

## 🚀 快速开始

### 1. 环境要求

- **Python** 3.9 或 3.10
- **CUDA GPU** ≥ 4 GB 显存（任务三建议；CPU 也可跑但慢）
- **ffmpeg** 8.0+（任务一音频读取必需）
- **Ollama** 本地服务（任务二必需）
- Windows 10/11 或 Linux

### 2. 安装依赖

```bash
# 1. 创建并激活 conda 环境
conda create -n llm_pipeline python=3.10 -y
conda activate llm_pipeline

# 2. 安装 Python 依赖（清华源加速）
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 3. 安装 ffmpeg
# Windows: 解压 ffmpeg-8.1-essentials_build.zip，将 bin/ 加入 PATH
# Linux:   sudo apt install ffmpeg

# 4. 安装 Ollama（任务二必需）
# Windows: https://ollama.com/download
# 拉取模型：
ollama pull qwen3:4b
```

### 3. 安装 CosyVoice（任务三）

```bash
# 克隆官方仓库
git clone https://github.com/FunAudioLLM/CosyVoice.git
cd CosyVoice
pip install -r requirements.txt

# 安装 matcha-tts（必须 editable 安装）
cd third_party/Matcha-TTS
pip install -e .

# 下载预训练模型（约 2 GB）
cd ../..
python -c "from modelscope import snapshot_download; \
    snapshot_download('iic/CosyVoice-300M', \
    local_dir='./pretrained_models/CosyVoice-300M')"
```

### 4. 准备参考音频

录制 1-3 段自己的声音（各 10-20 秒），要求：
- 格式：wav / mp3 / m4a
- 环境：安静房间
- 内容：随意中文朗读

放入 `reference_audio/` 目录，文件名任意。

### 5. 准备输入音频

将斯坦福 CS324 LLM 第一讲音频（或其他英文长音频）放到 `llm_course_pipeline/斯坦福llm01.m4a`。

### 6. 运行流水线

```bash
# 任务一：Whisper 转写（CPU 约 30 分钟 / GPU 约 8 分钟）
python step1_transcribe.py

# 任务二：Ollama 翻译（qwen3:4b 约 10-15 分钟）
# 确认 ollama serve 已启动
python step2_translate.py

# 任务三：声音克隆（CPU 约 1-2 小时 / GPU 约 8-12 分钟）
python step3_voice_clone.py
# 调试用：只跑前 3 段（CPU 验证用）
python step3_voice_clone.py --max_segments 3
```

---

## ⚙️ 参数说明

### step1_transcribe.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--model` | medium | tiny / base / small / medium / large |
| `--device` | cuda | cuda / cpu |
| `--language` | en | 源音频语言 |
| `--fp16` | True | GPU 推理使用 FP16 |

### step2_translate.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--base_url` | http://localhost:11434/v1 | Ollama OpenAI 兼容接口 |
| `--model` | qwen3:4b | Ollama 模型名 |
| `--max_chars` | 1500 | 每批翻译的字符数 |

### step3_voice_clone.py

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--max_segments` | None | 限制合成段数（CPU 调试用） |
| `--ref_audio` | reference_audio/ref_processed.wav | 参考音频路径 |

---

## 🐛 常见问题

| 问题 | 原因 | 解决方法 |
|------|------|----------|
| `ffmpeg not found` | PATH 中无 ffmpeg | 解压 ffmpeg 并加入 PATH |
| Whisper 模型下载失败 | huggingface.co 被墙 | 手动下载到 `~/.cache/whisper/` |
| `qwen3:4b not found` | Ollama 未拉取该模型 | `ollama pull qwen3:4b` |
| 翻译结果开头有 `Okay, the user...` | qwen3 思考块 | 脚本已自动剥离 `<think>...</think>` |
| 翻译偶发 0 汉字 | 4B 小模型长 prompt 任务理解失败 | 脚本已内置 0 汉字自动重试 |
| CosyVoice 输出全零音频 | 用了 SFT 模型或 prompt_text 为空 | 用 `CosyVoice-300M` 基础模型 + 自动转写参考文本 |
| `Expected 2D Tensor, got 3D` | `torchaudio.save` 维度不匹配 | 脚本已用 `squeeze(0)` 兼容 |
| GPU 显存不足 | 8 GB 跑 300M 略紧张 | 加 `--max_segments 1` 逐段跑 |
| CPU 跑太慢 | RTF ≈ 20 | 强烈建议用 GPU |

---

## 🔍 关键工程问题与解决（5 轮调试实录）

### 任务一：Whisper 模型下载
- **问题**：`huggingface.co` 访问超时
- **解决**：手动下载到 `~/.cache/whisper/`，或使用 `hf-mirror.com` 镜像

### 任务二：翻译模型选型
- **问题 1**：最初用 `deepseek-r1:1.5b` 能力不足，约 1/4 段落翻译失败
- **解决 1**：切换到 `qwen3:4b`，稳定性显著提升
- **问题 2**：qwen3 默认输出 `<think>...</think>` 推理块污染 TTS
- **解决 2**：正则剥离
- **问题 3**：长 prompt 让 4B 模型"任务理解失败"输出 0 汉字
- **解决 3**：极简 prompt + 0 汉字自动重试

### 任务三：CosyVoice 零样本克隆
- **问题 1**：模型不全导致输出全零音频（用了 SFT 模型）
- **解决 1**：下载 `CosyVoice-300M` 基础模型（2 GB）
- **问题 2**：`prompt_text=""` 导致 zero-shot 失败
- **解决 2**：自动 Whisper 转写参考音频
- **问题 3**：`prompt_wav` 传了 numpy 数组而不是文件路径
- **解决 3**：改回传文件路径
- **问题 4**：保存 wav 时 `Expected 2D Tensor, got 3D`
- **解决 4**：`squeeze(0)` 统一维度

---

## 📊 性能数据（实测，RTX 4060 8GB）

| 步骤 | CPU 耗时 | GPU 耗时 | 备注 |
|------|----------|----------|------|
| 任务一（95 分钟音频，medium 模型） | ~30 min | ~8 min | FP16 推理 |
| 任务二（~150 段翻译） | ~12 min | N/A | qwen3:4b 仅 CPU/iGPU |
| 任务三（7 段 ~1000 字） | ~30 min | ~5 min | RTF CPU≈20, GPU≈2 |
| **总计** | **~75 min** | **~18 min** | 端到端 |

---

## 📚 参考资料

- [OpenAI Whisper](https://github.com/openai/whisper)
- [CosyVoice 官方仓库](https://github.com/FunAudioLLM/CosyVoice)
- [ModelScope 模型下载](https://modelscope.cn/models/iic/CosyVoice-300M)
- [Ollama 官方](https://ollama.com/)
- [Qwen3 模型介绍](https://qwenlm.github.io/blog/qwen3/)
- [斯坦福 CS324 课程](https://stanford-cs324.github.io/winter2022/)
- [清华 PyPI 镜像](https://mirrors.tuna.tsinghua.edu.cn/help/pypi/)

---

## 📝 实验报告

完整的实验报告见同目录的：
- `202302020706-陈晓杨-23人工智能3班-语音识别实训报告四_v3.docx`（22.7 KB）
- `report4_final.md`（29.9 KB，源 Markdown）

---

## 📜 License

MIT License - 仅供学习交流使用。

## 👤 作者

**陈晓杨**  
广东白云学院 · 人工智能学院 · 2023 级 · 人工智能专业 · 3 班  
学号：202302020706
