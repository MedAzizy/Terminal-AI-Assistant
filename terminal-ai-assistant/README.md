# Terminal AI Assistant

A small Python terminal chatbot that uses Google's `gemini-3.5-flash-lite` model
through Google AI Studio. It loads the API key from a local `.env` file, sends
questions with a learning-focused system prompt, and shows the answer, model,
and token usage. It remembers earlier questions and answers during the current
terminal session.

## Setup

1. Install Python 3.9 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

5. Create an API key in [Google AI Studio](https://aistudio.google.com/apikey).
   Copy `.env.example` to `.env`, then replace the placeholder with your key:

   ```dotenv
   GEMINI_API_KEY=your_real_google_ai_studio_api_key
   ```

   Never commit `.env`; it is excluded by `.gitignore`.

## Run

```powershell
py main.py
```

Type a question and press Enter. The assistant remembers your conversation
until you exit. Enter `exit` or `quit` to stop the program.

## Example interaction

```text
Terminal AI Assistant
Model: gemini-3.5-flash-lite
Type 'exit' or 'quit' to stop.

You: What is a variable?

Assistant:
A variable is a named place in a program where you can store a value...

Model: gemini-3.5-flash-lite
Token usage: 91 total (61 input, 30 output)

You: exit
Goodbye!
```
