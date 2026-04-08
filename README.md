# 🧠 Text to Image Generator

A Streamlit app that converts text prompts into images using Hugging Face's Stable Diffusion model.

## 🔧 Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install streamlit diffusers transformers accelerate torch pillow
```

### 2. Login to Hugging Face

```bash
huggingface-cli login
```

Paste your token from [Hugging Face](https://huggingface.co/settings/tokens). Get one if you don't have it.

## ▶️ Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📝 Usage

1. Enter your text prompt in the text area
2. Click "Generate Image 🚀"
3. Wait for the AI to generate the image
4. The image will be displayed and saved as `generated_image.png`

## 💡 Features

- ✅ Text-to-image generation using Stable Diffusion
- ✅ GPU support (CUDA optimized)
- ✅ Model caching for faster subsequent generations
- ✅ Auto-detection of available hardware
- ✅ Image saving functionality

## 🎨 Customization

You can customize:
- Default prompt in the text area
- Model ID (e.g., `runwayml/stable-diffusion-v1-5`)
- Image size, guidance scale, and more

## ⚙️ System Requirements

- Python 3.8+
- GPU (NVIDIA with CUDA) recommended for faster generation
- ~8GB VRAM minimum for GPU, or CPU with 16GB+ RAM

## 📦 Model Info

- **Model**: Runway Stable Diffusion v1.5
- **Size**: ~4GB
- **First Run**: Takes longer (downloads model)
- **Subsequent Runs**: Faster (model cached)
