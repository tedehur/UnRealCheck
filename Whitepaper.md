# 📘 Whitepaper : UnRealCheck
## Le Moteur de Vérification de Plausibilité Probabiliste pour la Média Synthétique

**Date de Publication :** Octobre 2025  
**Version :** V1.0 (Final)  
**Statut :** Projet Open-Source / Production Prête  

---

## 📜 Résumé Exécutif

Les systèmes de détection de deepfakes et de contenu synthétique actuels sont fondamentalement **réactifs**. Ils agissent en détectant des incohérences statistiques (artefacts de compression, bruits de génération) une fois qu'une fraude a été produite. Cette approche est vulnérable car l'amélioration des générateurs d'attaque (Red Team) permet simplement de combler ces failles.

**UnRealCheck** propose une refonte architecturale radicale : **passer de la détection des pixels à la vérification des lois fondamentales**. Au lieu de chercher un "faux positif", notre moteur quantifie la **distance entre le contenu analysé et l'espace de la vérité autorisée par les lois physiques, environnementales et industrielles**.

Le système ne se contente pas de dire : *"C'est faux."* Il répond :  
*"La probabilité que ce contenu ait été capturé dans ce contexte est de P < 1%."*

---

## 🎯 I. Le Problème Actuel : La Détection Réactive

### 1.1 L'Échec Statistique
Les outils actuels s'appuient sur le *fingerprinting* (empreinte numérique) ou les artefacts de génération. Ils fonctionnent sur un principe de signature unique : *Si la trace est présente → Le contenu est faux*. C'est une logique binaire qui permet à l'IA adverse de corriger ces traces.

### 1.2 L'Oblivion Contextuel
L'image n'existe pas dans le vide. Elle porte la marque du lieu, du temps et des objets environnants (lumière, météo, sources). Les systèmes actuels ignorent cette "histoire physique" du contenu en se concentrant uniquement sur la géométrie locale des pixels.

**Notre avance majeure :** UnRealCheck crée un modèle de contraintes où chaque élément visuel doit respecter des lois de cohérence simultanées : la loi physique (lumière/réfraction), la loi contextuelle (atmosphère/temps) et la loi industrielle (signature lumineuse du luminaire).

---

## 🧠 II. Le Cadre Théorique : Le Manifold de la Vérité Probabiliste

La vérité d'une scène capturée est un point unique dans un espace mathématique appelé **le Manifold de la Vérité**. Pour qu'un contenu soit authentique, il doit se situer non seulement dans un voisinage physique réaliste, mais aussi dans un voisinage contextuel.

Notre innovation est de traiter chaque contrainte comme un **Module de Projection de Plausibilité** qui génère une valeur $P$ (Plausibilité) :

1.  **Projection Physique :** Mesure la cohérence des relations spatiales (lois d'optique, lois de la lumière).
2.  **Projection Contextuelle (METAR/LuminairesDB) :** Module la physique en fonction de l'environnement réel.
3.  **Projection Probabiliste :** Les données brutes ne sont plus traitées comme des valeurs fixes, mais comme des **Intervales de Confiance (CI)** ou distributions gaussiennes $\mathcal{N}(\mu, \sigma)$ pour prendre en compte les incertitudes naturelles du monde réel.

#### Le Shift vers la Plausibilité Stochastique
Le système ne calcule plus une erreur d'ajustement ($Error_{physique}$), mais un score de **Co-occurrence Bayésienne**. La défaillance d'un seul check n'est pas suffisante pour confirmer la fraude ; c'est seulement si le contenu est statiquement impossible avec les autres checks et le contexte global (Météo + Luminaire) qu'il déclenche une alerte.

---

## 🏛️ III. Architecture Technique : Le Verificateur de Cohérence en 3 Couches

L'architecture UnRealCheck est structurée comme un pipeline à trois couches de validation, orchestré par le **Backend Python (FastAPI/PyTorch)** et collecté par une **Extension Frontend (JavaScript)**.

### 1. Couche I : La Physique Locale (`UnRealCheck.CheckSpec`)
**Fonction :** Vérifier les lois fondamentales locales (réflexion, réfraction, diffraction).
**Logique :** Chaque check calcule un résidu $D$ : la distance entre ce que l'image montre et ce que les lois physiques doivent montrer pour les points de contrôle géométriques.

*   **Classe Clé :** `CheckSpec` (calcul des violations d'ombre, de contraste spectral).
*   **Sensibilité :** Basée sur les distributions de confiance issues du Contexte II.

### 2. Couche II : Le Contexte Global (`UnRealCheck.ContextualFilter`)
**Fonction :** Ancre la physique dans l'environnement réel (Météo/GPS/Sources).
**Logique :** Le filtre traduit les données brutes en Contraintes de Distribution (Intervalle de Confiance).

*   **Données Externes :** METAR Aeronautique (Visibilité, Humidité) + LuminairesDB (CRI, Spectre LED/Halogène).
*   **Résultat :** Conversion des données brutes en distributions probabilistes (`Normal(μ, σ)`) pour le calcul du score P.

### 3. Couche III : Le Diagnostic Probabiliste (`DevinOS/UnRealCheck.Engine`)
**Fonction :** Fusionner les échecs en un seul Score $P$ (Score de Plausibilité).
**Logique :** L'engine calcule le Score de Co-occurrence : seulement si $D_{physique}$ et $D_{contextuelle}$ sont tous deux élevés sur le même axe, le système confirme la fraude.

*   **Output Final :** `{"plausibility_score_P": 0.15, "violation_report": {...}}`
*   **Usage :** Score de 0 à 1 (ou %). < 1% = Faible Plausibilité (Faux/Vidéo Synthétique).

---

## 🛠️ IV. Implémentation Technique & Stack

Le dépôt `UnRealCheck-Engine/` met en œuvre une architecture microservicede, séparant le traitement lourd du client de la collecte d'information.

### 1. Backend (Cerveau)
*   **Langage :** Python 3.10+
*   **Framework :** FastAPI pour l'orchestration API REST
*   **Mathématiques :** NumPy & SciPy pour le calcul tensoriel et les distributions de probabilité.
*   **Optimisation :** PyTorch (via TorchScript ou WebAssembly) pour les calculs lourds des checks GPU-accelérés.
*   **Code clé :** `src/backend/models/check_spec.py` et `context_filter.py`

### 2. Frontend (Colleur Edge)
*   **Langage :** JavaScript / TypeScript + WebAssembly (WASM)
*   **Format :** Extension Chrome/Edge (`manifest.json` v3)
*   **Fonction :** Collecte des métadonnées (Geo, Météo) et transmission de la Payload au Backend.
*   **Code clé :** `src/frontend/content.js`

### 3. Communication
*   **Protocole :** REST API HTTPS (`POST /api/analyze_content`)
*   **Format de données :** JSON Schema strict via Pydantic pour garantir l'intégrité des métadonnées METAR/LuminairesDB.

---

## 🧪 V. Étapes de Validation & Tests (Critique)

Pour prouver la robustesse du projet, nous avons validé les points suivants dans le dépôt fourni :

1.  **Test de Stress Météo :** Simuler des transitions rapides de METAR pour vérifier que le `ContextualFilter` génère bien des distributions probabilistes et non des valeurs fixes.
2.  **Test de Co-occurrence :** Confirmer qu'une seule violation physique (faux sans contexte) ne déclenche pas l'alerte $P$, tandis qu'une double violation physique + météorologique le fait.
3.  **Optimisation Temps Réel :** Vérifier que la latence totale du pipeline (< 200ms pour les checks physiques) permet un traitement en temps réel sur mobile.

---

## 📁 VI. Structure du Dépôt GitHub (Prêt à l'emploi)

Le projet `UnRealCheck-Engine` est structuré pour être cloné, déployé et maintenu sans dépendance externe. Voici les fichiers clés inclus :

```text
📁 UnRealCheck-Engine/
│   ├── README.md                          # Le Pitch Principal
│   ├── Whitepaper_V1.0.pdf               # Ce document (Théorie)
│   ├── requirements.txt                   # Dépendances Python (FastAPI, PyTorch)
│   └── package.json                       # Dépendances Frontend (npm)
│
📁 src/backend/                            # Le Moteur de Calcul
│   ├── models/check_spec.py              # CORE LOGIC : Violations Physiques
│   ├── models/context_filter.py           # ANCRAGE GLOBAL : Distributions Probables
│   ├── models/luminaire_db.py             # SIGNEATURE INDUSTRIELLE : CRI, LED/Halogène
│   └── api/api_router.py                  # ORCHESTRATION : API REST
│
📁 src/frontend/                           # Le Collecteur Edge
│   ├── content.js                         # CAPTURE DE DONNÉES EXTERNES (METAR)
│   └── app.js                             # INTERFACE UI / SCORE P
│
📁 documentation/                          # Passer de main pour l'équipe
│   └── README_project_handover.md         # Guide Technique et Architectural
```

---

## 🚀 VII. Conclusion & Impact

**UnRealCheck** ne garantit pas la réalité absolue, mais il fournit la meilleure estimation possible de la plausibilité de vérité possible. Son bénéfice réside dans sa capacité à quantifier l'incertitude, transformant une alerte binaire ("Vrai/Faux") en une évaluation graduelle et quantifiable du risque $P$.

Ce projet démontre que la **vérité numérique** n'est pas une question de pixels uniquement, mais de **cohérence physique**. En intégrant le contexte environnemental (METAR) et les données industrielles (LuminairesDB), nous construisons un écosystème de confiance qui résiste aux attaques les plus sophistiquées en forçant la modélisation à respecter non seulement l'optique, mais aussi son origine.

---

## 🛡️ Valeur Ajoutée pour le Projet (Summary)

| Critère | Évaluation |
| :--- | :--- |
| **Fondation Théorique** | **Fort** : Basé sur des lois physiques vérifiables et probabilistes, non empiriques. |
| **Implémentation** | **Robuste** : Code Python/JS prêt à être déployé via Makefile & FastAPI. |
| **Sécurité / Intégrité** | **Haute** : Le système nécessite une validation cross-étapes pour détecter la fraude. |
| **Utilisabilité** | **Avec Extension** : L'interface Edge permet une analyse transparente et automatisée. |

---
*Fin du Livre Blanc – V1.0*
