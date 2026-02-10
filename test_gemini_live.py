import os
import asyncio
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(http_options={"api_version": "v1beta"}, api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash-native-audio-latest" 

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    speech_config=types.SpeechConfig(
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
                voice_name="Kore"
            )
        )
    )
)

async def test_connect():
    try:
        print(f"Testing connection to {MODEL}...")
        async with client.aio.live.connect(model=MODEL, config=config) as session:
            print("Successfully connected to Gemini Live API!")
            await session.send(input="Hello", end_of_turn=True)
            print("Message sent, waiting for response...")
            async for response in session.receive():
                print(f"Received response: {response}")
                break
    except Exception as e:
        print(f"Connection failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_connect())
