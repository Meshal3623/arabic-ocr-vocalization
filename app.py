import streamlit as st
from PIL import Image
import numpy as np
import tensorflow as tf
from vision_pipeline import extract_digits_auto
from audio_engine import parse_arabic_numbers, convert_number_to_words, play_number_as_audio

# Load Model
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("simplified_arabic_digit_model.h5")

try:
    model = load_model()
except Exception as e:
    st.error(f"Failed to load model: {e}")
    model = None

arabic_digits = ['٠', '١', '٢', '٣', '٤', '٥', '٦', '٧', '٨', '٩']

# Streamlit UI
st.title("🔢 Arabic OCR & Number Vocalization")
st.write("Upload an image containing Arabic digits (e.g., ١٢٣٤٥). The system will extract, predict, and speak the number.")

uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    pil_image = Image.open(uploaded_file).convert("RGB")
    st.image(pil_image, caption="📷 Original Image", use_container_width=True)

    if model:
        digits = extract_digits_auto(pil_image, margin=10, max_size=24)

        if digits:
            st.write("### 🔍 Digit Predictions:")
            prediction = ""
            cols = st.columns(len(digits))

            for i, (digit_img, display_img) in enumerate(digits):
                pred = model.predict(digit_img)
                digit = np.argmax(pred)
                prediction += arabic_digits[digit]

                with cols[i]:
                    st.image(display_img, width=48)
                    st.markdown(f"<div style='text-align: center; font-size: 20px;'>{arabic_digits[digit]}</div>", unsafe_allow_html=True)

            number = parse_arabic_numbers(prediction)
            
            # Application limit check
            if number > 1000000:
                st.error("❌ Number exceeds the application limit (1,000,000)")
            else:
                st.success(f"### 🧠 Final Output: **{prediction}**")
                play_number_as_audio(convert_number_to_words(number))
        else:
            st.warning("❗ No clear digits found in the image.")
