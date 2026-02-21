# AI Text Summarizer

A simple console application that summarizes text using Google's Gemini AI. Built for learning how to integrate an AI API into a Python program.

---

## What It Does

You paste or type any text into the terminal, and the app sends it to Google's Gemini AI model, which returns a concise 3–5 sentence summary.

---

## Prerequisites

### 1. Python

- Download and install Python **3.8 or higher** from: https://www.python.org/downloads/
- During installation on Windows, check the box **"Add Python to PATH"**
- Verify installation by opening a terminal and running:
  ```bash
  python --version
  ```
  You should see something like `Python 3.11.x`.

### 2. pip (Python package manager)

pip comes bundled with Python. Verify it works:
```bash
pip --version
```

### 3. A Google Gemini API Key (free)

- Go to: https://aistudio.google.com/app/apikey
- Sign in with your Google account
- Click **"Create API Key"**
- Copy the key — you will need it in the setup step below

---

## Project Structure

```
TextSummarizer/
├── summarizer.py       # Main application
├── requirements.txt    # Python dependencies
├── .env.example        # Template for environment variables (safe to share)
├── .env                # Your API key (you create this — never share it)
└── README.md           # This file
```

---

## Setup

### Step 1: Download or clone the project

Place all files in a folder, e.g. `D:\learnings\AI\TextSummarizer\`.

### Step 2: Open a terminal in that folder

On Windows, you can:
- Open Command Prompt or PowerShell
- Navigate to the folder:
  ```bash
  cd D:\learnings\AI\TextSummarizer
  ```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `google-generativeai` — Google's official Python SDK for Gemini
- `python-dotenv` — reads your API key from the `.env` file

### Step 4: Set up your `.env` file

Copy the example file to create your own `.env`:

```bash
cp .env.example .env
```

Then open the `.env` file in any text editor (Notepad, VS Code, etc.) and replace the placeholder with your real API key:

```
GEMINI_API_KEY=your_actual_key_here
```

**Example:**
```
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXX
```

> **Important:** Never share your `.env` file or commit it to GitHub. Your API key is private and tied to your Google account.

---

## How to Run

```bash
python summarizer.py
```

You will see:

```
==============================
     AI Text Summarizer
   Powered by Google Gemini
==============================

Paste or type your text below (press Enter twice when done):
>
```

- Paste or type your text
- Press **Enter twice** (one blank line) to submit
- The summary will be printed
- You can choose to summarize another text or quit

---

## Example

**Input:**
```
The Internet of Things (IoT) refers to the network of physical devices embedded
with sensors, software, and connectivity that allows them to collect and exchange
data. From smart home appliances to industrial machines, IoT enables objects to
communicate without human intervention. This technology is transforming industries
by improving efficiency, reducing costs, and enabling real-time monitoring.
```

**Output:**
```
SUMMARY:
---------
The Internet of Things (IoT) connects physical devices via sensors and software,
enabling them to share data automatically. It spans consumer products like smart
home devices as well as industrial equipment. IoT is reshaping industries by
boosting efficiency, cutting costs, and supporting real-time monitoring.
---------
```

---

## Troubleshooting

| Problem | Solution |
|--------|----------|
| `python` not found | Make sure Python is installed and added to PATH |
| `pip` not found | Try `python -m pip install -r requirements.txt` |
| `Error: GEMINI_API_KEY not set` | Open `.env` and replace the placeholder with your real key |
| `API error / quota exceeded` | Check your key at https://aistudio.google.com/app/apikey |
| Nothing happens after pasting text | Press Enter once to go to a new line, then press Enter again on the blank line |

---

## Key Concepts You Learn from This Project

- **API integration** — calling a real AI service (Gemini) from Python
- **Prompt engineering** — giving the model clear instructions to get useful output
- **Environment variables** — storing secrets like API keys safely using `.env`
- **Interactive console apps** — building a simple input/output loop in Python
