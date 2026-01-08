import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Model configuration
MODEL_ID = "stabilityai/stable-video-diffusion-img2vid-xt"
NUM_FRAMES = 25
NUM_INFERENCE_STEPS = 25

# Device selection
DEVICE = os.getenv("DEVICE", "cuda" if os.path.exists("/dev/nvidia0") else "mps" if os.uname().sysname == "Darwin" else "cpu")

# Output configuration
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "./outputs"))
OUTPUT_DIR.mkdir(exist_ok=True)

# Hugging Face token (optional, for gated models)
HF_TOKEN = os.getenv("HF_TOKEN", None)

# Default generation parameters
DEFAULT_MOTION_BUCKET_ID = 127
DEFAULT_FPS = 6
DEFAULT_DECODE_CHUNK_SIZE = 8
DEFAULT_NOISE_AUG_STRENGTH = 0.02
