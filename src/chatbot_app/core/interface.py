import gradio as gr

def launch():
    with gr.Blocks(
        title="AI Chat Interface"
    ) as demo:    
        # * Interface Application
        with gr.Row():
            # * Chat Interface
            with gr.Column(scale=1):
                with gr.Column(elem_classes="black-border-container"):
                    dummy_history = [
                        {"role": "user", "content": "Hello! This is a test user message."},
                        {"role": "assistant", "content": "Hi there! This is the AI response with an orange highlight."}
                    ]

                    chatbot = gr.Chatbot(
                        value=dummy_history,
                        label="AI and User Output",
                        height=500,
                        show_label=True
                    )

                    chat_input = gr.Textbox(
                        label="Chat Input",
                        placeholder="Type your message here...",
                        lines=3,
                        show_label=False,
                        elem_classes="chat-input"
                    )

            # * Message Inspector
            with gr.Column(scale=1):
                with gr.Column(elem_classes="black-border-container"):
                    with gr.Tab("Default"):
                        gr.TextArea(label="Test")
                    with gr.Tab("Response"):
                        gr.TextArea(label="Untest")
                    with gr.Tab("RAG"):
                        gr.TextArea(label="TrueTest")
    
                with gr.Row():
                    previous_button = gr.Button(
                        "Previous",
                        elem_classes="button-precious"
                    )
                    next_button = gr.Button(
                        "Next",
                        elem_classes="button-next"
                )

    demo.launch(theme=gr.themes.Citrus())