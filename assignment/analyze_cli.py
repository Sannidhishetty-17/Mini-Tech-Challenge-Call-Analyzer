# analyze_cli.py
import sys
from analyzer import analyze_transcript_with_groq, save_to_csv

if len(sys.argv) < 2:
    print("Usage: python analyze_cli.py \"<transcript text>\"")
    sys.exit(1)

transcript = sys.argv[1]
summary, sentiment, raw = analyze_transcript_with_groq(transcript)
print("Summary:", summary)
print("Sentiment:", sentiment)
save_to_csv(transcript, summary, sentiment)
print("Saved to call_analysis.csv")
