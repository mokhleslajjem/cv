

















# import streamlit as st
# import fitz  
# import joblib 
# import re
# import pandas as pd
# import plotly.express as px
# from sklearn.metrics.pairwise import cosine_similarity

# import datetime


# vectorizer = joblib.load("vectorizer.pkl")


# def extract_text_from_pdf(file):
#     text = ""
#     pdf = fitz.open(stream=file.read(), filetype="pdf")
#     for page in pdf:
#         text += page.get_text()
#     return text


# def extract_contact_info(text):
#     # Email
#     email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}', text)
#     email = email_match.group(0) if email_match else ""

#     # Téléphone
#     phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?(\(?\d{2,4}\)?[-.\s]?){2,4}\d{2,4}', text)
#     phone = phone_match.group(0) if phone_match else ""

#     return email, phone

# # ----------------- Extraction Compétences -----------------
# # def extract_skills(text):
# #     skills_keywords = [
# #         'Python','Java','C','C++','Django','Flask','React','Angular','Vue.js','Node.js','Express', 
# #         'SQL','MySQL','PostgreSQL','MongoDB','NoSQL','HTML','CSS','JavaScript','TypeScript',
# #         'Machine Learning','Deep Learning','NLP','Computer Vision','Data Science','Pandas','NumPy',
# #         'Scikit-learn','TensorFlow','PyTorch','Keras','Git','GitHub','Docker','Kubernetes','AWS',
# #         'Azure','GCP','Agile','Scrum','DevOps','CI/CD','Linux','Unix','Bash','Shell Scripting',
# #         'Cybersecurity','Network Security','Penetration Testing','Big Data','Hadoop','Spark','Kafka',
# #         'REST API','GraphQL','Microservices','Web Development','Mobile Development','UI/UX Design',
# #         'Figma','Adobe XD'
# #     ]
# #     skills_found = [skill for skill in skills_keywords if re.search(r'\b'+re.escape(skill)+r'\b', text, re.I)]
# #     return set(skills_found)





# def extract_skills_dynamic(text):
#     # Cherche des sections qui commencent par "compétences", "skills", "technologies"
#     pattern = r"(compétences|skills|technologies|technical skills)[:\-]?\s*(.+)"
#     matches = re.findall(pattern, text, re.IGNORECASE)

#     skills_found = []

#     for _, skills_text in matches:
#         # On coupe par virgule, point-virgule ou saut de ligne
#         parts = re.split(r"[,\n;]", skills_text)
#         for part in parts:
#             skill = part.strip()
#             # On garde seulement les mots plausibles (exclure mots trop courts)
#             if len(skill) > 1:
#                 skills_found.append(skill)

#     return set(skills_found)


# def get_score_color(score):
#     if score >= 0.75:
#         return "#4caf50"  
#     elif score >= 0.5:
#         return "#ff9800"  
#     else:
#         return "#f44336"  



# today_str = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

# def get_comment(score):
#     if score >= 0.75:
#         return "✅ Excellente correspondance avec l’offre."
#     elif score >= 0.5:
#         return "⚠️ Compétences intéressantes, mais partielle."
#     else:
#         return "❌ Faible correspondance avec le poste."



# st.markdown("""
# <style>
# /* Fond dégradé global */
# .stApp {
#     background: linear-gradient(rgba(30,60,114,0.8), rgba(42,82,152,0.8)),
#                 url("https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=1920&q=80");
#     background-size: cover;
#     background-position: center;
#     color: white;
#     font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
#     padding: 50px 0;
# }

# /* Container principal */
# .main-container {
#     background-color: rgba(255, 255, 255, 0.08);
#     border-radius: 25px;
#     padding: 40px;
#     margin: auto;
#     max-width: 1000px;
#     box-shadow: 0 8px 30px rgba(0,0,0,0.4);
# }

# /* Scrollable container pour résultats */
# .scrollable-results {
#     max-height: 500px;
#     overflow-y: auto;
#     padding-right: 10px;
# }

# /* Titre principal */
# h1 {
#     color: #FFD700;
#     text-align: center;
#     font-family: 'Arial Black', sans-serif;
#     margin-bottom: 5px;
# }

# /* Sous-titre */
# h4 {
#     color: #FFDD00;
#     text-align: center;
#     margin-bottom: 30px;
# }

# /* Boutons modernes */
# button, .stButton>button {
#     background-color: #87ceeb !important;
#     color: #000 !important;
#     font-weight: bold;
#     border-radius: 10px;
#     padding: 8px 20px;
#     transition: 0.3s;
# }
# button:hover, .stButton>button:hover {
#     background-color: #00bfff !important;
# }

# /* Zones de texte */
# textarea {
#     background-color: rgba(255, 255, 255, 0.95) !important;
#     color: black !important;
#     border-radius: 12px;
#     padding: 15px;
#     font-size: 16px;
# }

# /* Upload box */
# .stFileUploader>div {
#     background-color: rgba(255, 255, 255, 0.95);
#     border-radius: 12px !important;
#     padding: 15px !important;
#     color: black !important;
# }

# /* Résultats stylisés (cards) */
# .result-card {
#     background-color: rgba(255,255,255,0.1);
#     border-radius: 20px;
#     padding: 20px;
#     margin-bottom: 15px;
#     box-shadow: 0 6px 20px rgba(0,0,0,0.4);
#     color: white;
#     transition: transform 0.2s, box-shadow 0.2s;
# }
# .result-card:hover {
#     transform: translateY(-5px);
#     box-shadow: 0 10px 30px rgba(0,0,0,0.6);
# }

# /* Barre de score */
# .progress-bar {
#     background-color: rgba(255,255,255,0.3);
#     border-radius: 10px;
#     height: 15px;
#     width: 100%;
#     margin-top: 10px;
# }
# .progress-fill {
#     background-color: #FFD700;
#     height: 100%;
#     border-radius: 10px;
# }

# /* Labels */
# label, .stTextArea label, .stFileUploader label {
#     color: #FFD700 !important;
#     font-weight: bold;
#     font-size: 18px;
# }

# /* Messages d'info */
# .stAlert {
#     background-color: rgba(255, 255, 255, 0.1) !important;
#     color: #FFD700 !important;
#     border: 2px solid #FFD700 !important;
#     border-radius: 50px;
#     font-weight: bold;
#     text-align: center;
# }

# /* Paragraphes */
# p {
#     color: white;
# }
# </style>
# """, unsafe_allow_html=True)


# st.markdown('<div id="main-container">', unsafe_allow_html=True)


# st.image("logo1.png", width=120)
# st.title("🤖 Plateforme d’évaluation de CV intelligente")
# st.markdown("<h4>Optimisez votre recrutement avec l'IA</h4>", unsafe_allow_html=True)


# job_desc = st.text_area("✍️ Description du poste", height=200)
# uploaded_files = st.file_uploader("📂 Téléverser les CVs (PDF uniquement)", type=["pdf"], accept_multiple_files=True)


# if st.button("🚀 Analyser les CVs") and job_desc and uploaded_files:
#     with st.spinner("🔎 Analyse en cours..."):
#         job_vector = vectorizer.transform([job_desc])

#         # Extraire compétences de la description de poste
#         job_skills_set = extract_skills_dynamic(job_desc)

#         results = []
#         for file in uploaded_files:
#             text = extract_text_from_pdf(file)
#             cv_vector = vectorizer.transform([text])
#             score = cosine_similarity(job_vector, cv_vector)[0][0]
#             email, phone = extract_contact_info(text)
          
#             cv_skills_set = extract_skills_dynamic(text)
#             # Compétences communes
#             common_skills = cv_skills_set.intersection(job_skills_set)
       
#             results.append({
#                 "Nom CV": file.name,
#                 "Email": email,
#                 "Téléphone": phone,
#                 "Compétences": ", ".join(sorted(common_skills)) if common_skills else "Aucune compétence en commun",
#                 "Score": round(score, 3),
#                 "Texte complet": text
#             })

        
#         results = sorted(results, key=lambda x: x["Score"], reverse=True)

#         st.success("✅ Analyse terminée.")
#         st.subheader("📊 Résultats détaillés :")

        
#         st.markdown('<div class="scrollable-results">', unsafe_allow_html=True)

#         for i in range(0, len(results), 2):  
#             cols = st.columns(2)
#             for j in range(2):
#                 if i + j < len(results):
#                     cv = results[i + j]
#                     with cols[j]:
#                         color = get_score_color(cv['Score'])
#                         st.markdown(f"""
#                             <div class="result-card">
#                                 <h3>📄 {i+j+1}. {cv['Nom CV']}</h3>
#                                 <p><b>Email :</b> {cv['Email']}</p>
#                                 <p><b>Téléphone :</b> {cv['Téléphone']}</p>
#                                 <p><b>Compétences :</b> {cv['Compétences']}</p>
#                                 <p><b>Score :</b> {cv['Score']}</p>
#                                 <div class="progress-bar">
#                                     <div class="progress-fill" style="width: {cv['Score']*100:.1f}%; background-color:{color};"></div>
#                                 </div>
#                                 <p><b>Date analyse :</b> {today_str}</p>
#                                 <p><b>Commentaire :</b> {get_comment(cv['Score'])}</p>
#                             </div>
#                         """, unsafe_allow_html=True)



#         st.markdown('</div>', unsafe_allow_html=True)
        

        
#         st.subheader("📈 Visualisation des scores (Barres horizontales)")

#         df_bar = pd.DataFrame(results)
        
#         fig = px.bar(
#               df_bar,
#               x="Score",
#               y="Nom CV",
#               orientation="h",
#               text="Score",
#               color="Score",
#               color_continuous_scale=[
#                    (0.0, "#f44336"),  
#                    (0.5, "#ff9800"),  
#                    (0.75, "#4caf50")
#               ],
#               title="Score de correspondance des CVs"
#         )
#         fig.update_layout(
#               xaxis_title="Score de correspondance",
#               yaxis_title="Nom du CV",
#               yaxis=dict(autorange="reversed"),  
#               height=400
#         )
#         st.plotly_chart(fig, use_container_width=True)

       


# else:
#     st.info("ℹ️ Veuillez entrer une description de poste et téléverser au moins un CV.")

# st.markdown('</div>', unsafe_allow_html=True)



import streamlit as st
import fitz  
import joblib 
import re
import pandas as pd
import plotly.express as px
from sklearn.metrics.pairwise import cosine_similarity
import datetime


vectorizer = joblib.load("vectorizer.pkl")


def extract_text_from_pdf(file):
    text = ""
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    for page in pdf:
        text += page.get_text()
    return text


def extract_contact_info(text):
    # Email
    email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}', text)
    email = email_match.group(0) if email_match else ""

    # Téléphone (plus flexible)
    # phone_match = re.search(r'(\+?\d{1,3}[-.\s]?)?(\(?\d{2,4}\)?[-.\s]?){2,4}\d{2,4}', text)
    # phone = phone_match.group(0) if phone_match else ""

    phone_match = re.search(r'(\+?\d[\d\s\-().]{6,}\d)', text)
    phone = phone_match.group(0) if phone_match else ""


    return email, phone


# ----------------- Extraction Compétences -----------------
def extract_skills(text):
    # Liste de référence (statique)
    skills_keywords = [
        'Python','Java','C','C++','Django','Flask','React','Angular','Vue.js','Node.js','Express', 
        'SQL','MySQL','PostgreSQL','MongoDB','NoSQL','HTML','CSS','JavaScript','TypeScript',
        'Machine Learning','Deep Learning','NLP','Computer Vision','Data Science','Pandas','NumPy',
        'Scikit-learn','TensorFlow','PyTorch','Keras','Git','GitHub','Docker','Kubernetes','AWS',
        'Azure','GCP','Agile','Scrum','DevOps','CI/CD','Linux','Unix','Bash','Shell Scripting',
        'Cybersecurity','Network Security','Penetration Testing','Big Data','Hadoop','Spark','Kafka',
        'REST API','GraphQL','Microservices','Web Development','Mobile Development','UI/UX Design',
        'Figma','Adobe XD'
    ]

    # Recherche dynamique : après "Compétences", "Skills", etc.
    pattern = r"(compétences|skills|technologies|technical skills)[:\-]?\s*(.+)"
    matches = re.findall(pattern, text, re.IGNORECASE)

    skills_found = []

    for _, skills_text in matches:
        parts = re.split(r"[,\n;/]", skills_text)
        for part in parts:
            skill = part.strip()
            if len(skill) > 1:
                # Vérifie si ça correspond à une compétence connue
                for keyword in skills_keywords:
                    if re.search(r"\b" + re.escape(keyword) + r"\b", skill, re.I):
                        skills_found.append(keyword)

    # Ajouter aussi les compétences trouvées dans tout le texte (fallback statique)
    for skill in skills_keywords:
        if re.search(r"\b" + re.escape(skill) + r"\b", text, re.I):
            skills_found.append(skill)

    return set(skills_found)


def get_score_color(score):
    if score >= 0.75:
        return "#4caf50"  
    elif score >= 0.5:
        return "#ff9800"  
    else:
        return "#f44336"  


today_str = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

def get_comment(score):
    if score >= 0.75:
        return "✅ Excellente correspondance avec l’offre."
    elif score >= 0.5:
        return "⚠️ Compétences intéressantes, mais partielle."
    else:
        return "❌ Faible correspondance avec le poste."


# ----------------- Interface Streamlit -----------------
st.markdown("""
<style>
/* Fond dégradé global */
.stApp {
    background: linear-gradient(rgba(30,60,114,0.8), rgba(42,82,152,0.8)),
                url("https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=1920&q=80");
    background-size: cover;
    background-position: center;
    color: white;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    padding: 50px 0;
}
...
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
/* Fond dégradé global */
.stApp {
    background: linear-gradient(rgba(30,60,114,0.8), rgba(42,82,152,0.8)),
                url("https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=1920&q=80");
    background-size: cover;
    background-position: center;
    color: white;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    padding: 50px 0;
}

/* Container principal */
.main-container {
    background-color: rgba(255, 255, 255, 0.08);
    border-radius: 25px;
    padding: 40px;
    margin: auto;
    max-width: 1000px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.4);
}

/* Scrollable container pour résultats */
.scrollable-results {
    max-height: 500px;
    overflow-y: auto;
    padding-right: 10px;
}

/* Titre principal */
h1 {
    color: #FFD700;
    text-align: center;
    font-family: 'Arial Black', sans-serif;
    margin-bottom: 5px;
}

/* Sous-titre */
h4 {
    color: #FFDD00;
    text-align: center;
    margin-bottom: 30px;
}

/* Boutons modernes */
button, .stButton>button {
    background-color: #87ceeb !important;
    color: #000 !important;
    font-weight: bold;
    border-radius: 10px;
    padding: 8px 20px;
    transition: 0.3s;
}
button:hover, .stButton>button:hover {
    background-color: #00bfff !important;
}

/* Zones de texte */
textarea {
    background-color: rgba(255, 255, 255, 0.95) !important;
    color: black !important;
    border-radius: 12px;
    padding: 15px;
    font-size: 16px;
}

/* Upload box */
.stFileUploader>div {
    background-color: rgba(255, 255, 255, 0.95);
    border-radius: 12px !important;
    padding: 15px !important;
    color: black !important;
}

/* Résultats stylisés (cards) */
.result-card {
    background-color: rgba(255,255,255,0.1);
    border-radius: 20px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.4);
    color: white;
    transition: transform 0.2s, box-shadow 0.2s;
}
.result-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(0,0,0,0.6);
}

/* Barre de score */
.progress-bar {
    background-color: rgba(255,255,255,0.3);
    border-radius: 10px;
    height: 15px;
    width: 100%;
    margin-top: 10px;
}
.progress-fill {
    background-color: #FFD700;
    height: 100%;
    border-radius: 10px;
}

/* Labels */
label, .stTextArea label, .stFileUploader label {
    color: #FFD700 !important;
    font-weight: bold;
    font-size: 18px;
}

/* Messages d'info */
.stAlert {
    background-color: rgba(255, 255, 255, 0.1) !important;
    color: #FFD700 !important;
    border: 2px solid #FFD700 !important;
    border-radius: 50px;
    font-weight: bold;
    text-align: center;
}

/* Paragraphes */
p {
    color: white;
}
</style>
""", unsafe_allow_html=True)


st.markdown('<div id="main-container">', unsafe_allow_html=True)

st.image("logo1.png", width=120)
st.title("🤖 Plateforme d’évaluation de CV intelligente")
st.markdown("<h4>Optimisez votre recrutement avec l'IA</h4>", unsafe_allow_html=True)


job_desc = st.text_area("✍️ Description du poste", height=200)
uploaded_files = st.file_uploader("📂 Téléverser les CVs (PDF uniquement)", type=["pdf"], accept_multiple_files=True)


if st.button("🚀 Analyser les CVs") and job_desc and uploaded_files:
    with st.spinner("🔎 Analyse en cours..."):
        job_vector = vectorizer.transform([job_desc])

        # Extraire compétences de la description de poste
        job_skills_set = extract_skills(job_desc)

        results = []
        for file in uploaded_files:
            text = extract_text_from_pdf(file)
            cv_vector = vectorizer.transform([text])
            score = cosine_similarity(job_vector, cv_vector)[0][0]
            email, phone = extract_contact_info(text)
          
            cv_skills_set = extract_skills(text)
            # Compétences communes
            common_skills = cv_skills_set.intersection(job_skills_set)
       
            results.append({
                "Nom CV": file.name,
                "Email": email,
                "Téléphone": phone,
                "Compétences": ", ".join(sorted(common_skills)) if common_skills else "Aucune compétence en commun",
                "Score": round(score, 3),
                "Texte complet": text
            })

        
        results = sorted(results, key=lambda x: x["Score"], reverse=True)

        st.success("✅ Analyse terminée.")
        st.subheader("📊 Résultats détaillés :")

        
        st.markdown('<div class="scrollable-results">', unsafe_allow_html=True)

        for i in range(0, len(results), 2):  
            cols = st.columns(2)
            for j in range(2):
                if i + j < len(results):
                    cv = results[i + j]
                    with cols[j]:
                        color = get_score_color(cv['Score'])
                        st.markdown(f"""
                            <div class="result-card">
                                <h3>📄 {i+j+1}. {cv['Nom CV']}</h3>
                                <p><b>Email :</b> {cv['Email']}</p>
                                <p><b>Téléphone :</b> {cv['Téléphone']}</p>
                                <p><b>Compétences :</b> {cv['Compétences']}</p>
                                <p><b>Score :</b> {cv['Score']}</p>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: {cv['Score']*100:.1f}%; background-color:{color};"></div>
                                </div>
                                <p><b>Date analyse :</b> {today_str}</p>
                                <p><b>Commentaire :</b> {get_comment(cv['Score'])}</p>
                            </div>
                        """, unsafe_allow_html=True)



        st.markdown('</div>', unsafe_allow_html=True)
        

        
        st.subheader("📈 Visualisation des scores (Barres horizontales)")

        df_bar = pd.DataFrame(results)
        df_bar["Couleur"] = df_bar["Score"].apply(get_score_color)

        fig = px.bar(
              df_bar,
              x="Score",
              y="Nom CV",
              orientation="h",
              text="Score",
              color="Couleur",   # Utilise la colonne couleur
              color_discrete_map="identity",  # Respecte les couleurs données
              title="Score de correspondance des CVs"
        )
        fig.update_layout(
              xaxis_title="Score de correspondance",
              yaxis_title="Nom du CV",
              yaxis=dict(autorange="reversed"),  
              height=400
        )
        st.plotly_chart(fig, use_container_width=True)


else:
    st.info("ℹ️ Veuillez entrer une description de poste et téléverser au moins un CV.")

st.markdown('</div>', unsafe_allow_html=True)
