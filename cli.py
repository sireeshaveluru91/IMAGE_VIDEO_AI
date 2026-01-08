#!/usr/bin/env python3
"""
Command-line interface for SVD video generation.
Usage: python cli.py <image_path> [--motion 127] [--fps 6] [--seed 42]
"""

import argparse
from pathlib import Path
from PIL import Image
from svd_pipeline import SVDGenerator
import config


def main():
    parser = argparse.ArgumentParser(description="Generate video from image using SVD")
    parser.add_argument("image", type=str, help="Path to input image")
    parser.add_argument("--motion", type=int, default=config.DEFAULT_MOTION_BUCKET_ID,
                        help="Motion bucket ID (1-255, default: 127)")
    parser.add_argument("--fps", type=int, default=config.DEFAULT_FPS,
                        help="Frames per second (default: 6)")
    parser.add_argument("--decode-chunk", type=int, default=config.DEFAULT_DECODE_CHUNK_SIZE,
                        help="Decode chunk size (default: 8)")
    parser.add_argument("--seed", type=int, default=None,
                        help="Random seed for reproducibility")
    parser.add_argument("--output", type=str, default=None,
                        help="Output video path (default: auto-generated)")
    
    args = parser.parse_args()
    
    # Load image
    image_path = Path(args.image)
    if not image_path.exists():
        print(f"Error: Image not found at {image_path}")
        return
    
    image = Image.open(image_path).convert("RGB")
    print(f"Loaded image: {image_path} ({image.size})")
    
    # Initialize generator
    print("Initializing SVD generator...")
    generator = SVDGenerator()
    
    # Generate video
    output_path = generator.generate_video(
        image=image,
        motion_bucket_id=args.motion,
        fps=args.fps,
        decode_chunk_size=args.decode_chunk,
        seed=args.seed
    )
    
    print(f"\n✅ Video generated successfully!")
    print(f"📁 Output: {output_path}")
    
    # Optionally copy to custom output path
    if args.output:
        import shutil
        shutil.copy(output_path, args.output)
        print(f"📁 Copied to: {args.output}")


if __name__ == "__main__":
    main()
