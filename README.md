🎬 Movie Recommendation System (FastAPI + Streamlit)
📌 Overview

This project is an end-to-end Movie Recommendation System that suggests movies based on user-input genres using content-based filtering. It demonstrates how machine learning can be deployed using a full-stack architecture with an API and interactive UI.

The system processes genre inputs, performs similarity matching on movie metadata, and returns relevant movie recommendations in real time.

🚀 Features

🎯 Genre-based movie recommendations
🧠 Content-based filtering using TF-IDF & similarity matching
⚡ FastAPI backend for real-time inference
🎨 Streamlit frontend for interactive UI
🔄 Normalized input handling (e.g., scifi → sci-fi)
🧩 Modular architecture (ML + API + UI separation)

🛠 Tech Stack
Python
Pandas
Scikit-learn
TF-IDF Vectorization
Cosine Similarity
FastAPI
Streamlit

📁 Project Structure
movierecommendation/
│
├── mrlevel5/
│   ├── backend/
│   │   └── api.py
│   ├── frontend/
│   │   └── app.py
│   ├── recommender.py
│
└── README.md

⚙️ How to Run the Project
1️⃣ Install dependencies
pip install fastapi uvicorn streamlit scikit-learn pandas
2️⃣ Run Backend (FastAPI)
uvicorn backend.api:app --reload

Backend runs at:

http://127.0.0.1:8000
3️⃣ Run Frontend (Streamlit)
streamlit run frontend/app.py

Frontend runs at:

http://localhost:8501
📊 Example Usage
Input:
Genre: sci-fi
Output:
- Iron Man  
- Avengers  
- Doctor Strange  
- Superman
- 
🧠 How It Works
Movie genres are converted into numerical vectors using TF-IDF
Cosine similarity is computed between movies
User input genre is matched against dataset
Top similar movies are returned as recommendations

📌 Key Learnings
Building recommendation systems using NLP techniques
Deploying ML models using FastAPI
Creating interactive dashboards with Streamlit
Designing modular ML system architecture
Handling real-world input normalization issues

🚀 Future Improvements
Add collaborative filtering (user-based recommendations)
Use real MovieLens dataset
Add login system and user profiles
Deploy on cloud (AWS / Render / HuggingFace)
Improve ranking with hybrid recommendation system
🔥 Project Type

End-to-End Machine Learning + Full Stack Deployment Project
