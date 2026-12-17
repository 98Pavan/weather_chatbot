# Umbrella Agent

A small AI agent that checks real weather and tells you if you need an umbrella.

## How it works
- The LLM (Gemini) decides when to check the weather.
- The tool in tools.py gets live weather from Open-Meteo (free, no key).
- agent.py runs the loop and keeps short-term memory.

## Setup
1. Create a virtual environment: python -m venv .venv
2. Turn it on: .venv\Scripts\activate
3. Install packages: pip install -r requirements.txt
4. Create a .env file with: GEMINI_API_KEY=your-key-here
5. Run: python agent.py

## Important
Never upload the .env file. It holds my secret key.