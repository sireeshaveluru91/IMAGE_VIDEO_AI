import gradio as gr
from PIL import Image, ImageFilter
import numpy as np
from pathlib import Path
from datetime import datetime

# Create outputs directory
OUTPUT_DIR = Path("./outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

def create_simple_animation(image: Image.Image, num_frames: int = 10, motion_intensity: float = 2.0):
    """
    Create a simple animation by applying transforms to the input image.
    This is a placeholder until the full SVD model loads.
    """
    if image is None:
        return None
    
    frames = []
    width, height = image.size
    
    for i in range(num_frames):
        # Create variations using simple transforms
        frame = image.copy()
        
        # Apply slight zoom and rotate
        angle = (i - num_frames/2) * (motion_intensity / 2)
        scale = 1.0 + (motion_intensity / 100) * np.sin(i / num_frames * np.pi)
        
        # Resize with zoom effect
        new_size = (int(width * scale), int(height * scale))
        frame = frame.resize(new_size, Image.LANCZOS)
        
        # Crop back to original size
        left = (frame.width - width) // 2
        top = (frame.height - height) // 2
        frame = frame.crop((left, top, left + width, top + height))
        
        # Rotate
        frame = frame.rotate(angle, Image.BICUBIC, fillcolor=(255, 255, 255))
        
        frames.append(np.array(frame))
    
    # Save as GIF (doesn't require ffmpeg)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = OUTPUT_DIR / f"simple_anim_{timestamp}.gif"
    
    import imageio
    imageio.mimsave(str(output_path), frames, fps=6, loop=0)
    
    return str(output_path)


with gr.Blocks(title="Image-to-Video Demo") as demo:
    gr.Markdown("# 🎬 Image-to-Video Demo")
    gr.Markdown(
        "Upload an image to generate a simple animated video. "
        "**Note**: This is a basic demo using image transforms. For AI-powered video generation with SVD, run `python app.py`"
    )
    
    with gr.Row():
        with gr.Column(scale=1):
            image_input = gr.Image(
                label="Input Image",
                type="pil",
                sources=["upload", "clipboard", "webcam"]
            )
            
            with gr.Accordion("Parameters", open=True):
                frames_slider = gr.Slider(
                    minimum=5,
                    maximum=30,
                    value=10,
                    step=1,
                    label="Number of Frames",
                    info="More frames = longer video"
                )
                
                motion_slider = gr.Slider(
                    minimum=0.5,
                    maximum=10.0,
                    value=2.0,
                    step=0.5,
                    label="Motion Intensity",
                    info="Higher values = more movement"
                )
            
            generate_btn = gr.Button("Generate Animation", variant="primary", size="lg")
        
        with gr.Column(scale=1):
            video_output = gr.Image(
                label="Generated Animation (GIF)",
                type="filepath"
            )
            
            gr.Markdown(
                """
                ### About:
                - This demo creates simple animations using image transforms
                - For AI-powered video generation:
                  - Install dependencies: `pip install -r requirements.txt`
                  - Run full SVD app: `python app.py`
                  - First run downloads ~10GB AI model
                """
            )
    
    generate_btn.click(
        fn=create_simple_animation,
        inputs=[image_input, frames_slider, motion_slider],
        outputs=video_output
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
