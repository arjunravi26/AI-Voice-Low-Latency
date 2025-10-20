import asyncio
import time
from speech_recogonizer import record_audio, transcribe_audio
from chat import generate_response
from text_to_speech import text_to_speech

async def voice_assistant():
    while True:
        start_time = time.perf_counter()
        audio = record_audio()  # assuming this is synchronous
        transcription = transcribe_audio(audio)
        print(f"You said: {transcription}")

        llm_response = generate_response(transcription)
        print(f"Assistant: {llm_response}")

        await text_to_speech(llm_response)  # ✅ await instead of asyncio.run()

        print(f"Total time taken is {time.perf_counter() - start_time}")

if __name__ == "__main__":
    asyncio.run(voice_assistant())  # ✅ single event loop for the whole app
