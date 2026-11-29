# 📋 Guide de Passation de Projet - UnRealCheck Core Engine

**Objectif :** Transférer la propriété du système à une nouvelle équipe de développement.
**Statut actuel :** MVP (Minimum Viable Product) - Architecture fonctionnelle complète.
**Risque majeur :** La dépendance au savoir expert et la performance en temps réel.

## 🎯 Architecture et Flux de Données

Le flux complet de l'analyse UnRealCheck fonctionne selon cette séquence :

```mermaid

graph TD
    A[Source Externe<br/>Vidéo/Image] --> B(Extension Edge Collector<br/>(JS))
    B --> C(Payload<br/>JSON)<br/>Vidéo, Contexte METAR,<br/>Sources
    C --> D[Serveur UnRealCheck<br/>(FastAPI)]
    D --> E(ContextualFilter<br/>- Distrib. Probabiliste)
    E --> F(CheckSpec<br/>- Calcul des Résidus)
    F --> G(DevinOS<br/>- Diagnostic & Ponderation)
    G --> H{Résultat :<br/>Score P de Plausibilité}
    H --> I[Frontend Popup/UI]


    ...
