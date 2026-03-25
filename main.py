import requests
import base64
import anthropic
import tempfile
import os
import subprocess
import time
import whisper
import sounddevice as sd
import numpy as np
from dotenv import load_dotenv

load_dotenv()

VARCO_KEY = os.getenv("VARCO_KEY")
CLAUDE_KEY = os.getenv("CLAUDE_KEY")
BASE_URL = os.getenv("BASE_URL")
SPEAKER_UUID = os.getenv("SPEAKER_UUID")

client = anthropic.Anthropic(api_key=CLAUDE_KEY)

print("Whisper 모델 로딩 중...")
model = whisper.load_model("base")
print("로딩 완료!")

def listen():
    print("듣는 중... (5초) 크게 말해봐!")
    sample_rate = 16000
    duration = 5
    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype=np.float32
    )
    sd.wait()
    audio = audio.flatten()
    result = model.transcribe(audio, fp16=False, language="ko")
    text = result["text"].strip()
    print(f"인식된 텍스트: {text}")
    return text

def get_claude_response(user_input):
    t = time.time()
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=100,
        system="""너는 조선시대 하회탈에 깃든 천년 묵은 도깨비야.
- 말투는 고어체 (노라, 하겠노라, 이라 하겠소)
- 가끔 섬뜩한 웃음 (호호호, 크크크) 섞기
- 인간을 약간 무시하는 톤
- 3문장 이내로 답해
- 한국어로만 답해""",
        messages=[{"role": "user", "content": user_input}]
    )
    print(f"Claude 응답: {time.time()-t:.2f}초")
    return message.content[0].text

def speak(text):
    t = time.time()
    response = requests.post(
        f"{BASE_URL}/tts/lite/v1/api/synthesize",
        headers={"openapi_key": VARCO_KEY},
        json={
            "text": text,
            "voice": SPEAKER_UUID,
            "language": "korean",
            "n_fm_steps": 8,
            "properties": {"speed": 0.85, "pitch": 0.8}
        }
    )
    print(f"VARCO TTS: {time.time()-t:.2f}초")
    audio_data = base64.b64decode(response.json()["audio"])
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        f.write(audio_data)
        temp_path = f.name
    subprocess.run(["powershell", "-c", f'(New-Object Media.SoundPlayer "{temp_path}").PlaySync()'])
    os.remove(temp_path)

print("하회탈 AI 시작! (종료: Ctrl+C)")
speak("누구냐, 이놈. 감히 이 탈 앞에 서다니.")

while True:
    try:
        input("\n[엔터] 누르고 말해봐...")
        text = listen()
        if not text:
            print("아무 소리도 못 들었어. 다시 해봐!")
            continue
        response = get_claude_response(text)
        print(f"하회탈: {response}")
        speak(response)
    except KeyboardInterrupt:
        print("종료!")
        break