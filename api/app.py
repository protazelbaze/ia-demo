from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

# Charger un modèle léger en français
classifier = pipeline("text-classification", model="camembert-base")

app = FastAPI(title="IA Démo Université")

class TextInput(BaseModel):
    text: str

# ✅ Endpoint racine (message d'accueil)
@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "Bienvenue sur l’API IA Démo Université",
        "docs_url": "/docs"
    }

# ✅ Endpoint de santé (pour monitoring / test rapide)
@app.get("/health")
def health():
    return {"status": "healthy"}

# ✅ Endpoint de classification
@app.post("/classify/")
def classify(input: TextInput):
    result = classifier(input.text)
    return {"input": input.text, "classification": result}
