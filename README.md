# Local Gemma Chat App

A local AI chat application built with Python, Gemma 4, Ollama, and Gradio.

This project was developed as a hands-on learning exercise while following the LinkedIn Learning course **Run AI Locally with Gemma and Ollama: Build Your First App**, taught by Laurence Moroney.

The goal was to learn how to run an AI model locally and build a simple chat application.

## Features

- Run Gemma 4 locally using Ollama.
- Communicate with the model through the Ollama OpenAI-compatible API.
- Display responses progressively using streaming.
- Support multi-turn conversations.
- Provide a browser-based chat interface with Gradio.

## Technologies

- Python
- Gemma 4
- Ollama
- OpenAI Python SDK
- Gradio

## Project Structure

| File | Description |
|---|---|
| `01_chat.py` | Basic chat application |
| `02_streaming.py` | Streaming responses |
| `03_multiturn.py` | Multi-turn conversations |
| `04_robust_chat.py` | More robust chat implementation |
| `app.py` | Browser-based chat interface |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Files excluded from Git |

## Requirements

- Python 3.14.4
- [Ollama](https://ollama.com/)
- Gemma 4 model
- Python dependencies listed in `requirements.txt`

## Getting Started

### 1. Install Ollama

Install Ollama by following the instructions at:

https://ollama.com/download

Make sure Ollama is running before continuing.

### 2. Start the Ollama service

On Linux systems using systemd:

```bash
sudo systemctl start ollama


```

Check the service:

```bash
systemctl status ollama
```

Alternatively, start the server manually in a separate terminal:

```bash
ollama serve
```

Check the Ollama API:

```bash
curl http://127.0.0.1:11434/api/version
```

### 3. Download Gemma 4

```bash
ollama pull gemma4:e2b-it-q4_K_M
```

### 4. Run Gemma 4 in the terminal

```bash
ollama run gemma4:e2b-it-q4_K_M
```

You can now chat directly with Gemma in the terminal.

To exit, type:

```text
/bye
```

This terminal interaction is useful for testing the model. The Gradio application communicates with Gemma through the Ollama API, so an interactive `ollama run` session does not need to remain open.

### 5. Clone the repository

```bash
git clone https://github.com/liborius-fontaine/local-gemma-chat-app.git
cd local-gemma-chat-app
```

Replace `YOUR-USERNAME` with your GitHub username.

### 6. Install Python and create a virtual environment

Using uv:

```bash
uv python install 3.14.4
uv venv --python 3.14.4 .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

### 7. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 8. Run the application

Make sure the Ollama service is running, then execute:

```bash
python app.py
```

Open your browser at:

http://127.0.0.1:7860

## How It Works

1. The user enters a message in the Gradio interface.
2. Python sends the conversation to the Ollama API.
3. Ollama processes the request using Gemma 4.
4. The response is streamed back to the application.
5. Gradio displays the response in the browser.

The application uses the Ollama OpenAI-compatible API endpoint:

http://localhost:11434/v1

No OpenAI API key or paid cloud inference service is required.

## Learning Project

This project represents a step in my journey of learning Python and local AI application development.

More experiments and improvements may be added as I continue learning.
