📞 Mini Tech Challenge — Call Analyzer  

This project is a customer call transcript analyzer** built with Streamlit and the Groq API.  
It automatically generates a summary of customer calls, detects overall sentiment (Positive / Neutral / Negative), and saves the results into a CSV file for future reference.  

---

🚀 Features
- Paste any customer call transcript into the app.  
- Get a 2–3 sentence summary of the conversation.  
- Detect whether the customer’s overall sentiment was *Positive, Neutral, or Negative.  
- Store results automatically into `call_analysis.csv`.  
- Interactive and modern Streamlit UI with sentiment emoji badges.  

---

 🛠️ Tech Stack
- Python 3.10+
- Streamlit (Frontend UI)
- Groq API (LLM model for analysis)
- Pandas (CSV storage)
- Dotenv (Environment variables)

---

📂 Project Structure
📂 assignment/
├── analyzer.py # Handles Groq API calls + parsing
├── app_streamlit.py # Streamlit UI
├── test_groq.py # Debug/test script for Groq API
├── requirements.txt # Python dependencies
├── .env # API keys and configs
└── call_analysis.csv # Saved results (generated after running)

⚙️ Setup Instructions
 Clone the repository
`bash
git clone https://github.com/your-username/call-analyzer.git
cd call-analyzer

1.Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows
2.Install dependencies
pip install -r requirements.txt
3.Set up .env file
Create a .env file in the project root and add:
GROQ_API_KEY=your_api_key_here
GROQ_API_URL=https://api.groq.com/openai/v1/chat/completions
4.Test Groq API connection
python test_groq.py
5.Run the Streamlit app
streamlit run app_streamlit.py
Then open in your browser: http://localhost:8501

and Here we go
