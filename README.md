# ☕ Système de Boissons — POO Python

Projet réalisé par **OUTAHAR Doha**  
Module : Développement web avancé — Back end Python | 2025/2026  
Encadrant : Prof. Sara AHSAIN

---

## 🎯 Objectif

Construire progressivement un système de gestion de boissons pour un café en appliquant les principes de la **Programmation Orientée Objet** en Python.

---

## 🧱 Concepts appliqués

- **Classe abstraite** (`ABC`) comme base commune à toutes les boissons
- **Pattern Decorator** pour ajouter les ingrédients (Lait, Sucre, Caramel)
- **Héritage multiple** pour le système de fidélité (`CommandeFidele`)
- **Surcharge d'opérateur** (`+`) pour combiner deux boissons
- **@dataclass** pour modéliser le client

## 📋 Exemple de sortie

```
Commande : Café simple, Lait, Sucre
Prix : 2.7€

Client : Ahmed
  - Café simple, Sucre, Lait : 2.7€
  - Thé : 1.5€
Total : 4.2€
  +4 points de fidélité ajoutés à Ahmed
```
