import numpy as np
import cv2

# دالة لتوسيط الرقم داخل 28x28 بدون تشويه
def center_digit(digit_img, max_size=24):
    coords = cv2.findNonZero(digit_img)
    if coords is None:
        return np.ones((28, 28), dtype=np.uint8) * 255

    x, y, w, h = cv2.boundingRect(coords)
    padding = 6
    x = max(x - padding, 0)
    y = max(y - padding, 0)
    w = min(w + 2 * padding, digit_img.shape[1] - x)
    h = min(h + 2 * padding, digit_img.shape[0] - y)

    digit_cropped = digit_img[y:y+h, x:x+w]

    canvas = np.ones((28, 28), dtype=np.uint8) * 255

    area = w * h
    ratio = w / h if h != 0 else 1

    # تعريف منطق الحجم الذكي
    if ratio < 0.3 or h > w * 2:         # رقم ١: نحيف جدًا وطويل
        target_w = 28
        target_h = 28
    elif ratio > 1.3 or w > h * 1.5:     # رقم ٠ أو ٨: عريض أو دائري
        target_w = 16
        target_h = 16
    elif area < 200:                    # رقم صغير جدًا (٠ غالبًا)
        target_w = 14
        target_h = 14
    else:
        target_w = 20
        target_h = 24

    digit_resized = cv2.resize(digit_cropped, (target_w, target_h), interpolation=cv2.INTER_AREA)

    y_offset = (28 - digit_resized.shape[0]) // 2
    x_offset = (28 - digit_resized.shape[1]) // 2
    canvas[y_offset:y_offset + digit_resized.shape[0],
           x_offset:x_offset + digit_resized.shape[1]] = digit_resized

    return 255 - canvas

# دالة لحساب عدد الأرقام بناءً على الإسقاط العمودي
def count_digits_by_projection(binary_img, threshold=10):
    vertical_sum = np.sum(binary_img, axis=0)
    in_digit = False
    count = 0
    for value in vertical_sum:
        if value > threshold and not in_digit:
            in_digit = True
            count += 1
        elif value <= threshold and in_digit:
            in_digit = False
    return count

# دالة لاستخراج الأرقام من الصورة باستخدام الإسقاط العمودي
def extract_digits_auto(pil_image, margin=10, max_size=24):
    # تحويل الصورة إلى اللون الرمادي
    gray = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2GRAY)
    
    # تطبيق threshold ثابت
    _, binary = cv2.threshold(gray, 130, 255, cv2.THRESH_BINARY_INV)

    # الكشف عن الأرقام بناءً على الفروقات بين اللون الأسود والرمادي
    vertical_sum = np.sum(binary, axis=0)
    cols = np.where(vertical_sum > 10)[0]
    if len(cols) == 0:
        return []

    start = max(cols[0] - margin, 0)
    end = min(cols[-1] + margin, binary.shape[1])
    digit_strip = binary[:, start:end]

    digit_count = count_digits_by_projection(digit_strip)
    if digit_count == 0:
        return []

    region_width = digit_strip.shape[1]
    digit_width = region_width // digit_count

    digit_images = []
    for i in range(digit_count):
        sx = i * digit_width
        ex = sx + digit_width
        digit = digit_strip[:, sx:ex]

        centered = center_digit(digit, max_size)
        digit_norm = centered.astype("float32") / 255.0
        digit_norm = digit_norm.reshape(1, 28, 28, 1)
        digit_images.append((digit_norm, centered))

    return digit_images
