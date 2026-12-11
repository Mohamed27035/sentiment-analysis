Analyse de Sentiments

1. Présentation du projet

Ce projet consiste à développer un modèle de Machine Learning capable de classifier des phrases selon trois catégories de sentiments :

- Positif : phrase exprimant un sentiment positif.
- Négatif : phrase exprimant un sentiment négatif.
- Neutre : phrase exprimant un sentiment neutre.

2. Objectif

L'objectif est de développer un modèle de classification de textes permettant d'identifier automatiquement le sentiment exprimé dans une phrase.

3. Technologies utilisées

- Python
- Pandas
- Scikit-learn
- Gradio
- Excel (Dataset)

4. Structure du projet

sentiment-analysis/
│
├── tp1.py
├── dataset.xlsx
└── README.md

5. Dataset

Le modèle utilise un fichier Excel contenant des phrases étiquetées selon trois classes : Positif, Négatif et Neutre.

6. Installation et exécution

Installer les dépendances nécessaires :

pip install pandas scikit-learn gradio openpyxl

Lancer le programme :

python tp1.py

7. Utilisation

L'application utilise une interface Gradio permettant à l'utilisateur de saisir une phrase et d'obtenir sa classification.

8. Auteur

Projet réalisé dans le cadre d'un TP de Fremwork AI.