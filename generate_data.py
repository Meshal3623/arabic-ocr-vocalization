from PIL import Image, ImageDraw, ImageFont
import os
import random

arabic_digits = ['٠', '١', '٢', '٣', '٤', '٥', '٦', '٧', '٨', '٩']
font_path = "assets/fonts/simpo.ttf"
output_dir = 'arabic_digit_dataset_final'

# إعدادات الخط الخاصة بكل رقم
font_sizes = {
    '٠': 100,   # حجم الرقم ٠
    '١': 50,    # حجم باقي الأرقام
    '٢': 31,
    '٣': 28,
    '٤': 40,
    '٥': 37,
    '٦': 37,
    '٧': 35,
    '٨': 40,
    '٩': 35
}

img_size = (84, 84)
crop_size = (28, 28)

preview_dir = os.path.join(output_dir, "preview")
os.makedirs(preview_dir, exist_ok=True)

for i, digit in enumerate(arabic_digits):
    digit_folder = os.path.join(output_dir, str(i))
    os.makedirs(digit_folder, exist_ok=True)

    for img_index in range(1000):
        # إنشاء صورة فارغة بحجم أكبر
        img = Image.new('L', img_size, color=255)
        draw = ImageDraw.Draw(img)
        font = ImageFont.truetype(font_path, font_sizes[digit])

        bbox = draw.textbbox((0, 0), digit, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        # حساب التوسيط الأفقي
        x = (img_size[0] - text_width) // 2 - bbox[0]
        y = (img_size[1] - text_height) // 2 - bbox[1]

        # إذا كان الرقم ٠، رفعه قليلاً ليكون في نفس الموضع مثل الرقم ٨
        if digit == '٠':
            y = (img_size[1] - text_height) // 2 - bbox[1] + 8  # توسيط عمودي دقيق

        draw.text((x, y), digit, font=font, fill=0)

        # إضافة عملية التدوير بشكل عشوائي
        angle = random.uniform(-10, 10)  # تدوير عشوائي بين -10 و 10 درجة
        img = img.rotate(angle, fillcolor=255)

        # إضافة عملية الإزاحة (shift) بشكل عشوائي
        max_shift = 4  # الحد الأقصى للإزاحة
        x_shift = random.randint(-max_shift, max_shift)
        y_shift = random.randint(-max_shift, max_shift)
        img = img.transform(img_size, Image.AFFINE, (1, 0, x_shift, 0, 1, y_shift), fillcolor=255)

        # قص 28x28 من المركز
        left = (img_size[0] - crop_size[0]) // 2
        top = (img_size[1] - crop_size[1]) // 2
        cropped = img.crop((left, top, left + crop_size[0], top + crop_size[1]))

        # حفظ المعاينة لأول صورة فقط
        if img_index == 0:
            cropped.save(os.path.join(preview_dir, f"{i}_{digit}.png"))

        # حفظ الصورة النهائية
        cropped.save(os.path.join(digit_folder, f"{img_index}.png"))
