import torch
from diffusers import StableVideoDiffusionPipeline
from diffusers.utils import load_image, export_to_video
from PIL import Image
import numpy as np
from pathlib import Path
from datetime import datetime
import config


class SVDGenerator:
    def __init__(self):
        """Initialize the SVD pipeline with configured device."""
        print(f"Loading SVD model on device: {config.DEVICE}")
        
        self.pipe = StableVideoDiffusionPipeline.from_pretrained(
            config.MODEL_ID,
            torch_dtype=torch.float16 if config.DEVICE == "cuda" else torch.float32,
            variant="fp16" if config.DEVICE == "cuda" else None,
            use_auth_token=config.HF_TOKEN
        )
        
        if config.DEVICE == "cuda":
            self.pipe.enable_model_cpu_offload()
        else:
            self.pipe = self.pipe.to(config.DEVICE)
        
        print("SVD model loaded successfully")
    
    def preprocess_image(self, image: Image.Image, target_size=(1024, 576)) -> Image.Image:
        """
        Preprocess input image to optimal dimensions for SVD.
        
        Args:
            image: Input PIL Image
            target_size: Desired output size (width, height)
        
        Returns:
            Resized and center-cropped PIL Image
        """
        # Resize maintaining aspect ratio
        img_ratio = image.width / image.height
        target_ratio = target_size[0] / target_size[1]
        
        if img_ratio > target_ratio:
            # Image is wider - fit to height
            new_height = target_size[1]
            new_width = int(new_height * img_ratio)
        else:
            # Image is taller - fit to width
            new_width = target_size[0]
            new_height = int(new_width / img_ratio)
        
        image = image.resize((new_width, new_height), Image.LANCZOS)
        
        # Center crop to target size
        left = (new_width - target_size[0]) // 2
        top = (new_height - target_size[1]) // 2
        right = left + target_size[0]
        bottom = top + target_size[1]
        
        return image.crop((left, top, right, bottom))
    
    def generate_video(
        self,
        image: Image.Image,
        motion_bucket_id: int = config.DEFAULT_MOTION_BUCKET_ID,
        fps: int = config.DEFAULT_FPS,
        decode_chunk_size: int = config.DEFAULT_DECODE_CHUNK_SIZE,
        noise_aug_strength: float = config.DEFAULT_NOISE_AUG_STRENGTH,
        seed: int = None
    ) -> Path:
        """
        Generate video from input image using SVD.
        
        Args:
            image: Input PIL Image
            motion_bucket_id: Motion intensity (1-255, higher = more motion)
            fps: Output frames per second
            decode_chunk_size: Chunk size for decoding (lower = less VRAM)
            noise_aug_strength: Noise augmentation strength
            seed: Random seed for reproducibility
        
        Returns:
            Path to generated video file
        """
        # Preprocess image
        processed_image = self.preprocess_image(image)
        
        # Set seed for reproducibility
        if seed is not None:
            generator = torch.manual_seed(seed)
        else:
            generator = None
        
        print(f"Generating video with motion_bucket_id={motion_bucket_id}, fps={fps}")
        
        # Generate video frames
        frames = self.pipe(
            processed_image,
            height=576,
            width=1024,
            num_frames=config.NUM_FRAMES,
            num_inference_steps=config.NUM_INFERENCE_STEPS,
            motion_bucket_id=motion_bucket_id,
            fps=fps,
            decode_chunk_size=decode_chunk_size,
            noise_aug_strength=noise_aug_strength,
            generator=generator
        ).frames[0]
        
        # Save video
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = config.OUTPUT_DIR / f"svd_output_{timestamp}.mp4"
        
        export_to_video(frames, str(output_path), fps=fps)
        
        print(f"Video saved to: {output_path}")
        return output_path
