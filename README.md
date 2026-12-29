# AI Practical Portfolio: Assignment 02 (CS32082 Natural Language Processing)

This repository contains the notebooks, application code and original execution
screenshots that support my AI Practical Portfolio report (submitted as a single PDF).
All outputs in the report were produced by running these files on my own computer
(Windows, Python 3.11, 16 GB RAM) or in Google Colab.

## Contents

| # | Practical | Folder | Environment |
|---|-----------|--------|-------------|
| 1 | Multilingual offline chatbot (Sinhala/Tamil/English) | practical1_chatbot | Local: Streamlit + Ollama |
| 2 | Hospital multilingual RAG (SQLite + FAISS) | practical2_hospital_rag | Local |
| 3 | Trilingual RAG bot, English-centric knowledge base | practical3_trilingual_rag | Local |
| 4 | Vision-to-language pneumonia screening | practical4_pneumonia | Google Colab (T4 GPU) |
| 5 | AI customer-support email assistant | practical5_email_assistant | Local (phi3:mini) |
| 6 | Prompt optimisation with PSO | practical6_pso | Local (phi3:mini) |
| 7 | Text preprocessing | practical7_preprocessing | Local |
| 8 | Ontology-driven heart health assistant | practical8_ontology | Local (qwen:1.8b) |
| 9 | Text representation (BoW, TF-IDF, embeddings) | practical9_text_representation | Local |
| 10 | IMDB sentiment classifier with TensorFlow Hub | practical10_imdb_tfhub | Google Colab |

Original screenshots are in `screenshots/`.

## Tools used
Python 3.11, Jupyter, Streamlit, Ollama (gemma3:12b, llama3.2, phi3:mini, qwen:1.8b),
SQLite, FAISS, sentence-transformers, Owlready2, scikit-learn, gensim, NLTK,
TensorFlow / Keras, TensorFlow Hub.

## How to run (summary)
1. Install Python 3.11 and Ollama, then pull the models: `ollama pull gemma3:12b`,
   `ollama pull llama3.2`, `ollama pull phi3:mini`, `ollama pull qwen:1.8b`.
2. Create a virtual environment and install the libraries listed in each notebook.
3. Open the notebook and run the cells from top to bottom. Streamlit apps run with
   `streamlit run <file>.py`.

## Not included
Model weights and the Kaggle chest X-ray dataset are not included because of their size.
Notebooks explain how to download them.

## Notes
This work is for educational purposes only. The pneumonia and heart-health examples are
not medical advice. Lecture notebooks were used as the starting material, and my own
runs, observations and modifications are described in the report.
