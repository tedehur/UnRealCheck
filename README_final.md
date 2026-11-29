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
