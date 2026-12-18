# 🎮 GAME ZONE — Caisse

Programme de caisse en ligne de commande pour un magasin de jeux vidéo, écrit en Python pur.
Il demande les informations du client et du produit, applique une remise membre et la TVA, puis imprime un ticket de vente.

Projet pratique réalisé après la section **Python Basics** du parcours [freeCodeCamp](https://www.freecodecamp.org/).

---

## ✨ Fonctionnalités

- 🧾 Impression d'un ticket de vente clair dans le terminal
- 🧹 Nettoyage des saisies (espaces en trop, majuscules incohérentes)
- 🏷️ Extraction de la catégorie à partir du code produit (ex. `ps5-2026-001` → `PS5`)
- 💳 Remise par paliers pour les membres
- 🧮 TVA de 20 % appliquée au montant après remise
- 🔐 Génération d'un code ticket à partir du nom du client (ex. `Mehdi` → `M3HD1`)
- 🎁 Manette offerte aux membres dont le total dépasse 8 000 DH

---

## 💸 Règles de remise

| Sous-total | Membre | Non-membre |
|---|---|---|
| ≥ 10 000 DH | 15 % | 0 % |
| 5 000 – 9 999 DH | 10 % | 0 % |
| < 5 000 DH | 5 % | 0 % |

La TVA (20 %) est appliquée **après** la remise.

---

## 🚀 Démarrage

### Prérequis

- Python 3.x
- Aucune bibliothèque externe

### Lancer le programme

```bash
git clone https://github.com/berradamehdi/gamezone-checkout.git
cd gamezone-checkout
python gamezone_checkout.py
```

---

## 🖥️ Exemple

```
===================================
	GAME ZONE
===================================
Customer name : mehdi
Product name :   playstation 5 pro
Product code : ps5-2026-001
Unit price : 7500
Quantity : 1
Member? (y/n): y



-----------------------------------
Ticket: M3HD1
Customer: Mehdi
Product: Playstation 5 Pro
Category: PS5
Subtotal: 7500.0 DH
Discount: 10.0% (-750.0 DH)
TAX: 20%
Total: 8100.0 DH
-----------------------------------
🎁 Free controller!
```

---

## 🧠 Notions Python pratiquées

| Notion | Utilisation |
|---|---|
| Variables et types (`str`, `int`, `float`, `bool`) | Client, produit, prix, quantité |
| `input()` et conversion de type (`int()`, `float()`) | Lecture des données saisies |
| Méthodes de chaînes (`strip`, `title`, `upper`, `lower`, `find`) | Nettoyage des saisies, lecture du code produit |
| Chaînage de méthodes | `text.strip().title()` |
| Slicing de chaînes | Extraction de la catégorie |
| `str.maketrans()` / `translate()` | Génération du code ticket |
| f-strings et séquences d'échappement | Affichage du ticket |
| Opérateurs arithmétiques et `round()` | Sous-total, remise, TVA |
| `if` / `elif` / `else` | Paliers de remise |
| Opérateurs booléens (`and`, `not`) | Vérification membre, cadeau |
| Fonctions, paramètres et `return` | Toute la logique de calcul |
| Paramètres par défaut | `get_total_with_tax(amount, tax=0.20)` |
| Retour anticipé (early return) | `get_discount_rate()` pour les non-membres |

---

## 📁 Structure du projet

```
gamezone-checkout/
├── gamezone_checkout.py
└── README.md
```

---

## 🛣️ Améliorations possibles

- Gérer plusieurs produits dans une même commande (boucles et listes)
- Valider les saisies numériques et gérer les erreurs
- Enregistrer les tickets dans un fichier

---

## 👤 Auteur

**Mehdi Berrada** — Développeur web junior

- GitHub : [@berradamehdi](https://github.com/berradamehdi)
- LinkedIn : [mehdiberrada37](https://www.linkedin.com/in/mehdiberrada37/)
- X : [@berradadev](https://x.com/berradadev)
