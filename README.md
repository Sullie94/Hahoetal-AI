# 🎭 Hahoetal AI (하회탈 AI)

An AI-powered Korean traditional mask that listens, thinks, and speaks.
Built with Raspberry Pi, Claude API, and VARCO Voice (NC AI).

## Demo
> Coming soon

## Tech Stack
- **STT**: OpenAI Whisper
- **LLM**: Claude API (Anthropic)
- **TTS**: VARCO Voice (NC AI)
- **Hardware**: Raspberry Pi Zero 2W + SG90 Servo + INMP441 Mic + Pi Camera

## Setup

### 1. Clone the repo
git clone https://github.com/yourname/hahoetal-ai.git

### 2. Install dependencies
pip install -r requirements.txt

### 3. Set up environment variables
cp .env.example .env
# .env 파일에 API 키 입력

### 4. Run
python main.py

## Hardware
- Korean traditional wooden mask (하회탈)
- Raspberry Pi Zero 2W
- SG90 Servo Motor (jaw movement)
- INMP441 MEMS Microphone
- Pi Camera Module
- MAX98357 Amplifier + Speaker

## How it works
1. Camera detects a person approaching
2. Microphone captures voice input
3. Whisper converts speech to text
4. Claude generates a response as a 1000-year-old Korean goblin
5. VARCO Voice (NC AI) synthesizes the response
6. Servo motor moves the jaw in sync with speech