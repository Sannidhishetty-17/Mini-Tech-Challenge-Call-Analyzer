import streamlit as st
from analyzer import analyze_transcript_with_groq, save_to_csv

# ------------------ PAGE CONFIG ------------------ #
st.set_page_config(
    page_title="Mini Tech Challenge — Call Analyzer",
    page_icon="📞",
    layout="centered"
)

# ------------------ CUSTOM CSS ------------------ #
st.markdown("""
    <style>
        .main {
            background-color: #f9fafc;
        }
        .stTextArea textarea {
            border-radius: 12px;
            border: 1px solid #ddd;
            font-size: 14px;
        }
        .stButton button {
            background: linear-gradient(90deg, #4f46e5, #9333ea);
            color: white;
            border-radius: 10px;
            padding: 0.6em 1.4em;
            font-weight: bold;
        }
        .card {
            padding: 1.2em;
            border-radius: 12px;
            background-color: white;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            margin-bottom: 1.2em;
            color: #111827; /* ✅ Ensure dark readable text */
        }
        .card h4 {
            margin-top: 0;
            color: #1f2937;
            font-weight: 600;
        }
        .summary {
            color: #1e3a8a;
            font-size: 1.05em;
        }
        .sentiment-positive {
            color: green;
            font-weight: bold;
        }
        .sentiment-neutral {
            color: orange;
            font-weight: bold;
        }
        .sentiment-negative {
            color: red;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# ------------------ SIDEBAR ------------------ #
with st.sidebar:
    st.markdown("## ℹ️ About this App")
    st.write("""
    📞 **Call Analyzer**  
    Mini Tech Challenge project.  

    - Paste a customer call transcript.  
    - Get a **summary** in 2–3 sentences.  
    - Detect overall **sentiment** (Positive, Neutral, Negative).  
    - Save results into `call_analysis.csv`.  

    Built with **Streamlit + Groq API + Pandas**.
    """)
    st.divider()
    st.caption("👩‍💻 Developed by: *Your Name*")

# ------------------ MAIN APP ------------------ #
st.markdown("<h1 style='text-align: center;'>📞 Mini Tech Challenge — Call Analyzer</h1>", unsafe_allow_html=True)

# Sample transcript
sample = (
    "Customer: Hi, I was trying to book a slot yesterday but the payment failed and my card was charged twice.\n"
    "Agent: I'm sorry to hear that. Can you share the transaction id?\n"
    "Customer: Yes, it's TX12345. I want a refund or to rebook.\n"
)

# Input area
transcript = st.text_area(
    "Paste customer call transcript here:",
    value=sample,
    height=220,
    placeholder="Paste your call transcript here..."
)

# ------------------ ANALYZE BUTTON ------------------ #
if st.button("🔍 Analyze Call"):
    if not transcript.strip():
        st.error("⚠️ Please paste a transcript before analyzing.")
    else:
        try:
            # Call analyzer
            summary, sentiment, raw = analyze_transcript_with_groq(transcript)
            csv_path = save_to_csv(transcript, summary, sentiment)

            # Emoji badges for sentiment
            sentiment_emoji = {
                "Positive": "😊",
                "Neutral": "😐",
                "Negative": "😡"
            }.get(sentiment, "❓")

            # Success message
            st.success(f"✅ Saved analysis to {csv_path}")

            # Results in card layout
            st.markdown(f"""
                <div class="card">
                    <h4>📜 Original Transcript</h4>
                    <p>{transcript}</p>
                </div>
                <div class="card summary">
                    <h4>📝 Summary (2–3 sentences)</h4>
                    <p>{summary}</p>
                </div>
                <div class="card">
                    <h4>{sentiment_emoji} Sentiment</h4>
                    <p class="sentiment-{sentiment.lower()}">{sentiment}</p>
                </div>
            """, unsafe_allow_html=True)

            # Debug output inside expander
            with st.expander("🔎 Raw model output (debug)"):
                st.code(raw)

        except Exception as e:
            st.error(f"❌ Error while analyzing: {e}")
