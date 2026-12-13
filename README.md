
# RAG-Based Dataset Chatbot

## 1. Project Overview
This project implements a Retrieval-Augmented Generation (RAG) chatbot that answers user questions strictly using information available in a college FAQ dataset.

If the requested information is not available, the chatbot responds:

"I could not find this information in the provided dataset."

## 2. Technologies Used
- Python
- Pandas
- Sentence Transformers
- ChromaDB
- Groq API
- Streamlit

## 3. Project Structure

RAG_Chatbot/
- data/
  - college_faq.csv
  - embeddings.npy
  - chroma_db/
- src/
  - ingest.py
  - embeddings.py
  - vector_store.py
  - retrieve.py
  - generate.py
- screenshots/
- app.py
- requirements.txt
- README.md
- .env
- .gitignore

## 4. Working Process
1. Load the college FAQ dataset using Pandas.
2. Clean the dataset by removing missing and duplicate records.
3. Convert dataset records into documents.
4. Generate embeddings using Sentence Transformers.
5. Store embeddings in ChromaDB.
6. Retrieve relevant documents for user questions.
7. Generate answers using the Groq LLM.
8. Display responses through Streamlit.

## 5. How to Run

Install dependencies:

pip install -r requirements.txt

Run the chatbot:

streamlit run app.py

## 6. Expected Output
The chatbot answers questions based on the provided dataset.

For unsupported questions, it displays the predefined fallback response.
