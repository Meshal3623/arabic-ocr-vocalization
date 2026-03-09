import pygame
import streamlit as st
import os

# تهيئة pygame لتشغيل الصوت
pygame.mixer.init()

# دالة لتشغيل الصوت للرقم
def play_number_as_audio(number_text):
    st.write(number_text)
    words_to_audio = {
        "صفر": "num/0.mp3",
        "واحد": "num/1.mp3",
        "اثنان": "num/2.mp3",
        "ثلاثة": "num/3.mp3",
        "أربعة": "num/4.mp3",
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
        "أربعين": "num/40.mp3",
        "خمسين": "num/50.mp3",
        "ستين": "num/60.mp3",
        "سبعين": "num/70.mp3",
        "ثمانين": "num/80.mp3",
        "تسعين": "num/90.mp3",
        "مئة": "num/100.mp3",
        "مئتين": "num/200.mp3",
        "ألف": "num/1000.mp3",
        "ألفين": "num/2000.mp3",
        "آلاف": "num/آلاف.mp3",
        "مليون": "num/1000000.mp3",
        "و": "num/و.mp3",
        "عشر": "num/عشر.mp3"
    }
    words = number_text.split()
    for word in words:
        word = word.strip()  # إزالة المسافات الزائدة حول الكلمة
        if word in words_to_audio:
            if os.path.exists(words_to_audio[word]):
                play_sound(words_to_audio[word])
            else:
                st.error(f"ملف الصوت غير موجود: {words_to_audio[word]}")
        else:
            # إذا لم يكن هناك ملف صوتي للكلمة
            st.error(f"لا يوجد ملف صوتي للكلمة: {word}")

# دالة لتشغيل الصوت
def play_sound(file_path):
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        clock = pygame.time.Clock()
        while pygame.mixer.music.get_busy():
            clock.tick(10)
    except Exception as e:
        st.error(f"خطأ في تشغيل الصوت: {e}")

# دالة لتحويل الأرقام العربية إلى نص
def parse_arabic_numbers(input_string):
    arabic_to_english = {
        '٠': 0, '١': 1, '٢': 2, '٣': 3, '٤': 4,
        '٥': 5, '٦': 6, '٧': 7, '٨': 8, '٩': 9
    }
    return int(''.join(str(arabic_to_english[char]) for char in input_string if char in arabic_to_english))

# دالة لتحويل الرقم إلى نص عربي
def convert_number_to_words(number):
    if number == 0:
        return "صفر"
    
    units = ["", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة"]
    teens = ["", "عشرة", "عشر", "احدا عشر", "اثنا عشر"]
    tens = ["", "عشرة", "عشرين", "ثلاثين", "أربعين", "خمسين", "ستين", "سبعين", "ثمانين", "تسعين"]
    hundreds = ["", "مئة", "مئتين"]
    thousands = ["", "ألف", "ألفين", "آلاف"]
    milion = "مليون"
    
    if number < 10:
        return units[number]
    elif number == 10:
        return teens[1]
    elif number == 11:
        return teens[3]
    elif number == 12:
        return teens[4]
    elif number < 20:
        return units[number - 10] + " " + teens[2]
    elif number < 100:
        unit_part = units[number % 10]
        ten_part = tens[number // 10]
        if number % 10 == 0:
            return ten_part
        else:
            return unit_part + " و " + ten_part
    elif number < 1000:
        if number < 199:
            result = hundreds[1]
        elif number < 299:
            result = hundreds[2]
        else:
            result = units[number // 100] + " " + hundreds[1]
        remainder = number % 100
        if remainder != 0:
            result += " و " + convert_number_to_words(remainder)
        return result
    elif number < 1000000:
        thousands_num = number // 1000
        remainder = number % 1000
        if thousands_num == 1:
            thousands_text = "ألف"
        elif thousands_num == 2:
            thousands_text = "ألفين"
        elif number < 10000:
            thousands_text = convert_number_to_words(thousands_num) + " آلاف"
        else:
            thousands_text = convert_number_to_words(thousands_num) + " ألف"
        if remainder != 0:
            thousands_text += " و " + convert_number_to_words(remainder)
        return thousands_text
    elif number == 1000000:
        return milion
