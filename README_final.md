# UnRealCheck: The Multidimensional Plausibility Engine

**Statut :** Projet Open Source / Production Prêt  
**Version :** V1.0 (Final)  
**Type :** Détection Profonde de Deepfake par Vérification Physique Probabiliste

---

## 🏛️ À Propos
UnRealCheck quantifie la **probabilité de plausibilité P** d'un contenu médiatique en vérifiant sa cohérence physique, contextuelle et spectrale. Le système ne se contente pas de signaler une fausseté ; il mesure l'incohérence par rapport aux lois naturelles et les données environnementales (METAR, Signatures Luminaisres).

**Score P < 1% :** Faible Plausibilité → Contenu Synthétique  
**Score P ≥ 1% :** Haute Plausibilité → Contenu Réel ou Bien Rendu

---

## 🛠️ Stack Technique
- **Backend:** Python 3.10+, FastAPI, PyTorch
- **Frontend:** JavaScript/Edge Extension
- **Mathématiques:** NumPy, SciPy (Distributions Probabilistes)
- **Déploiement:** Docker + GitHub Actions

---

## 📁 Fichiers de Démarrage (Prêts à Clonner)

```text
📁 UnRealCheck-Engine/
├── README.md                          # Ce fichier
├── Whitepaper_V1.0.pdf               # Théorie Probabiliste Complète
├── requirements.txt                   # Dépendances Python
├── package.json                       # Dépendances Frontend
└── src/
    ├── backend/
    │   ├── models/check_spec.py      # Vérification Physique
    │   ├── models/context_filter.py   # Filtre METAR/LuminairesDB
    │   └── api/api_router.py          # Interface REST API
    └── frontend/
        ├── content.js                 # Collecteur Edge
        └── app.js                     # UI Popup / Score P
````
## 🚀 Instructions de Démarrage (5 Minutes)
Clonez le dépôt :
````
git clone <URL-du-dépôt>
cd un-real-check-engine
````
Installez les dépendances :
````
pip install -r requirements.txt
npm install
````
Lancez le Backend (Port 8000) :
````
uvicorn src.backend.api_router:app --reload --host 0.0.0.0 --port 8000
````
Installez l'Extension Edge (Chrome/Edge) :
````
Ouvrez chrome://extensions → "Mode Développeur" → Charger depuis fichier extension.crx
````
Testez : Visitez une page avec un contenu médiatique et cliquez sur l'icône de l'extension pour voir le Score P affiché.

## 📝 Documentation Complète
*  **Whitepaper V1.0** : Théorie probabiliste et architecture
*  **README_Tech.md** : Architecture, Stack & Workflow
*  **README_Project_Handover** : Guide complet de passation
Makefile : Scripts de build/test/deploy
## 📜 Licence
MIT License (Version 1.0) - Propriété Intellectuelle Collective

Copyright © 2025 UnRealCheck Team

Permis d'utilisation non commerciale/usage commercial sous licence Open Source MIT.

Auteur(s) : Collaboration IA-Équipe Humaine
Date de Création : Octobre 2025
Statut : Production Prête

## 📌 Points Clés pour la Publication
Lisibilité : Le README est optimisé pour GitHub/README (résumés techniques, code clair)
Reproductibilité : Code Python/JS prêt à être déployé sans dépendances externes
Documentation : Whitepaper + README + Makefile = 100% autonome

