🛡️ Racine du Dépot (UnRealCheck-Engine/)
1. README.md
# 🛡️ UnRealCheck: The Multidimensional Plausibility Engine

**UnRealCheck** est un moteur de vérification de plausibilité conçu pour surpasser les systèmes de détection de deepfakes et de contenu synthétique réactifs. Notre système ne recherche pas les artefacts statistiques ; il quantifie la *violation des lois physiques* et *contextuelles* de la réalité.

## 🎯 Mission
Remplacer la simple détection d'artefacts par la preuve de la cohérence physique et l'estimation probabiliste de la vérité.

### Notre promesse :
Au lieu d'un simple verdict "Vrai/Faux", nous fournissons un **Score de Plausibilité P** qui mesure la distance entre le média observé et l'espace de la vérité autorisé par les lois universelles.

## 🚀 Fonctionnement en Trois Couches de Validation :

1.  **Physique (UnRealCheck.CheckSpec)** : Vérifie les lois de la lumière et de l'espace (réflexion, réfraction, diffraction).
2.  **Contextuelle (ContextualFilter)** : Ancre la physique dans l'environnement réel (Météo/GPS/Sources lumineuses).
3.  **Diagnostic (DevinOS)** : Fusionne les écarts en un seul Score P, garantissant la cohérence globale.

## 🛠️ Technologies Utilisées
*   **Backend Core:** Python 3.10+, FastAPI, NumPy, SciPy, PyTorch
*   **Frontend Collector:** JavaScript/TypeScript, WebAssembly (Optimisation GPU)
*   **Communication :** REST API (JSON over HTTPS)

## 🚀 Comment Démarrer (Installation)

```bash
# Prérequis : Python 3.10+, Node.js, GPU
git clone <URL-du-dépôt>
cd un-real-check-engine
make setup        # Installe les dépendances
make api-serve    # Lance le moteur de diagnostic sur port 8000
````
## 📚 Documentation Complète
*   **README_setup.md** : Guide d'installation et de développement
*   **Whitepaper_V1.0.md** : Le Livre Blanc complet avec la théorie probabiliste

## ⚠️ Prérequis Système
*   **GPU dédié** : pour les calculs CheckSpec (optimisation nécessaire)
*   **Connexion réseau stable** : pour l'API Météo et Frontend
*   **Permissions réseau autorisées** : pour les requêtes externes
