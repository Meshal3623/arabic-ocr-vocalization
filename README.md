# Arabic OCR & Number Vocalization Pipeline

A multimodal machine learning application that bridges computer vision and audio playback. The system extracts multi-digit Arabic numbers from images, classifies them using a custom Convolutional Neural Network (CNN), mathematically reconstructs the integer, and vocalizes the result in natural Arabic audio. 

Built entirely in Python, running locally without relying on any external or cloud APIs.

## Features
- **Custom Trained CNN**: Model trained on a synthetic dataset of 10,000 augmented digits.
- **Dynamic Multi-Digit Segmentation**: Uses OpenCV vertical projection algorithms to slice multi-digit strings (e.g. ١٢٣) into distinct character inputs.
- **Smart Scaling**: Algorithmic centering and padding to ensure all digit variants (from tall ١ to wide ٥ and tiny ٠) feed cleanly into the 28x28 grayscale CNN.
- **Number Vocalization**: Deterministic grammar parser translates any base-10 integer from 0 to 1,000,000 into spoken Arabic, driving a `pygame` integration for instant audio feedback.
- **Streamlit UI**: Simple, single-page web interface for uploading images and viewing results.

## Architecture

1. **User Uploads Image** via Streamlit UI.
2. **Vision Pipeline (`vision_pipeline.py`)**: OpenCV grayscales, thresholds, and segments distinct digits via projection profiling.
3. **CNN Classification (`app.py`)**: A specialized TensorFlow CNN (Conv2D × 2, BatchNorm, MaxPool, Dense 128, Dropout) classifies each segmented digit independently.
4. **Number Reconstruction**: Predictions are concatenated into a base-10 integer.
5. **Grammar Translation (`audio_engine.py`)**: A recursive parser translates the integer to grammatical Arabic (e.g., ١٥٠ → "مئة و خمسين").
6. **Audio Orchestration**: The audio module fetches matching pre-recorded MP3 components and sequences them via Pygame for playback.

## Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/Meshal3623/arabic-ocr-vocalization.git
cd arabic-ocr-vocalization
```

**2. Create a virtual environment (Optional but recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Generate Synthetic Audio Assets**
To avoid privacy issues with distributing personal voice recordings, this repository generates exactly matched Arabic word audio files using Google Text-to-Speech (gTTS). Run the following script once before starting the app to generate the `num/` folder contents:
```bash
python generate_audio.py
```

*(Optional: Place the `simpo.ttf` font file inside `assets/fonts/` if you intend to rerun the synthetic dataset generator `generate_data.py`).*

## Running the Application

Execute the Streamlit application:
```bash
streamlit run app.py
```

## Dataset Generation & Training

If you want to re-generate the dataset or re-train the model:

**Generate 10,000 augmented images:**
```bash
python generate_data.py
```

**Train the CNN:**
```bash
python train.py
```
This will compile the model, train using early stopping over a 20% validation split, and save the resulting weights as `simplified_arabic_digit_model.h5`.
