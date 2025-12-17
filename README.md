# 🚗 Ford Mustang FAQ Chatbot

An **industry-grade, NLP-powered FAQ chatbot** designed to answer user queries related specifically to the **Ford Mustang**. The system uses **Natural Language Processing (NLP)** techniques to preprocess text, compute semantic similarity between user questions and a large curated FAQ dataset, and respond with the most relevant answer through a **professional Streamlit-based chat interface**.

This project is suitable for **academic submission, portfolio showcase, and interview discussion**, following clean architecture and scalable design principles.

---

## 🎯 Project Objective

The main objective of this project is to:
- Build a **domain-specific FAQ chatbot** for Ford Mustang
- Apply **real NLP techniques** (tokenization, stopword removal, TF-IDF)
- Match user queries with the most relevant FAQ using **cosine similarity**
- Provide responses via a **modern, professional chat UI**
- Maintain a **modular, industry-acceptable project structure**

---

## 🛠️ Tech Stack

| Category | Technology |
|--------|------------|
| Language | Python 3.10+ |
| IDE | VS Code (Windows OS) |
| NLP | NLTK |
| Vectorization | TF-IDF (Scikit-learn) |
| Similarity | Cosine Similarity |
| UI | Streamlit |
| Data Handling | Pandas |
| Notebook | Jupyter (.ipynb) |

---

## 📁 Project Structure

```
Ford_Mustang_FAQ_Chatbot/
│
├── app/
│   ├── __init__.py
│   ├── chatbot.py          # Core chatbot logic
│   ├── preprocess.py       # NLP preprocessing module
│   ├── similarity.py       # Cosine similarity engine
│   └── ui.py               # Streamlit chat UI
│
├── data/
│   └── ford_mustang_faqs_large.csv
│
├── notebooks/
│   └── ford_mustang_chatbot.ipynb
│
├── app.py                  # Application entry point
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Description

- Format: **CSV**
- Columns:
  - `question`
  - `answer`
- Size: **200+ domain-specific FAQs**
- Content:
  - Engine specifications
  - Performance metrics
  - Safety features
  - Pricing and variants
  - Infotainment and technology

The dataset is intentionally **domain-restricted** to ensure accurate and reliable responses.

---

## 🧠 NLP Pipeline

1. **Text Cleaning**
   - Lowercasing
   - Punctuation removal

2. **Tokenization**
   - Word-level tokenization using NLTK

3. **Stopword Removal**
   - Removal of common English stopwords

4. **Vectorization**
   - TF-IDF vectorizer converts text into numerical vectors

5. **Similarity Matching**
   - Cosine similarity identifies the closest matching FAQ

6. **Confidence Threshold**
   - Low-confidence matches trigger a fallback response

---

## 💬 Chatbot Behavior

- Answers only **Ford Mustang–related queries**
- Handles **out-of-scope questions gracefully**
- Maintains chat history using Streamlit session state
- Designed for **accuracy over guessing**

---

## ▶️ How to Run the Project (Windows + VS Code)

### 1️⃣ Create & Activate Virtual Environment
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 2️⃣ Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit App
```powershell
streamlit run app.py
```

The application will be available at:
```
http://localhost:8501
```

---

## 📓 Jupyter Notebook

The notebook (`notebooks/ford_mustang_chatbot.ipynb`) contains:
- Data loading and exploration
- NLP preprocessing demonstration
- TF-IDF vectorization
- Cosine similarity computation
- Sample question testing
- Final conclusions

This notebook serves as **proof of implementation** and is suitable for academic evaluation.

---

## ✅ Industry-Grade Highlights

- Modular and scalable architecture
- Clean separation of concerns
- Robust NLP preprocessing
- Professional UI/UX
- Domain-specific accuracy
- Streamlit-friendly execution

---

## 🔮 Future Enhancements

- Sentence-BERT embeddings
- Intent classification
- Database or vector store integration
- Voice input support
- Cloud deployment

---

## 🧑‍💻 Author

**Allah Bukhsh**  
🔗 Portfolio: https://allahbukhsh.lovable.app/  
🔗 LinkedIn: https://www.linkedin.com/in/allah-bukhsh-baloch

---

## 📜 License

This project is created for **educational and portfolio purposes**. You are free to extend and modify it with proper attribution.

- If you find this project helpful, feel free to ⭐ star the repository and share it!
