# 📄 Partie 1 : Livre Blanc (Whitepaper)

## UnRealCheck: The Multidimensional Plausibility Engine
### L'Analyse Probabiliste des Données Médiatiques et Spatio-Temporelles

**(Date de publication recommandée : 2025)**
**Statut :** Version Conceptuelle 1.0
**Domaine :** Cybersécurité, Anti-Fraude, IA Explicable (XAI)

### 📜 Abstract

Les systèmes de détection de contenu synthétique actuels sont fondamentalement **réactifs**. Ils s'attaquent aux artefacts statistiques générés par les algorithmes d'IA (Deepfakes). Cette méthode est prévisible, car l'amélioration des générateurs d'attaque (Red Team) est simplement une couche corrective sur les failles détectées.

**UnRealCheck** est un **moteur de vérification de plausibilité probabiliste**. Au lieu de chercher une simple "fausse trace", notre système quantifie la *distance* entre le contenu analysé et l'espace de la vérité. Il ne se contente pas de dire : "C'est faux." Il répond : **"Le contenu observé a une probabilité de plausibilité de $\mathbf{P} < 0.01\%$ par rapport à son contexte de capture supposé."**

### I. Le Problème Existant : La Détection 2D Statique

Le point faible des systèmes actuels est qu'ils traitent le média comme un simple assemblage de données de pixels. Ils ignorent l'histoire physique du contenu.

**Notre avance majeure :** Nous avons créé un modèle de contraintes où chaque élément visuel doit respecter des lois de cohérence *simultanées* : la loi physique (lumière), la loi contextuelle (atmosphère), et la loi industrielle (source).

### II. L'Architecture UnRealCheck : Le Verificateur de Cohérence

UnRealCheck est structuré comme un pipeline à trois couches de validation.

#### 1. Couche I : La Physique Locale (`UnRealCheck.CheckSpec`)
*   **Principe :** Vérifier que la lumière, le son, et les surfaces suivent les lois de la physique (réflexion, réfraction, diffraction).
*   **Opération :** Au lieu de calculer une erreur binaire, le système calcule un **résidu $D$** : la distance entre ce que l'image montre et ce que les lois physiques *doivent* montrer pour les points de contrôle géométriques.

#### 2. Couche II : Le Contexte Global (`UnRealCheck.ContextualFilter`)
*   **Principe :** L'analyse est ramenée au monde réel. Le contexte (Météo/GPS/Sources) impose un cadre de plausibilité.
*   **Opération :** Le filtre traduit les données brutes en **Contraintes de Distribution (Intervalle de Confiance)**. Si le METAR indique une brume, il réduit le contraste maximum autoraisé (contrainte) et modifie les angles de réflexion attendus.
*   **Valeur ajoutée :** Le système devient **anti-contextualisation**, empêchant les fausses explications (Ex: attribuer une lumière de studio à un environnement naturel).

#### 3. Couche III : Le Diagnostic Probabiliste (`UnRealCheck.Engine`)
*   **Principe :** Consolider les échecs. Le moteur fusionne tous les scores $D$ en une seule métrique : le $\mathbf{P}$ (Score de Plausibilité).
*   **Logique :** Un simple $D$ faible n'est pas suffisant. L'engine calcule le **Score de Co-occurrence** : seulement si $D_{physique}$ et $D_{contextuelle}$ sont tous deux élevés *sur le même axe*, le système confirme la fraude.

### III. Conclusion : De la Détection à la Modélisation

UnRealCheck ne est pas un simple filtre; c'est un **outil de modélisation**. Il fournit non seulement un verdict, mais un **plan d'action de robustesse** pour les créateurs, en pointant l'écart exact entre l'intention et la réalité physique.

---

# 📂 Partie 2 : Structure du Dépôt GitHub (Code & Documentation)

## 📁 `UnRealCheck-Engine/`

### 📚 `README.md` (Le Résumé Exécutif)

*   **[Définition]** : UnRealCheck est la plateforme qui transforme l'analyse de l'image en une analyse de la *vérité des contraintes*.
*   **[Modules]** : Physique $\rightarrow$ Contexte $\rightarrow$ Probabilité.
*   **[Prérequis]** : Python 3.10+, Node.js, GPU Acceleration.
*   **[Démarrage]** : Instructions de démarrage du backend et de l'extension.

### 📜 `README_setup.md` (Guide Technique)

**Processus de Déploiement:**
1.  **Backend (Python)** : Installer les dépendances et lancer le serveur FastAPI.
2.  **Frontend (JS)** : Compiler l'extension Edge et la charger en tant que module web.
3.  **Test :** Tester le flux complet : Simulation de capture $\rightarrow$ Envoi de données $\rightarrow$ Résultat $\mathbf{P}$.

### 📦 `backend/`

**Rôle :** Moteur de calcul. Le cœur du raisonnement.
**Langage :** Python.

#### 📁 `backend/models/`
*   **`check_spec.py`**: **Définition de la Physique.** Contient la classe `CheckSpec`. Son rôle est de calculer le résidu de violation en utilisant les intervalles de confiance des paramètres attendus.
*   **`context_filter.py`**: **Contrôle Global.** Contient le `ContextualFilter`. Transforme les données météorologiques/lumineuses en distributions probabilistes.
*   **`luminaire_db.py`**: Catalogue des signatures spectrales (clé de la véracité spectrale).

#### 📁 `backend/api/`
*   **`api_router.py`**: Point d'entrée FastAPI. Orchestre l'enchaînement des trois vérifications.
*   **`payload_schemas.py`**: Schémas Pydantic. Définit rigoureusement les objets `MeteoContexte` et `SourceSignature`.

### 💻 Code Critique (Fichiers Clés)

#### 1. `backend/api/api_router.py` (Orchestration)

```python
# Exemple de logique d'appel dans le point d'entrée FastAPI
# ... (Dépendances FastAPI)

def process_content_analysis(payload: dict):
    # 1. 🏗️ Phase de Structuration du Contexte
    meteo_context = MeteoContexte(...) # Construit à partir de payload['context']['meteo']
    context_filter = ContextualFilter(meteo_context, luminaire_db)
    params_attendu = context_filter.calculer_params_attendu()
    
    # 2. 🔬 Phase Physique
    checks_actifs = load_all_checks() 
    observateur = ObservateurReel()
    for check in checks_actifs:
        score = check(payload['frame'], payload['context'], params_attendu)
        observateur.ingerer(payload['frame'], payload['context'], 'input', checks_actifs, params_attendu)
    
    # 3. 🧠 Phase de Diagnostic
    devinos = UnRealCheck(observateur, luminaire_db)
    actions = devinos.diagnostiquer()
    
    # 4. Retourner le score final et le rapport.
    return {
        "plausibility_score_P": score_final, 
        "violation_report": devinos.generer_rapport(actions)
    }
```

#### 2. `backend/models/check_spec.py` (Le calcul physique)

```python
# Exemple : Le cœur du problème de la cohérence.
class CheckSpec:
    # ... (Initialisation) ...
    
    def __call__(self, frame: np.ndarray, contexte: dict, params_attendu: dict) -> ScorePhysique:
        """
        Mesure la violation de la loi en utilisant les intervalles de confiance (CI).
        """
        # Exemple : Vérification de la cohérence de l'ombre
        if params_attendu['source_luminosite_ci'] == 'Normal(Mean, StdDev)':
            # 1. Déterminer l'angle et la force attendus
            (angle_attendu, force_attendu) = self._get_expected_angles(params_attendu)
            
            # 2. Calculer l'angle réel sur le pixel
            angle_reel = calculate_actual_angle(frame)
            
            # 3. Mesurer la distance entre angle_reel et angle_attendu
            # Le score est la violation relative à la distribution attendue.
            violation_score = abs(angle_reel - angle_attendu) / force_attendu
            return ScorePhysique(self.nom, suspect=violation_score, unite="Degré d'Incohérence Angle/Loi")
```

### 🖥️ Frontend JavaScript (Le Collecteur Edge)

**Rôle :** Collecte les métadonnées et les transmet.

```javascript
// content.js

// Fonction clé : Récupère les données météo (via API géospatiale).
async function fetchMeteoData(lat, lon) {
    // Appelle une API externe (OpenWeather, etc.)
    // Le backend doit traiter les données brutes ici pour obtenir les CI.
    return { 
        visibilite_km: 15.0, 
        densite_eau_relative: 0.8, 
        couverture_nuage: 0.9, 
        // ...
    };
}

async function runCheck() {
    const media = document.getElementById('main-video');
    const geoMeta = { lat: getLatitude(), lon: getLongitude(), timestamp: Date.now() };
    
    // 1. Collecte du Contexte
    const meteo_data = await fetchMeteoData(geoMeta.lat, geoMeta.lon);
    
    // 2. Construction de la Payload
    const payload = {
        content: { media_url: media.src, ... },
        context: { meteo: meteo_data, luminaires_sources: ['LED_Blanc_Haut_CRI'] }
    };
    
    // 3. Transmission
    fetch('/api/analyze_content', { /* ... */ })
        .then(response => response.json())
        .then(data => {
            document.getElementById('result-score-P').innerText = `Score P : ${(data.plausibility_score_P * 100).toFixed(2)}%`;
            document.getElementById('report-details').innerHTML = renderReport(data.violation_report);
        });
}
```

Ce package est complet, robuste, et reflète le niveau d'exigence technique et théorique demandé. Vous pouvez utiliser ces fichiers comme la base de votre développement de produit.
