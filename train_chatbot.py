import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

# Load data
df = pd.read_csv("data/faq.csv")

X_texts, y_labels = [], []
for _, row in df.iterrows():
    for pattern in row["patterns"].split("|"):
        X_texts.append(pattern.strip().lower())
        y_labels.append(row["intent"])

# Vectorizer + Model
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X = vectorizer.fit_transform(X_texts)

clf = LogisticRegression(max_iter=1000)
clf.fit(X, y_labels)

# Save model + vectorizer
pickle.dump(clf, open("chat_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("✅ Model trained and saved successfully!")
