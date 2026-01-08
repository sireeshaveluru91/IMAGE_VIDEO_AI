# SVD Image-to-Video Generator

Generate short videos from static images using Stable Video Diffusion (SVD).

## Features
- Image-to-video generation using SVD-XT (25 frames)
- Web interface via Gradio
- Configurable motion parameters
- GPU acceleration support

## Setup

### 1. Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate  # Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Application
```bash
python app.py
```

The Gradio interface will launch at `http://localhost:7860`

## Usage

1. Upload an image (recommended 1024x576 or similar 16:9 aspect)
2. Adjust parameters:
   - **Motion Bucket**: Controls motion intensity (1-255, default 127)
   - **FPS**: Output frame rate (5-30, default 6)
   - **Decode Chunk Size**: Memory optimization (1-25, default 8)
3. Click "Generate Video"
4. Download the resulting MP4

## Requirements
- Python 3.10-3.12 (PyTorch not yet available for 3.14)
- 16GB+ RAM recommended
- NVIDIA GPU with 12GB+ VRAM (or CPU fallback, slower)
- ~10GB disk space for model weights

**Note**: If using Python 3.14, create a new venv with Python 3.11:
```bash
python3.11 -m venv .venv
```

## Model
Uses `stabilityai/stable-video-diffusion-img2vid-xt` from Hugging Face.
First run downloads the model automatically.
