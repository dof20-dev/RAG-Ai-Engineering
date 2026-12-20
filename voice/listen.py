import sounddevice as sd
from faster_whisper import WhisperModel

RATE = 16000
model = WhisperModel("small", device="cpu", compute_type="int8")


def listen(seconds=5):
    audio = sd.rec(int(seconds * RATE), samplerate=RATE, channels=1, dtype="float32")
    sd.wait()
    segments, _ = model.transcribe(audio.flatten(), language="ru")
    return " ".join(s.text for s in segments).strip()


if __name__ == "__main__":
    print("Говори 5 секунд...")
    print("Распознано:", listen())