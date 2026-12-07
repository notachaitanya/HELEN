
import pyaudio
import wave
import whisper
import ctypes

model = whisper.load_model("base")

CHUNK = 3200

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)


def listen(stop_event):

    audio = pyaudio.PyAudio()

    stream = audio.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=16000,
        input=True,
        frames_per_buffer=CHUNK
    )

    frames = []

    print("Recording...")

    try:

        while kernel32.WaitForSingleObject(stop_event, 0) != 0:

            data = stream.read(
                CHUNK,
                exception_on_overflow=False
            )

            frames.append(data)

        print("Shortcut released. Processing audio...")

        if not frames:
            return ""

        with wave.open("voice.wav", "wb") as file:

            file.setnchannels(1)

            file.setsampwidth(
                audio.get_sample_size(pyaudio.paInt16)
            )

            file.setframerate(16000)

            file.writeframes(b"".join(frames))

    finally:

        if stream.is_active():
            stream.stop_stream()

        stream.close()
        audio.terminate()

    result = model.transcribe(
        "voice.wav",
        language="en",
        fp16=False
    )

    return result["text"].strip()
