# Local AI Restaurant Review Assistant

A command-line assistant that answers questions about restaurant reviews using
LangChain, Ollama, and a local Chroma vector store.

## Requirements

- Python 3.9 or newer
- [Ollama](https://ollama.com/) installed and available on your `PATH`

## Setup

From the project directory, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

In Windows PowerShell, activate it with:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Ollama commands

Download the language and embedding models used by the app:

```bash
ollama pull llama3.2
ollama pull mxbai-embed-large
```

Make sure the Ollama service is running. It usually runs in the background
after installing and launching Ollama. If needed, start it in a separate
terminal:

```bash
ollama serve
```

Check that both models are installed:

```bash
ollama list
```

## Run

With the virtual environment activated and Ollama running:

```bash
python main.py
```

Ask questions at the prompt, or enter `q` to quit. The app reads
`realistic_restaurant_reviews.csv` and stores its local vector database in
`chroma_langchain_db/`.
