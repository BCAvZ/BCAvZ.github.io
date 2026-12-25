---
title: Offline Gemma – an AI that built its own chat window
---

# Offline Gemma: an AI that built its own chat window

On Christmas Day 2026 I put an AI model on my own PC and turned off the internet. Then I asked it to build itself a better chat window. It did.

The model is Google's open **Gemma 4 E4B**, and it wrote the app. I don't know any Python. I decided what I wanted, ran each version and brought the errors back.

## From bare terminal to now

| Where I started | Now |
| --- | --- |
| ![PowerShell running ollama run gemma4:e4b, with the model answering hi](media/powershell.png) | ![Current chat window: custom colours and message bubbles](media/chat-ui.png) |
| One command in Windows PowerShell, and I was chatting with a model on my own PC. | Its own look, a model picker, a creativity slider, and it remembers the conversation. |

## How it works

- **[Ollama](https://ollama.com)** runs the model on my PC. Once the model is downloaded, chatting needs no internet and no account.
- **[Streamlit](https://streamlit.io)** turns one Python file into the chat page.
- **The hardware is modest:** a Radeon RX 5600 XT with 6 GB of memory. Gemma writes roughly 30 to 50 tokens (pieces of words) per second on it, faster than I can read.

## What I learned

**1. A model doesn't know where it is.** With my internet off, Gemma still insisted it was "an AI running on powerful servers in a data center". It repeats what it learned in training. One sentence in the app's instructions fixed that.

**2. Memory is the first wall you hit.** Answers suddenly stopped halfway. The model can only see a limited amount of text at once, and the chat had filled the standard 4,096 tokens. Raising that to 16,384 solved it.

**3. One wrong word can break everything.** Gemma's app sent the conversation to `/api/generate` when it needed `/api/chat`. The only clue was the error `'message'`. Claude found it first. Then I asked Gemma for a fix too, and it spotted the same error in its own code.

**4. Small models are useful, not all-knowing.** Gemma built a working app, but it can also be wrong with a lot of confidence. Check what matters.

## Try it

1. Install [Ollama](https://ollama.com/download) and [Python](https://www.python.org/downloads/).
2. Download [chat_ui.py](chat_ui.py) and open a terminal in the same folder.
3. Run these one at a time. The first two need internet:

```
ollama pull gemma4:e4b
python -m pip install streamlit requests
python -m streamlit run chat_ui.py
```

---

<small>Who made what: Gemma 4 E4B wrote the app, and the version on my PC, shown in the screenshots, has only Gemma's code. The chat_ui.py you can download here also has fixes and tidying by Claude, marked FIX in the code. Claude set up the model with me and helped write this page. Gemma is by Google. This project isn't affiliated with Google, Ollama or Streamlit.</small>

[More of my work: directing AI agents to ship a game](/showcase/)
