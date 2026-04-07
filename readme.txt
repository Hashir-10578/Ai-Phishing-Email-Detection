# Phishing Email Detection System

A Python-based phishing email detection system that classifies emails as **Phishing** or **Legitimate** using **TF-IDF** and **Naive Bayes**, trained on multiple datasets. This project includes a **modern GUI** for real-time email testing and automatically logs predictions.

---

## 🔹 Features

- Trains on **multiple datasets** (CSV or Parquet) for robust detection
- **Preprocessing:** Text cleaning, stopword removal, URL removal
- **Persistent model** saved as `model.pkl` and `vectorizer.pkl`  
- **Attractive GUI** for single email testing
- **Prediction logs** saved automatically in `predictions.txt`
- Supports **training on large datasets** with chunking for memory efficiency
- Displays **phishing/legitimate** result instantly in GUI

---

## 📂 Project Structure
