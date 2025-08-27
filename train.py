# import os
# import joblib
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.linear_model import LogisticRegression

# # === Exemple simple de données d'entraînement ===
# documents = [
#     # Pertinent
#     "Développeur Python avec expérience en machine learning et traitement du langage naturel.",
#     # Non pertinent
#     "Assistant administratif avec expérience en gestion de documents et accueil téléphonique."
# ]

# labels = [1, 0]  # 1 = pertinent, 0 = non pertinent

# # === Vectorisation du texte ===
# vectorizer = TfidfVectorizer()
# X = vectorizer.fit_transform(documents)

# # === Entraînement du modèle ===
# model = LogisticRegression()
# model.fit(X, labels)

# # === Création du dossier model/ si non existant ===
# os.makedirs("model", exist_ok=True)

# # === Sauvegarde du modèle et du vectorizer ===
# joblib.dump(model, "model/model.pkl")
# joblib.dump(vectorizer, "model/vectorizer.pkl")

# print("✅ Modèle et vectorizer entraînés et enregistrés avec succès.")









# train.py

# import os
# import joblib
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# # Exemple de données d'entraînement (à remplacer par de vraies données si tu veux)
# job_descriptions = [
#     "Développeur Python avec expérience en Django et API REST",
#     "Ingénieur Data spécialisé en machine learning et traitement de texte",
#     "Développeur Frontend avec React et design responsive"
# ]

# cv_texts = [
#     "Expérience en Django, Flask, API REST et développement backend",
#     "Analyse de données, NLP avec Scikit-learn, Python, Pandas",
#     "Création d'interfaces web avec React, HTML, CSS, responsive design"
# ]

# # Vectorisation
# vectorizer = TfidfVectorizer()
# X = vectorizer.fit_transform(job_descriptions + cv_texts)

# # On n'entraîne pas de modèle de classification ici, on utilisera la similarité directement
# # Mais on sauvegarde le vectorizer
# joblib.dump(vectorizer, "vectorizer.pkl")

# print("✅ vectorizer.pkl enregistré.")




# import pandas as pd
# import joblib
# from sklearn.metrics.pairwise import cosine_similarity

# # Charger le vectorizer
# vectorizer = joblib.load("vectorizer.pkl")

# # Charger le dataset
# df = pd.read_csv("AI Generated Essays Dataset.csv")

# # Exemple : on prend une phrase comme description de poste
# job_description = "Machine learning engineer with NLP skills"

# # On suppose que 'text' contient les CV
# cv_texts = df['text']

# # Transformer les textes
# job_vec = vectorizer.transform([job_description])
# cv_vecs = vectorizer.transform(cv_texts)

# # Calculer similarité
# similarities = cosine_similarity(job_vec, cv_vecs).flatten()

# # Ajouter au dataframe
# df['similarity'] = similarities

# # Trier
# df_sorted = df.sort_values(by="similarity", ascending=False)

# # Sauvegarder
# df_sorted.to_csv("resultats_trie.csv", index=False)

# print(df_sorted.head())






# import pandas as pd
# import joblib
# from sklearn.metrics.pairwise import cosine_similarity
# import os

# # Chemins relatifs (à adapter si besoin)
# DATASET_PATH = "AI Generated Essays Dataset.csv"
# VECTORIZER_PATH = "vectorizer.pkl"
# RESULT_PATH = "resultats_trie.csv"

# def main():
#     # Charger le vectorizer
#     print("Chargement du vectorizer...")
#     vectorizer = joblib.load(VECTORIZER_PATH)

#     # Charger le dataset CSV
#     print(f"Chargement du dataset depuis {DATASET_PATH} ...")
#     df = pd.read_csv(DATASET_PATH)

#     # Exemple : description de poste à modifier selon besoin
#     job_description = "Nous recherchons un développeur Python ayant une bonne maîtrise du machine learning, de l’analyse de données et du traitement du langage naturel (NLP). Une expérience avec les bibliothèques telles que Scikit-learn, Pandas et NLTK est souhaitée. Le candidat devra aussi être capable de manipuler des fichiers JSON, XML et PDF, et travailler en équipe dans un environnement Agile."

#     # Supposons que la colonne contenant les textes CV s'appelle 'text'
#     if 'text' not in df.columns:
#         raise ValueError("La colonne 'text' est manquante dans le dataset.")

#     cv_texts = df['text']

#     # Transformer la description de poste et les CVs en vecteurs
#     print("Vectorisation des textes...")
#     job_vec = vectorizer.transform([job_description])
#     cv_vecs = vectorizer.transform(cv_texts)

#     # Calculer la similarité cosine entre la description et chaque CV
#     print("Calcul de la similarité cosine...")
#     similarities = cosine_similarity(job_vec, cv_vecs).flatten()

#     # Ajouter la similarité au dataframe
#     df['similarity'] = similarities

#     # Trier les CVs par similarité décroissante
#     df_sorted = df.sort_values(by='similarity', ascending=False)

#     # Sauvegarder les résultats dans un nouveau fichier CSV
#     print(f"Sauvegarde des résultats dans {RESULT_PATH} ...")
#     df_sorted.to_csv(RESULT_PATH, index=False)

#     print("Résultats : CVs les plus pertinents :")
#     print(df_sorted.head(5))

# if __name__ == "__main__":
#     main()


import os
import fitz  
import joblib
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


JOB_DESC_PATH = "job_description.txt"
CV_PDF_DIR = "cv"
VECTORIZER_PATH = "vectorizer.pkl"
RESULT_PATH = "resultats_trie.csv"

def extract_text_from_pdf(path):
    text = ""
    with fitz.open(path) as pdf:
        for page in pdf:
            text += page.get_text()
    return text

def main():
   
    print("Chargement du vectorizer...")
    vectorizer = joblib.load(VECTORIZER_PATH)

    
    print(f"Lecture de la description de poste depuis {JOB_DESC_PATH} ...")
    with open(JOB_DESC_PATH, "r", encoding="utf-8") as f:
        job_description = f.read()

    
    print(f"Extraction des textes des CVs dans {CV_PDF_DIR} ...")
    cv_files = [f for f in os.listdir(CV_PDF_DIR) if f.lower().endswith(".pdf")]

    if not cv_files:
        print("Aucun fichier PDF trouvé dans le dossier cv_pdfs.")
        return

    cv_texts = []
    cv_names = []

    for filename in cv_files:
        path = os.path.join(CV_PDF_DIR, filename)
        text = extract_text_from_pdf(path)
        cv_texts.append(text)
        cv_names.append(filename)

    print("Vectorisation de la description et des CVs...")
    job_vec = vectorizer.transform([job_description])
    cv_vecs = vectorizer.transform(cv_texts) 

   
    print("Calcul de la similarité...")
    similarities = cosine_similarity(job_vec, cv_vecs).flatten()

 
    df = pd.DataFrame({
        "filename": cv_names,
        "similarity": similarities
    })

    df_sorted = df.sort_values(by="similarity", ascending=False)

    
    print(f"Sauvegarde des résultats dans {RESULT_PATH} ...")
    df_sorted.to_csv(RESULT_PATH, index=False, sep="|")

    print("Résultats: CVs les plus pertinents :")
    print(df_sorted.head(5))

if __name__ == "__main__":
    main()
   
