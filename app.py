"""
Video 7 — a web-based chat UI on top of local Gemma, with Gradio.

Under 30 lines (in spirit) to go from terminal to browser. `gr.ChatInterface`
gives you message bubbles, an input box, and a send button for free. We `yield`
the growing reply so the answer streams live in the browser.

This file is written to run on Gradio 4, 5, and 6:
  - Gradio 4/5 pass history as the "messages" format only if type="messages".
  - Gradio 6 uses the messages format by default and removed the `type` arg.
`normalize_history` accepts either shape, so the chat logic stays the same.

Run:  python app.py   ->   http://127.0.0.1:7860
"""

import os

import gradio as gr
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
MODEL = os.environ.get("GEMMA_MODEL", "gemma4:e2b-it-q4_K_M")


def normalize_history(history):
    """Accept either the messages format (list of {role, content} dicts) or the
    legacy tuples format (list of [user, assistant] pairs) and return messages."""
    messages = []
    for turn in history or []:
        if isinstance(turn, dict):
            messages.append({"role": turn["role"], "content": turn["content"]})
        elif isinstance(turn, (list, tuple)) and len(turn) == 2:
            user_msg, bot_msg = turn
            if user_msg:
                messages.append({"role": "user", "content": user_msg})
            if bot_msg:
                messages.append({"role": "assistant", "content": bot_msg})
    return messages


def chat(message, history):
    # Rebuild the conversation for the model.
    messages = [{"role": "system", "content": "You are a helpful assistant."}]
    messages += normalize_history(history)
    messages.append({"role": "user", "content": message})

    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
    )

    reply = ""
    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            reply += content
            yield reply  # yield (not return) -> live streaming in the browser


def build_demo():
    css = """
    .gradio-container {
        height: 100vh !important; 
    }
    """
    
    # Inject the CSS into the Blocks context
    with gr.Blocks(fill_height=True, css=css) as demo:
        kwargs = dict(
            fn=chat,
            title="Local Gemma 4 Chat",
            description="Powered entirely by Gemma 4 running on this machine.",
            fill_height=True,
        )
        try:
            gr.ChatInterface(type="messages", **kwargs)
        except TypeError:
            gr.ChatInterface(**kwargs)
            
    return demo


if __name__ == "__main__":
    demo = build_demo()

    # Default: localhost only.
    demo.launch()

    # To share on your local network (teammates on the same Wi-Fi), use:
    #   demo.launch(server_name="0.0.0.0")
    # Only do this on networks you trust.
    #
    # For a temporary public link:
    #   demo.launch(share=True)
