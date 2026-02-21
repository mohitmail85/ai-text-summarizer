import os
import sys
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY or API_KEY == "your_api_key_here":
    print("Error: GEMINI_API_KEY not set in .env file.")
    print("Get your free API key at: https://aistudio.google.com/app/apikey")
    sys.exit(1)

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-3-flash-preview")


def get_multiline_input():
    """Read input until the user presses Enter twice (blank line)."""
    lines = []
    while True:
        line = input("> ")
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    # Strip the trailing blank line used as terminator
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def summarize(text):
    prompt = (
        "Please summarize the following text concisely in 3-5 sentences:\n\n"
        + text
    )
    response = model.generate_content(prompt)
    return response.text.strip()


def main():
    print("==============================")
    print("     AI Text Summarizer")
    print("   Powered by Google Gemini")
    print("==============================")

    while True:
        print("\nPaste or type your text below (press Enter twice when done):")
        text = get_multiline_input()

        if not text.strip():
            print("No text provided. Please try again.")
            continue

        print("\nGenerating summary...")

        try:
            summary = summarize(text)
        except Exception as e:
            print(f"\nError calling Gemini API: {e}")
            continue

        print("\nSUMMARY:")
        print("---------")
        print(summary)
        print("---------")

        print("\nSummarize another text? (y/n): ", end="")
        choice = input().strip().lower()
        if choice != "y":
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
