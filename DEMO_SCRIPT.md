# Demo Script — AI Text Summarizer

A step-by-step video guide to showcase the AI Text Summarizer project.

---

## Video Outline

| # | Section | Suggested Duration |
|---|---------|-------------------|
| 1 | Introduction | 30–45 sec |
| 2 | Project Structure | 1 min |
| 3 | Setup Walkthrough | 2 min |
| 4 | Live Demo | 2–3 min |
| 5 | Code Walkthrough | 2 min |
| 6 | Closing | 30 sec |

**Total: ~8–10 minutes**

---

## Section 1 — Introduction

**What to say:**
> "Hey everyone! In this video I'll walk you through a Python project I built — an AI Text Summarizer powered by Google's Gemini API.
> You paste any text into the terminal, and the app sends it to Gemini AI, which instantly returns a clean 3 to 5 sentence summary.
> I'll show you the project structure, how to set it up from scratch, and a live demo of it working."

**What to show on screen:**
- The GitHub repository page: `https://github.com/mohitmail85/ai-text-summarizer`

---

## Section 2 — Project Structure

**What to say:**
> "Let me quickly walk you through what's in this project."

**What to show on screen:**
- Open the project folder in VS Code or your file explorer
- Point out each file:

| File | What to say |
|------|-------------|
| `summarizer.py` | "This is the main app — it runs in the terminal and lets you summarize any text interactively." |
| `summarizer_basic.py` | "This is a beginner-friendly version with hardcoded text — great for understanding how the API works." |
| `requirements.txt` | "Lists the two Python libraries needed." |
| `.env.example` | "A template showing what environment variables you need — safe to share publicly." |
| `.env` | "Your actual API key goes here — never shared or committed to GitHub." |
| `README.md` | "Full setup and usage instructions." |

---

## Section 3 — Setup Walkthrough

**What to say:**
> "Let me show you how to set this up on your machine from scratch. It only takes a few minutes."

### Step 1 — Clone the repo
**Show in terminal:**
```bash
git clone https://github.com/mohitmail85/ai-text-summarizer.git
cd ai-text-summarizer
```

**Say:**
> "First, clone the repository and navigate into the folder."

---

### Step 2 — Install dependencies
**Show in terminal:**
```bash
pip install -r requirements.txt
```

**Say:**
> "Install the two required libraries — the Google Generative AI SDK and python-dotenv, which loads our API key from the .env file."

---

### Step 3 — Get a free Gemini API key
**Show in browser:**
- Go to: `https://aistudio.google.com/app/apikey`
- Click **Create API Key**
- Copy the key

**Say:**
> "You'll need a free Google Gemini API key. Head to Google AI Studio, sign in with your Google account, and click Create API Key. Copy it."

---

### Step 4 — Create the .env file
**Show in terminal:**
```bash
cp .env.example .env
```

**Then open `.env` and show:**
```
GEMINI_API_KEY=your_actual_key_here
```

**Say:**
> "Copy the example file to create your .env, then paste in your API key. This file is in .gitignore so it never gets committed to GitHub."

---

## Section 4 — Live Demo

**What to say:**
> "Now let's run the app and see it in action."

**Show in terminal:**
```bash
python summarizer.py
```

You'll see:
```
==============================
     AI Text Summarizer
   Powered by Google Gemini
==============================

Paste or type your text below (press Enter twice when done):
>
```

---

### Demo Text 1 — Technology

Paste this text when prompted:

```
Artificial intelligence is rapidly transforming the way businesses operate.
From automating repetitive tasks to analyzing massive datasets in seconds,
AI tools are helping companies make faster and smarter decisions. Industries
such as healthcare, finance, and retail are already seeing significant gains
in efficiency and cost reduction. As AI technology continues to evolve,
its impact on the global economy is expected to grow even further.
```

> Press **Enter** once to go to a new line, then press **Enter** again on the blank line to submit.

**Expected output style:**
```
Generating summary...

SUMMARY:
---------
Artificial intelligence is reshaping business operations by automating tasks
and enabling rapid data analysis. Sectors like healthcare, finance, and retail
are experiencing improved efficiency and reduced costs. As AI advances, its
broader economic impact is projected to increase significantly.
---------
```

**Say:**
> "The app sends the text to Gemini and returns a concise summary in just seconds."

---

### Demo Text 2 — Science (second summarization)

When asked `Summarize another text? (y/n)`, press **y** and paste:

```
The human brain contains approximately 86 billion neurons, each connected
to thousands of others through synapses. This complex network allows humans
to think, feel, remember, and learn. Scientists have spent decades trying to
understand how the brain processes information, and recent advances in
neuroimaging technology have provided new insights into brain activity.
Despite this progress, much of the brain's functionality remains a mystery.
```

**Say:**
> "Let's try another one — I can keep summarizing without restarting the app."

---

### End the session

When asked `Summarize another text? (y/n)`, press **n**.

```
Goodbye!
```

---

## Section 5 — Code Walkthrough

**What to say:**
> "Let me quickly walk through the key parts of the code."

Open `summarizer.py` and highlight:

**1. Loading the API key (lines 6–13)**
```python
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
```
> "We load the API key from the .env file using python-dotenv. If it's missing, the app exits with a clear error message."

**2. The summarize function (lines 33–39)**
```python
def summarize(text):
    prompt = (
        "Please summarize the following text concisely in 3-5 sentences:\n\n"
        + text
    )
    response = model.generate_content(prompt)
    return response.text.strip()
```
> "This is where we talk to Gemini. We build a prompt with clear instructions and the user's text, send it to the API, and return the response."

**3. The input loop (lines 48–73)**
> "The main loop keeps the app running so users can summarize multiple texts in one session without restarting."

---

## Section 6 — Closing

**What to say:**
> "And that's it! A fully working AI-powered text summarizer in under 80 lines of Python.
> The full source code is on GitHub — link in the description.
> If you found this helpful, like and subscribe. Thanks for watching!"

**What to show:**
- GitHub repo page one more time
- README.md with the setup instructions visible

---

## Tips for Recording

- Use a terminal with a large font size (16–18px) for readability
- Clear the terminal before starting the demo: `clear`
- Have the demo texts copied in a notepad so you can paste them quickly
- Record at 1080p for crisp text
- Do a dry run before recording to make sure the API key works

---

## Links to mention in video description

- GitHub Repo: `https://github.com/mohitmail85/ai-text-summarizer`
- Get Gemini API Key: `https://aistudio.google.com/app/apikey`
- Google AI Python SDK: `https://pypi.org/project/google-generativeai/`
