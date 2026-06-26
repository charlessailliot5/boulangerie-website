# 🥖 La Mie Dorée — Site web de boulangerie

Site vitrine de démonstration pour une boulangerie artisanale fictive, **La Mie Dorée**.

## ✨ Aperçu

Un site web statique moderne, responsive et animé, présentant :

- **Hero** plein écran avec dégradé chaleureux
- **Bandeau de valeurs** (farines locales, four à bois, frais chaque jour…)
- **Catalogue produits** dynamique (pains, viennoiseries, pâtisseries) injecté en JavaScript
- **Section À propos** avec statistiques animées
- **Horaires d'ouverture**
- **Formulaire de contact** fonctionnel (simulation côté client)
- **Menu mobile** responsive et animations au scroll

## 🛠️ Stack

- HTML5 sémantique
- CSS3 (variables, grid, flexbox, animations) — aucun framework
- JavaScript vanilla (pas de dépendance)
- Polices Google Fonts : *Playfair Display* + *Poppins*

## 🚀 Lancer en local

Aucune installation nécessaire. Ouvrez simplement `index.html` dans un navigateur, ou servez le dossier :

```bash
# Avec Python
python3 -m http.server 8000
# puis ouvrez http://localhost:8000
```

## 🌐 Déploiement (GitHub Pages)

1. Allez dans **Settings → Pages** du dépôt
2. Source : branche `main`, dossier `/ (root)`
3. Le site sera publié sur `https://charlessailliot5.github.io/boulangerie-website/`

## 📁 Structure

```
boulangerie-website/
├── index.html       # Page principale
├── css/
│   └── style.css    # Styles
├── js/
│   └── main.js      # Interactions + données produits
└── images/          # (réservé pour de vraies photos)
```

## 📝 Personnalisation

- **Produits** : éditez le tableau `products` dans `js/main.js`
- **Couleurs** : variables CSS en haut de `css/style.css` (`:root`)
- **Coordonnées / horaires** : directement dans `index.html`

---

*Projet de démonstration — généré avec Hermes Agent.*
