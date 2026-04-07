import pandas as pd
import re
import nltk
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

nltk.download('stopwords')
from nltk.corpus import stopwords

stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return ' '.join(words)

# ======= LOAD ALL DATASETS ========
datasets_folder = "datasets/"
all_files = ["CEAS_08.csv", "0000.parquet"]  # Add your dataset files here
texts = []
labels = []

for file in all_files:
    path = os.path.join(datasets_folder, file)
    if file.endswith(".csv"):
        df = pd.read_csv(path)
    elif file.endswith(".parquet"):
        df = pd.read_parquet(path)
    else:
        continue

    # Ensure column names
    if 'body' in df.columns:
        df = df[['body', 'label']]
        df.columns = ['text', 'label']
    else:
        df = df[['text', 'label']]  # if already correct

    df = df.dropna()
    df['label'] = df['label'].map({0: 'legitimate', 1: 'phishing'})  # map labels

    # Clean emails
    df['clean_text'] = df['text'].apply(clean_text)
    texts.extend(df['clean_text'].tolist())
    labels.extend(df['label'].tolist())

    print(f"Processed {len(texts)} emails so far from {file}")

print(f"Total emails to process: {len(texts)}")

# ======== TRAIN MODEL ========
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(texts)
y = labels

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = MultinomialNB()
model.fit(X_train, y_train)

# Save model and vectorizer
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Training complete! Model and vectorizer saved.")