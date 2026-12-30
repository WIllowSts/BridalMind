import sys
from pathlib import Path

import gradio as gr

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from vector_search import ask


def respond(message, history):
    if not message.strip():
        return history, ""

    result = ask(message)

    answer = result["answer"]
    sources = result["sources"]

    source_text = "\n".join(
        f"- {s['name']} ({s['collection']})"
        for s in sources
    )

    full_answer = f"{answer}\n\n**Sources:**\n{source_text}"

    history.append({
        "role": "user",
        "content": message
    })

    history.append({
        "role": "assistant",
        "content": full_answer
    })

    return history, ""


with gr.Blocks(
    title="BridalMind — AI Wedding Assistant",
    theme=gr.themes.Soft(
        primary_hue="rose",
        secondary_hue="stone",
        neutral_hue="slate"
    ),
    css="""
    .gradio-container {
        max-width: 1000px !important;
        margin: auto !important;
    }

    #app-title {
        text-align: center;
        padding: 25px 0;
    }

    #app-title h1 {
        font-size: 38px;
        color: #9b6877;
        letter-spacing: 2px;
    }

    #app-title p {
        color: #777;
        font-size: 16px;
    }
    """
) as demo:
    gr.Markdown(
        """
        # BridalMind
        ### Your Personal AI Wedding Dress Assistant

        Discover your perfect wedding dress.
        Ask about collections, prices, styles and dress details.
        """,
        elem_id="app-title"
    )

    chatbot = gr.Chatbot(
        label="BridalMind Chat",
        height=500
    )

    with gr.Row():
        message = gr.Textbox(
            placeholder="Ask about a wedding dress...",
            label="Your question",
            scale=4
        )

        send = gr.Button("Ask", variant="primary", scale=1)

    clear = gr.Button("Clear chat")

    send.click(
        fn=respond,
        inputs=[message, chatbot],
        outputs=[chatbot, message]
    )

    message.submit(
        fn=respond,
        inputs=[message, chatbot],
        outputs=[chatbot, message]
    )

    clear.click(
        fn=lambda: [],
        inputs=None,
        outputs=chatbot
    )


if __name__ == "__main__":
    demo.launch()
