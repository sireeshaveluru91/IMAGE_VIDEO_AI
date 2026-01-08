import gradio as gr

def test_handler(text):
    return f"Echo: {text}"

with gr.Blocks() as demo:
    gr.Markdown("# Test Server")
    text_input = gr.Textbox(label="Input")
    text_output = gr.Textbox(label="Output")
    btn = gr.Button("Submit")
    btn.click(test_handler, inputs=text_input, outputs=text_output)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
