
import gradio as gr
import google.generativeai as genai
import os

API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-3.5-flash")

def generate_content(content_type, user_prompt):
    try:
        full_prompt = f"Write a professional {content_type} based on this request: {user_prompt}"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"ERROR DETAILS: {str(e)}"

with gr.Blocks(title="ContentCraft AI") as app:
    gr.Markdown("# ✨ ContentCraft AI")
    gr.Markdown("### Your AI-powered content generation assistant")
    
    with gr.Row():
        with gr.Column():
            content_type = gr.Dropdown(
                choices=["Email", "LinkedIn Post", "Product Description", "Blog Introduction", "Social Media Caption"],
                label="Content Type",
                value="Email"
            )
            user_prompt = gr.Textbox(
                label="What do you need?",
                placeholder="e.g., Write an email to my boss requesting leave for 3 days",
                lines=4
            )
            generate_btn = gr.Button("Generate Content", variant="primary")
        
        with gr.Column():
            output = gr.Textbox(label="Generated Content", lines=12)
    
    generate_btn.click(fn=generate_content, inputs=[content_type, user_prompt], outputs=output)

if __name__ == "__main__":
    app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
