# from playsound import playsound
# import edge_tts
# import os
# import time

# VOICE = "en-GB-SoniaNeural"

# def text_to_speech(text:str="Hai") -> None:
#     OUTPUT_FILE = f"audio{int(time.time())}.mp3"
#     """Text to Speech function"""
#     print(text)
#     communicate = edge_tts.Communicate(text, VOICE)
#     if os.path.exists(OUTPUT_FILE):
#         os.remove(OUTPUT_FILE)
#         time.sleep(2)
#     time.sleep(0.5)
#     communicate.save_sync(OUTPUT_FILE)
#     playsound(OUTPUT_FILE)
#     os.remove(OUTPUT_FILE)




# if __name__ == "__main__":
#     text_to_speech()


import asyncio
import numpy as np
import sounddevice as sd
import edge_tts
import io
import soundfile as sf

VOICE = "en-GB-SoniaNeural"

async def text_to_speech(text):
    # Get audio from Edge TTS
    communicate = edge_tts.Communicate(text, VOICE)
    audio_stream = await communicate.stream()
    audio_data = b"".join([chunk async for chunk in audio_stream])

    # Decode audio bytes into NumPy array using soundfile
    data, samplerate = sf.read(io.BytesIO(audio_data), dtype='float32')

    # Play directly from memory
    sd.play(data, samplerate)
    sd.wait()  # Wait until playback finishes

# if __name__ == "__main__":
#     asyncio.run(play_tts("Hello world, I'm playing without FFmpeg or saving a file!"))
