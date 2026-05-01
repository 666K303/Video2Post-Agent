import os
from moviepy.editor import VideoFileClip
from openai import OpenAI

# ==========================================
# ⚙️ 配置区域
# 注意：提交到 GitHub 时，请保持这里的 Key 为空或占位符，不要泄露真实 Key！
# ==========================================
API_KEY = "your_api_key_here"
BASE_URL = "https://api.moonshot.cn/v1" # 如果用 Kimi 等兼容接口，修改这里

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def extract_assets(video_path, output_dir):
 """ Agent 1: 视觉与听觉提取节点 """
 print("[Agent 1] 正在提取音频与关键画面...")
 os.makedirs(output_dir, exist_ok=True)

 audio_path = os.path.join(output_dir, "extracted_audio.mp3")
 image_path = os.path.join(output_dir, "cover_image.jpg")

 try:
  video = VideoFileClip(video_path)
  video.audio.write_audiofile(audio_path, logger=None)
  video.save_frame(image_path, t=2.0) # 截取第2秒作为封面
 except Exception as e:
  print(f"媒体提取失败: {e}")

 return audio_path, image_path

def transcribe_audio(audio_path):
 """ Agent 2: 听觉解析节点 """
 print("[Agent 2] 正在将音频转换为文字稿...")
 with open(audio_path, "rb") as audio_file:
  transcript = client.audio.transcriptions.create(
   model="whisper-1", # 根据实际使用的 API 调整模型名称
   file=audio_file
  )
 return transcript.text

def generate_social_post(transcript_text):
 """ Agent 3: 创作主脑节点 """
 print("[Agent 3] 正在生成网感图文内容...")

 prompt = f"""
 你是一个精通 Web3 与泛科技领域的社交媒体内容创作者。
 请根据以下视频转写稿，提取核心观点，并重写为一篇高质量的社交媒体图文帖子。

 创作要求：
 1. 避免复杂的 K 线解读或硬核代码，保持通俗易懂，侧重资讯提炼。
 2. 短平快结构，多用 Emoji，适合手机端阅读。
 3. 提炼出核心要点 (Bullet points)。
 4. 结尾加上引导互动的设问和 #Web3 #AI 等标签。

 原稿：
 {transcript_text}
 """

 response = client.chat.completions.create(
  model="moonshot-v1-8k", # 替换为你申请的/使用的模型名称
  messages=[
   {"role": "system", "content": "你是一个高效的新媒体内容重写专家。"},
   {"role": "user", "content": prompt}
  ],
  temperature=0.7
 )
 return response.choices[0].message.content

def run_workflow(video_file):
 print(f"🚀 开始执行自动化工作流，目标文件: {video_file}")
 base_name = os.path.splitext(os.path.basename(video_file))[0]
 output_folder = f"./output_{base_name}"

 audio_file, image_file = extract_assets(video_file, output_folder)
 transcript = transcribe_audio(audio_file)
 final_post = generate_social_post(transcript)

 post_path = os.path.join(output_folder, "final_post.txt")
 with open(post_path, "w", encoding="utf-8") as f:
  f.write(final_post)

 print(f"🎉 任务完成！成果已打包至 {output_folder} 目录。")

if __name__ == "__main__":
 # 测试入口
 target_video = "test_video.mp4"
 if os.path.exists(target_video):
  run_workflow(target_video)
 else:
  print("💡 请在当前目录放置一个名为 test_video.mp4 的文件进行测试。")
