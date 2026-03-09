import os
from gtts import gTTS
import time

def generate_audio_files():
    # Dictionary mapping Arabic words to required filenames
    words_to_audio = {
        "صفر": "num/0.mp3",
        "واحد": "num/1.mp3",
        "اثنان": "num/2.mp3",
        "ثلاثة": "num/3.mp3",
        "أربعة": "num/4.mp3",
        "خمسة": "num/5.mp3",
        "ستة": "num/6.mp3",
        "سبعة": "num/7.mp3",
        "ثمانية": "num/8.mp3",
        "تسعة": "num/9.mp3",
        "عشرة": "num/10.mp3",
        "احدا": "num/11.mp3",
        "اثنا": "num/12.mp3",
        "عشرين": "num/20.mp3",
        "ثلاثين": "num/30.mp3",
        "أربعين": "num/40.mp3",
        "خمسين": "num/50.mp3",
        "ستين": "num/60.mp3",
        "سبعين": "num/70.mp3",
        "ثمانين": "num/80.mp3",
        "تسعين": "num/90.mp3",
        "مئة": "num/100.mp3",
        "مئتين": "num/200.mp3",
        "ألف": "num/1000.mp3",
        "ألفين": "num/2000.mp3",
        "آلاف": "num/آلاف.mp3",
        "مليون": "num/1000000.mp3",
        "و": "num/و.mp3",
        "عشر": "num/عشر.mp3"
    }

    # Ensure output directory exists
    os.makedirs("num", exist_ok=True)
    
    print("Starting generation of synthetic Arabic audio files...")
    
    for word, filename in list(words_to_audio.items()):
        print(f"Generating audio for '{word}' -> {filename}...")
        try:
            tts = gTTS(text=word, lang='ar')
            tts.save(filename)
            time.sleep(0.5) # Slight delay to avoid hitting API rate limits instantly
        except Exception as e:
            print(f"Error generating {word}: {e}")

    print("Audio generation complete.")

if __name__ == "__main__":
    generate_audio_files()
