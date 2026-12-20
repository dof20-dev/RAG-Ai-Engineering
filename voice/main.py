from listen import listen
from speak_silero import speak

VOICE = "eugene"

print("Нажми Enter и говори. Скажи 'стоп', чтобы выйти.")
while True:
    input()
    text = listen(5)
    print("Ты сказал:", text)
    if "стоп" in text.lower():
        speak("До свидания.", speaker=VOICE)
        break
    if text:
        speak(f"Вы сказали: {text}", speaker=VOICE)
    else:
        speak("Я ничего не услышал.", speaker=VOICE)