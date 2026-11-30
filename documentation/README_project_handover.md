# 📋 Guide de Passation de Projet - UnRealCheck Core Engine

* **Objectif :** Transférer la propriété du système à une nouvelle équipe de développement.
* **Statut actuel :** MVP (Minimum Viable Product) - Architecture fonctionnelle complète.
* **Risque majeur :** La dépendance au savoir expert et la performance en temps réel.

## 🎯 Architecture et Flux de Données

Le flux complet de l'analyse UnRealCheck fonctionne selon cette séquence :

```mermaid
graph LR
    A[Source Externe<br/>Vidéo/Image] --> B(Extension Edge Collector - JS)
    B --> C{"Payload:<br/>{Vidéo, Contexte METAR, Sources}"}
    C --> D["Serveur UnRealCheck<br/>(FastAPI)"]
    D --> E("ContextualFilter<br/>- Distrib. Probabiliste")
    E --> F("CheckSpec<br/>- Calcul des Résidus")
    F --> G("DevinOS<br/>- Diagnostic & Ponderation")
    G --> H{"Résultat :<br/>Score P de Plausibilité"}
    H --> I["Frontend Popup/UI"]


````



## ⚠️ Méthodologie de Test Critique
* **Test de Stress Météo :** Simuler des transitions rapides de METAR pour vérifier la stabilité du ContextualFilter.
* **Test de Charge :** Mesurer la latence globale du pipeline (doit être < 200ms).
* **Maintenance du Savoir :** Tout ajout d'une nouvelle source lumineuse ou règle physique doit passer par le processus de validation de la doctrine.

## 🏗️ Comment Développer de Nouvelles Fonctionnalités
Niveau	Complexité	Action Requise	Impact
Alpha	Facile	Ajout d'un nouveau CheckSpec	Basique : Nouvelle loi physique connBeta	Moyen	Améliorer le ContextualFilter	Moyen : Nouvelles sources de données externes
Gamma	Expert	Développer des mécaniques graphiques	Avancé : Corpus de connaissances graphiques
