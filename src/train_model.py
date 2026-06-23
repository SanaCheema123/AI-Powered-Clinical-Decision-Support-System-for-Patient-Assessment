
from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
from preprocess import preprocess

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"

def train():
    df = preprocess()
    vectorizer = TfidfVectorizer(stop_words="english", max_features=5000, ngram_range=(1, 2))
    X = vectorizer.fit_transform(df["combined_text"])
    nn = NearestNeighbors(n_neighbors=5, metric="cosine")
    nn.fit(X)
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(vectorizer, MODEL_DIR / "clinical_tfidf_vectorizer.pkl")
    joblib.dump(nn, MODEL_DIR / "patient_similarity_model.pkl")
    print("Models saved successfully.")
    print(f"Vectorizer: {MODEL_DIR / 'clinical_tfidf_vectorizer.pkl'}")
    print(f"Similarity model: {MODEL_DIR / 'patient_similarity_model.pkl'}")

if __name__ == "__main__":
    train()
