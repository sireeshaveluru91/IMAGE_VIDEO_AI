import gradio as gr
from PIL import Image
from svd_pipeline import SVDGenerator
import config

# Initialize SVD generator (loads model)
print("Initializing SVD Generator...")
generator = SVDGenerator()
print("Ready!")


def generate_video_interface(
    image: Image.Image,
    motion_bucket_id: int,
    fps: int,
    decode_chunk_size: int,
    seed: int = -1
):
    """
    Gradio interface function for video generation.
    
    Args:
        image: Input image from Gradio
        motion_bucket_id: Motion intensity slider value
        fps: FPS slider value
        decode_chunk_size: Decode chunk size slider value
        seed: Random seed (-1 for random)
    
    Returns:
        Path to generated video
    """
    if image is None:
        return None
    
    # Use seed if provided, otherwise None for random
    actual_seed = seed if seed >= 0 else None
    
    try:
        output_path = generator.generate_video(
            image=image,
            motion_bucket_id=motion_bucket_id,
            fps=fps,
            decode_chunk_size=decode_chunk_size,
            seed=actual_seed
        )
        return str(output_path)
    except Exception as e:
        print(f"Error generating video: {e}")
        raise gr.Error(f"Generation failed: {str(e)}")


# Build Gradio interface
with gr.Blocks(title="SVD Image-to-Video") as demo:
    gr.Markdown("# 🎬 Stable Video Diffusion - Image to Video")
    gr.Markdown(
        "Generate short videos from static images using Stable Video Diffusion. "
        "Upload an image and adjust parameters to control motion and quality."
    )
    
    with gr.Row():
        with gr.Column(scale=1):
            image_input = gr.Image(
                label="Input Image",
                type="pil",
                sources=["upload", "clipboard", "webcam"]
            )
            
            with gr.Accordion("Parameters", open=True):
                motion_slider = gr.Slider(
                    minimum=1,
                    maximum=255,
                    value=config.DEFAULT_MOTION_BUCKET_ID,
                    step=1,
                    label="Motion Bucket ID",
                    info="Higher values = more motion (1-255)"
                )
                
                fps_slider = gr.Slider(
                    minimum=5,
                    maximum=30,
                    value=config.DEFAULT_FPS,
                    step=1,
                    label="FPS",
                    info="Output frames per second"
                )
                
                decode_slider = gr.Slider(
                    minimum=1,
                    maximum=25,
                    value=config.DEFAULT_DECODE_CHUNK_SIZE,
                    step=1,
                    label="Decode Chunk Size",
                    info="Lower = less VRAM usage (but slower)"
                )
                
                seed_input = gr.Number(
                    value=-1,
                    label="Seed",
                    info="-1 for random seed",
                    precision=0
                )
            
            generate_btn = gr.Button("Generate Video", variant="primary", size="lg")
        
        with gr.Column(scale=1):
            video_output = gr.Video(
                label="Generated Video",
                autoplay=True
            )
            
            gr.Markdown(
                """
                ### Tips:
                - **Best input**: 1024x576 or 16:9 aspect ratio images
                - **Motion Bucket**: 80-127 for subtle, 128-180 for moderate, 180+ for intense
                - **First run**: Model download (~10GB) will take a few minutes
                - **Generation time**: 2-5 minutes on GPU, longer on CPU
                """
            )
    
    # Connect interface
    generate_btn.click(
        fn=generate_video_interface,
        inputs=[image_input, motion_slider, fps_slider, decode_slider, seed_input],
        outputs=video_output
    )
    
    # Example
    gr.Examples(
        examples=[
            ["examples/example1.jpg", 127, 6, 8, -1],
        ],
        inputs=[image_input, motion_slider, fps_slider, decode_slider, seed_input],
        outputs=video_output,
        fn=generate_video_interface,
        cache_examples=False
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
