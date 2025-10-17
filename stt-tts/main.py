import speech_recognition as sr
from gtts import gTTS
import pygame
import io
import os


def speech_to_text():
    """Convert speech to text"""
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Dinliyorum....")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
            print("🔍 Tanımlanıyor....")
            text = recognizer.recognize_google(audio, language="tr-TR")
            print(f"📝 Tanınan metin: {text}")
            return text
        except sr.WaitTimeoutError:
            print("⏰ Zaman aşımı: Ses girişi algılanmadı.")
            return None
        except sr.UnknownValueError:
            print("❌ Üzgünüm, anlayamadım..")
            return None
        except Exception as e:
            print(f"⚠️ Hata: {e}")
            return None


def text_to_speech_gtts(text):
    """Convert text to speech using gTTS (supports Turkish)"""
    if text is None:
        return

    try:
        print(f"🔊 Seslendiriliyor: {text}")

        # Create Turkish speech using gTTS
        tts = gTTS(text=text, lang='tr', slow=False)

        # Save to memory buffer instead of file
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        # Initialize pygame mixer and play
        pygame.mixer.init()
        pygame.mixer.music.load(audio_buffer)
        pygame.mixer.music.play()

        # Wait for playback to finish
        while pygame.mixer.music.get_busy():
            pygame.time.wait(100)

    except Exception as e:
        print(f"Seslendirme hatası: {e}")


def main():
    """Main function"""
    print("=== TÜRKÇE SESLİ ASİSTAN ===")

    while True:
        # Listen for speech
        recognized_text = speech_to_text()

        # Speak back the recognized text
        if recognized_text:
            text_to_speech_gtts(recognized_text)

            # Check for exit command
            if "dur" in recognized_text.lower() or "bitir" in recognized_text.lower():
                text_to_speech_gtts("Program sonlandırılıyor. Hoşça kalın!")
                break


if __name__ == "__main__":
    # Install required packages first:
    # pip install gTTS pygame
    main()