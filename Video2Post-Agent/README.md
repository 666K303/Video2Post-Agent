# Video2Post Agent 🎬✍️

基于大模型驱动的多模态短视频转图文自动化工作流，专为 Web3 与泛科技社交媒体运营打造。

## 🎯 核心痛点与解决方案

在自媒体和 Web3 内容运营中，优质短视频的二次创作耗时长、图文匹配度低，个人创作者或小团队难以维持极高频（如单月 180 篇以上）的高质量内容产出。

本项目通过构建一条**多 Agent 协作**的自动化流水线，将"音视频解析 -> 内容提炼 -> 风格化重写 -> 图文打包"的全流程自动化，将单篇高质量图文的制作时间从小时级压缩至分钟级。

## ⚙️ 核心逻辑流 (Workflow)

本项目包含一条完整的长链推理与多模态处理流程：
1. **视觉与听觉提取 Agent (Media Extractor)**：基于 `moviepy` 和 `ffmpeg`，自动剥离视频音频流，并精准截取视频关键帧作为后续图文的配图。
2. **听觉解析 Agent (Audio Transcriber)**：调用大模型语音识别接口（如 Whisper），将音频高精度转化为文字稿。
3. **创作主脑 Agent (Content Creator)**：将长文本输入 LLM，基于预设的 Web3/泛科技创作者 Prompt，剔除硬核技术分析，提炼核心观点，并重写为带有 Emoji、互动设问和 Hashtag 的短平快社交媒体帖子。
4. **分发打包系统 (Output Packager)**：自动生成包含 `cover_image.jpg` 和 `final_post.txt` 的标准化物料文件夹，无缝对接下游的自动化发布工具。

## 🚀 快速开始

### 依赖安装
`pip install -r requirements.txt`

### 运行测试
1. 在项目根目录放入测试视频，命名为 `test_video.mp4`。
2. 在 `main.py` 中配置你的大模型 API Key。
3. 运行脚本：`python main.py`
运行结束后，系统会自动生成 `output_test_video` 文件夹，内含处理好的文案与配图。
