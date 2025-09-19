# Démonstrateur IA – FastAPI + CamemBERT + Docker

Ce projet met en place un démonstrateur d’intelligence artificielle basé sur un modèle **CamemBERT** (HuggingFace) déployé localement avec **FastAPI**, derrière un reverse proxy **Nginx** sécurisé en **HTTPS (Let’s Encrypt)**.

## 🚀 Fonctionnalités
- API REST exposée via FastAPI
- Documentation interactive Swagger : [https://ia-demo.plebiscite.eu/docs](https://ia-demo.plebiscite.eu/docs)
- Endpoint `/classify/` pour la classification de texte
- Endpoint `/health` pour vérifier l’état du service
- Déploiement conteneurisé (Docker + docker-compose)
- Certificats HTTPS automatiques (Let’s Encrypt + Certbot)

## 📂 Structure du projet
ia-demo/
├── api/
│ ├── app.py # Code FastAPI
│ ├── Dockerfile # Image API
│ └── requirements.txt # Dépendances Python
├── nginx/
│ └── nginx.conf # Configuration reverse proxy
├── certbot/
│ ├── conf/ # Certificats SSL
│ └── www/ # ACME challenge
├── docker-compose.yml
├── Makefile
└── README.md


## ⚙️ Installation & déploiement

### Prérequis
- Docker ≥ 20.10  
- docker-compose ≥ 2.x  

### Lancer le projet
```bash
make build   # Construire les images
make up      # Démarrer en arrière-plan
make logs    # Voir les logs

Le service est alors disponible sur :
👉 https://ia-demo.plebiscite.eu

make down

🔒 Certificats HTTPS

Les certificats sont générés et renouvelés automatiquement par Certbot via Nginx.
Les fichiers se trouvent dans certbot/conf/.

👥 Auteurs

Projet déployé dans le cadre d’un démonstrateur IA par Université Bordeaux Montaigne.

