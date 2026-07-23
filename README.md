# 🤖 RAG Academic AI Assistant

A modern **Retrieval-Augmented Generation (RAG)** chatbot that provides accurate, context-aware answers by combining **semantic search** with **Large Language Models (LLMs)**. Instead of relying solely on the LLM's pre-trained knowledge, the system retrieves relevant information from a custom knowledge base before generating responses.

This project demonstrates how to build an intelligent AI assistant using **Python**, **Streamlit**, **FAISS**, **LangChain**, and **Sentence Transformers**.

---

## 📸 Preview

> Add screenshots of your application here.

---

## ✨ Features

- 🤖 AI-powered Academic Assistant
- 📚 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic Search
- 🧠 Vector Embeddings
- ⚡ Fast FAISS Vector Database
- 💬 Interactive Chat Interface
- 📄 Custom Knowledge Base Support
- 📜 Conversation History
- 🎨 Modern Streamlit UI
- 🔧 Modular Project Structure
- 🚀 Easy Deployment

---

## 🏗️ Architecture

```text
                User Question
                      │
                      ▼
             Query Embedding
                      │
                      ▼
          FAISS Vector Database
                      │
                      ▼
         Retrieve Relevant Chunks
                      │
                      ▼
        Large Language Model (LLM)
                      │
                      ▼
             AI Generated Response
```

---

## 🛠️ Tech Stack

| Technology | Description |
|------------|-------------|
| Python | Programming Language |
| Streamlit | Frontend UI |
| LangChain | RAG Pipeline |
| FAISS | Vector Database |
| Sentence Transformers | Text Embeddings |
| OpenAI / Groq / OpenRouter | Language Model |
| BeautifulSoup | Web Scraping |
| Requests | HTTP Requests |

---

## 📂 Project Structure

```text
RAG-Academic-AI-Assistant/
│
├── app.py
├── rag.py
├── llm.py
├── data_store.py
├── scraper.py
├── requirements.txt
├── .env
│
├── assets/
│   ├── logo.png
│   └── styles.css
│
├── data/
│   └── knowledge_base.txt
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/RAG-Academic-AI-Assistant.git
```

### 2. Navigate to the Project

```bash
cd RAG-Academic-AI-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### macOS / Linux

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=your_api_key
```

or

```env
GROQ_API_KEY=your_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will start locally at:

```
http://localhost:8501
```

---

## 🔍 How It Works

1. Load data from the knowledge base.
2. Split documents into smaller chunks.
3. Generate embeddings using Sentence Transformers.
4. Store embeddings inside FAISS.
5. Convert the user query into an embedding.
6. Retrieve the most relevant chunks.
7. Send the retrieved context to the LLM.
8. Generate an accurate response.

---

## 🚀 Future Improvements

- 📄 PDF Support
- 🌐 Website Crawling
- 🎤 Voice Assistant
- 🌙 Dark Mode
- 📚 Source Citations
- 💾 Persistent Chat History
- ☁️ Cloud Deployment
- 🐳 Docker Support
- 🔐 User Authentication
- 📊 Admin Dashboard
- 📈 Analytics
- Multi-language Support

---

## 📌 Requirements

- Python 3.10+
- Streamlit
- LangChain
- FAISS
- Sentence Transformers
- OpenAI / Groq API Key

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Added new feature"
```

4. Push the branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## ⭐ If you like this project

Give this repository a ⭐ to support the project and future improvements.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

Your support helps improve the project and motivates future development.

---

## 👨‍💻 Author

**Vishnu R**

- GitHub: https://github.com/viishnuR

---

### Built with ❤️ using Python, Streamlit, LangChain, FAISS, and Large Language Models.
---## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

Thank you for visiting the repository!
