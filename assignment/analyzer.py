# analyzer.py
import os
import requests
import re
import json
import pandas as pd
from dotenv import load_dotenv

# ✅ Load environment variables from .env file
load_dotenv()


def call_groq_model(prompt, temperature=0.0, timeout=30):
    """
    Generic HTTP call to Groq API.
    Requires environment variables:
      GROQ_API_KEY and GROQ_API_URL
    """
    api_key = os.getenv("GROQ_API_KEY")
    api_url = os.getenv("GROQ_API_URL")

    if not api_key or not api_url:
        raise RuntimeError("Set GROQ_API_KEY and GROQ_API_URL before running!")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # ⚡ Using currently supported Groq model
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": "You are a call analysis assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": temperature
    }

    # 🔎 Debug print
    print("DEBUG URL:", api_url)
    print("DEBUG Payload:", json.dumps(payload, indent=2))

    resp = requests.post(api_url, headers=headers, json=payload, timeout=timeout)

    # If error, show full response
    if resp.status_code != 200:
        print("DEBUG Response Status:", resp.status_code)
        print("DEBUG Response Body:", resp.text)
    resp.raise_for_status()

    data = resp.json()

    # Extract text safely
    text = ""
    if "choices" in data and len(data["choices"]) > 0:
        choice = data["choices"][0]
        if "message" in choice and "content" in choice["message"]:
            text = choice["message"]["content"]
        elif "text" in choice:
            text = choice["text"]
    else:
        text = json.dumps(data)

    return text


def parse_summary_sentiment(model_text):
    """
    Extract Summary and Sentiment from model output.
    """
    summary = None
    sentiment = None

    joined = "\n".join([l.strip() for l in model_text.splitlines() if l.strip()])

    m1 = re.search(r"Summary\s*:?\s*(.+?)(?:\n[A-Z][a-z]+:|\Z)", joined, flags=re.IGNORECASE | re.DOTALL)
    m2 = re.search(r"Sentiment\s*:?\s*(.+)", joined, flags=re.IGNORECASE)

    if m1:
        summary = m1.group(1).strip()
    if m2:
        sentiment = m2.group(1).strip().splitlines()[0]

    # fallback summary
    if not summary:
        sents = re.split(r'(?<=[.!?])\s+', joined.strip())
        summary = " ".join(sents[:2]).strip()

    # fallback sentiment
    if not sentiment:
        if re.search(r"\b(frustrat|angry|upset|not happy|failed|complain|bad|problem)\b", joined, re.I):
            sentiment = "Negative"
        elif re.search(r"\b(good|great|happy|satisfied|thank)\b", joined, re.I):
            sentiment = "Positive"
        else:
            sentiment = "Neutral"

    # normalize sentiment
    sentiment = sentiment.capitalize()
    for key in ("negative", "positive", "neutral"):
        if key in sentiment.lower():
            sentiment = key.capitalize()
            break

    return summary, sentiment


def analyze_transcript_with_groq(transcript):
    """
    Build prompt and call Groq model for summary + sentiment
    """
    prompt = (
        "You are an assistant that reads a customer call transcript. "
        "Respond ONLY in this format:\n\n"
        "Summary: <two to three sentence summary>\n"
        "Sentiment: <Positive / Neutral / Negative>\n\n"
        f"Transcript:\n{transcript}"
    )

    model_text = call_groq_model(prompt)
    summary, sentiment = parse_summary_sentiment(model_text)
    return summary, sentiment, model_text


def save_to_csv(transcript, summary, sentiment, path="call_analysis.csv"):
    """
    Save results to a CSV file (append mode).
    """
    row = {"Transcript": transcript, "Summary": summary, "Sentiment": sentiment}
    header = not os.path.exists(path)
    df = pd.DataFrame([row])
    df.to_csv(path, mode="a", index=False, header=header)
    return path
