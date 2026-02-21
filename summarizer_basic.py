import google.generativeai as genai

# --- CONFIG ---
# Paste your Gemini API key directly here
API_KEY = "your_api_key_here"

# The text you want to summarize (hardcoded)
TEXT_TO_SUMMARIZE = """
The Internet of Things (IoT) refers to the network of physical devices embedded
with sensors, software, and connectivity that allows them to collect and exchange
data. From smart home appliances to industrial machines, IoT enables objects to
communicate without human intervention. This technology is transforming industries
by improving efficiency, reducing costs, and enabling real-time monitoring.
"""

# --- SETUP ---
# Connect to the Gemini API using your key
genai.configure(api_key=API_KEY)

# Choose the Gemini model to use
model = genai.GenerativeModel("gemini-3-flash-preview")

# --- PROMPT ---
# Tell Gemini what to do with the text
prompt = "Please summarize the following text concisely in 3-5 sentences:\n\n" + TEXT_TO_SUMMARIZE

# --- CALL THE API ---
# Send the prompt to Gemini and get a response
response = model.generate_content(prompt)

# --- OUTPUT ---
# Print the summary
print("SUMMARY:")
print(response.text)
