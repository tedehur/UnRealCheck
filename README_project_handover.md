# 📋 Guide de Passation de Projet - UnRealCheck Core Engine

**Objectif :** Transférer la propriété du système à une nouvelle équipe de développement.
**Statut actuel :** MVP (Minimum Viable Product) - Architecture fonctionnelle complète.
**Risque majeur :** La dépendance au savoir expert et la performance en temps réel.

## 🎯 Architecture et Flux de Données

Le flux complet de l'analyse UnRealCheck fonctionne selon cette séquence :

```mermaid
flowchart TB
subgraph infra[Infrastructure]
direction LR
A[Serveur ALPHA A]
B[Serveur BÊTA B]
end

LD[Liaison directe A/B\nVote matériel FPGA]

A --> LD
B --> LD

subgraph postes[Postes dual-homed]
direction LR
P1[Poste 1 : Réa]
P2[Poste 2 : Urgences]
P3[Poste 3 : Bloc]
P4[Poste 4 : Pharmacie]
P5[Poste 5 : Imagerie]
end

A -->|5 liens| P1
B -->|5 liens| P1
A -->|5 liens| P2
B -->|5 liens| P2
A -->|5 liens| P3
B -->|5 liens| P3
A -->|5 liens| P4
B -->|5 liens| P4
A -->|5 liens| P5
B -->|5 liens| P5
```
