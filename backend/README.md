# 🍞 Backend — La Mie Dorée

API REST pour le site vitrine de la boulangerie **La Mie Dorée**.

## 🚀 Lancer l'API

```bash
# Installer les dépendances
cd backend
pip install -r requirements.txt

# Lancer le serveur (dev)
python app.py

# Production (gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

L'API tourne sur `http://localhost:5000`.

## 📡 Endpoints

| Méthode | Route | Description |
|---------|-------|-------------|
| `GET` | `/api/health` | État de l'API |
| `GET` | `/api/products` | Tous les produits (filtre `?category=pains`) |
| `GET` | `/api/products/:id` | Un produit par ID |
| `GET` | `/api/horaires` | Horaires d'ouverture |
| `GET` | `/api/stats` | Chiffres clés |
| `POST` | `/api/contact` | Envoi formulaire contact `{name, email, message}` |

## 🔌 Intégration frontend

Le `js/main.js` côté frontend détecte l'API automatiquement quand elle est disponible :

```js
// Configurez l'URL de l'API dans index.html ou via variable d'env
const API_URL = window.API_URL || 'http://localhost:5000';
```

## ⚙️ Prochaines étapes

- [ ] Base de données (SQLite/PostgreSQL)
- [ ] Authentification admin
- [ ] Gestion des commandes
- [ ] Envoi d'emails (formulaire de contact)
- [ ] Upload d'images produits
- [ ] Déploiement (Railway, Render, Fly.io)
