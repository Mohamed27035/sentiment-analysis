import pandas as pd
import gradio as gr

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# 1. Charger les données Excel
data = pd.read_excel("C:/Users/Dell/Desktop/Master1_AI_NLPCV/S1/Frameworks d'implémentation de projets IA/sentiments.xlsx")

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
    prediction = model.predict([texte])
    return prediction[0]

# 7. Interface Gradio
interface = gr.Interface(
    fn=classifier_sentiment,
    inputs=gr.Textbox(label="Entrez votre phrase"),
    outputs=gr.Textbox(label="Sentiment prédit"),
    title="Classification des sentiments"
)

interface.launch()