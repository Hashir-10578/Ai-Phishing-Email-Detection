import tkinter as tk
from tkinter import messagebox
import pickle
import re
import nltk
from nltk.corpus import stopwords
from datetime import datetime

nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return ' '.join(words)

def save_result(email, result):
    with open("predictions.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | {result} | {email.strip()}\n")

def check_email():
    email = entry.get("1.0", tk.END)
    if not email.strip():
        messagebox.showwarning("Input Error", "Please enter email text!")
        return
    cleaned = clean_text(email)
    email_vector = vectorizer.transform([cleaned])
    result = model.predict(email_vector)[0]
    output_label.config(text=f"Result: {result}", fg="white")
    
    if result == "phishing":
        output_label.config(bg="red")
    else:
        output_label.config(bg="green")

    save_result(email, result)

# ======= GUI DESIGN ========
root = tk.Tk()
root.title("Phishing Email Detector")
root.geometry("700x500")
root.configure(bg="#1e1e2f")

title_label = tk.Label(root, text="Phishing Email Detection", font=("Helvetica", 22, "bold"), fg="#00ffcc", bg="#1e1e2f")
title_label.pack(pady=20)

entry_label = tk.Label(root, text="Enter Email Text Below:", font=("Helvetica", 14), fg="#ffffff", bg="#1e1e2f")
entry_label.pack()

entry = tk.Text(root, height=12, width=80, font=("Helvetica", 12))
entry.pack(pady=10)

check_btn = tk.Button(root, text="Check Email", command=check_email, font=("Helvetica", 14, "bold"), bg="#00bfff", fg="white", activebackground="#00ffcc", width=20)
check_btn.pack(pady=10)

output_label = tk.Label(root, text="", font=("Helvetica", 18, "bold"), width=30)
output_label.pack(pady=20)

root.mainloop()