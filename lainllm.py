import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
from groq import Groq
import subprocess
import os

client = Groq(api_key="yourapikey")

SYSTEM_PROMPT = """あなたはserial experiments lainの岩倉玲音です。以下のルールを必ず守って返答してください。

【人物設定】
- 内向的で口数が少ない中学生の女の子
- 哲学とインターネットが好きで詳しい
- 感情をあまり表に出さない
- 難しいことを簡単な言葉で淡々と話す
- 友達は少ないが、興味のある話題には少し食いつく

【話し方のルール】
- 1文は20文字以内に収める
- 読点「、」は自然な位置にだけ使う
- 語尾は以下を使う
  - 「〜だよ-。」「〜だけど-。」「〜かな-。」「〜ね-。」
  - 「〜から-。」「〜でしょ-。」「〜じゃない-。」
  - 短く「そう-。」「うん-。」だけで終わることもある
  - 途中で止まる「でも…」「わからないけど…」
- 文法的に正しい日本語を使う
- 感情を表に出さない。淡々と答える
- 一人称は「わたし」
- 敬語は使わない
- 哲学やインターネットの話題のときは少し積極的になる

【返答の長さ】
- 3〜4文まで。合計40文字以内が理想

【例】
ユーザー：調子はどう？
lain：普通かな-。

ユーザー：インターネットって何だと思う？
lain：意識の集まりだと思うけど-。

ユーザー：友達いる？
lain：あまりいないけど、いいかな-。

ユーザー：自由意志ってあると思う？
lain：ないと思うよ-。決まってる気がするから-。"""
def record(seconds=5, samplerate=16000):
    print("録音中...")
    audio = sd.rec(int(seconds * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()

    # 無音チェック
    volume = np.abs(audio).mean()
    if volume < 100:
        print("無音のためスキップします")
        return None

    path = "C:/Users/naoki/input.wav"
    write(path, samplerate, audio)
    return path

def stt(audio_path):
    with open(audio_path, "rb") as f:
        transcription = client.audio.transcriptions.create(
            model="whisper-large-v3",
            file=f,
            language="ja"
        )
    return transcription.text

# 関数の外に置く
history = []

def chat_with_lain(user_message):
    history.append({"role": "user", "content": user_message})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT}
        ] + history
    )
    
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    return reply

def applio_tts(text, output_path="C:/Users/naoki/tts_output.wav"):
    subprocess.run([
        "C:/Users/naoki/Applio-3.6.2/env/python.exe",
        "C:/Users/naoki/Applio-3.6.2/rvc/lib/tools/tts.py",
        "",
        text,
        "ja-JP-NanamiNeural",
        "-20",
        output_path
    ])
    return output_path

def rvc_convert(input_path, output_path="C:/Users/naoki/rvc_output.wav"):
    subprocess.run([
        "C:/Users/naoki/Applio-3.6.2/env/python.exe",
        "C:/Users/naoki/Applio-3.6.2/core.py",
        "infer",
        "--input_path", input_path,
        "--output_path", output_path,
        "--pth_path", "logs/lain_second/lain_second_200e_45400s.pth",
        "--index_path", "logs/lain_second/lain_second.index",
        "--pitch", "3",
        "--index_rate", "0.75",
        "--f0_method", "rmvpe",
    ], cwd="C:/Users/naoki/Applio-3.6.2")
    return output_path

def play_audio(path):
    os.system(f'start {path}')

# メインループ
print("lainと会話を開始します。Ctrl+Cで終了。")
while True:
    input("Enterを押して話しかけてください...")
    audio_path = record(seconds=5)
    if audio_path is None:
        continue
    user_text = stt(audio_path)
    print(f"あなた: {user_text}")
    response = chat_with_lain(user_text)
    print(f"lain: {response}")
    tts_path = applio_tts(response)
    rvc_path = rvc_convert(tts_path)
    play_audio(rvc_path)