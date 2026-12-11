import pandas as pd
import gradio as gr
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# 1. Charger le fichier Excel
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "sentiments.xlsx"

data = pd.read_excel(DATA_PATH)

X = data["Texte"]
y = data["Sentiment"]

# 2. Diviser les données
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Créer le pipeline TF-IDF + KNN
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("knn", KNeighborsClassifier(
        n_neighbors=3,
        metric="cosine",
        algorithm="brute"
    ))
])

# 4. Entraîner le modèle
model.fit(X_train, y_train)

# 5. Évaluer le modèle
predictions = model.predict(X_test)
print("Accuracy :", accuracy_score(y_test, predictions))

# 6. Fonction de prédiction
def classifier_sentiment(texte):
    if not texte or not texte.strip():
        return "Veuillez entrer une phrase."

    prediction = model.predict([texte])
    return str(prediction[0])

# 7. Interface Gradio
interface = gr.Interface(
    fn=classifier_sentiment,
    inputs=gr.Textbox(label="Entrez votre phrase"),
    outputs=gr.Textbox(label="Sentiment prédit"),
    title="Classification des sentiments",
    description="Modèle de classification : Positif, Négatif ou Neutre."
)

# 8. Lancer l'application
interface.launch(server_name="0.0.0.0")