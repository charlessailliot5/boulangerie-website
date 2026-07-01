from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ===== Base de données produits (en mémoire pour la démo) =====
PRODUCTS = [
    {"id": 1, "name": "Baguette Tradition", "icon": "🥖", "desc": "Croûte croustillante, mie alvéolée. Notre classique au levain.", "price": "1,20 €", "category": "pains"},
    {"id": 2, "name": "Croissant pur beurre", "icon": "🥐", "desc": "Feuilletage doré, fondant à cœur. Beurre AOP de Charentes.", "price": "1,30 €", "category": "viennoiseries"},
    {"id": 3, "name": "Pain de campagne", "icon": "🍞", "desc": "Farine de seigle et froment, longue fermentation.", "price": "3,50 €", "category": "pains"},
    {"id": 4, "name": "Pain au chocolat", "icon": "🥨", "desc": "Deux barres de chocolat noir dans un feuilletage généreux.", "price": "1,40 €", "category": "viennoiseries"},
    {"id": 5, "name": "Madeleine maison", "icon": "🧁", "desc": "Moelleuse, parfumée à la fleur d'oranger.", "price": "0,90 €", "category": "pâtisseries"},
    {"id": 6, "name": "Tarte aux pommes", "icon": "🥧", "desc": "Pâte sablée, pommes fondantes et caramel maison.", "price": "3,80 €", "category": "pâtisseries"},
    {"id": 7, "name": "Éclair au café", "icon": "🍰", "desc": "Pâte à choux garnie de crème pâtissière au café.", "price": "2,90 €", "category": "pâtisseries"},
    {"id": 8, "name": "Brioche tressée", "icon": "🥯", "desc": "Mie filante, dorée à l'œuf. Idéale pour le petit-déjeuner.", "price": "4,20 €", "category": "viennoiseries"},
    {"id": 9, "name": "Fougasse aux olives", "icon": "🫓", "desc": "Pain plat parfumé à l'huile d'olive et aux herbes.", "price": "3,20 €", "category": "pains"},
]

HORAIRES = {
    "lundi": "Fermé",
    "mardi": "6h30 – 19h30",
    "mercredi": "6h30 – 19h30",
    "jeudi": "6h30 – 19h30",
    "vendredi": "6h30 – 19h30",
    "samedi": "6h30 – 19h30",
    "dimanche": "7h00 – 13h00",
}


# ===== Routes API =====

@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "message": "La Mie Dorée API est opérationnelle 🥖"})


@app.route("/api/products", methods=["GET"])
def get_products():
    category = request.args.get("category")
    products = [p for p in PRODUCTS if not category or p["category"] == category]
    return jsonify({"count": len(products), "products": products})


@app.route("/api/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return jsonify({"error": "Produit introuvable"}), 404
    return jsonify(product)


@app.route("/api/horaires", methods=["GET"])
def get_hours():
    return jsonify({"horaires": [{"jour": k, "ouverture": v} for k, v in HORAIRES.items()]})


@app.route("/api/contact", methods=["POST"])
def post_contact():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message:
        return jsonify({"error": "Tous les champs sont obligatoires (name, email, message)"}), 400

    # En production : envoi d'email / stockage en base
    print(f"[CONTACT] {name} <{email}>: {message}")
    return jsonify({"success": True, "message": f"Merci {name}, votre message a bien été envoyé ! 🥖"})


@app.route("/api/stats", methods=["GET"])
def get_stats():
    return jsonify({
        "experience": "37 ans",
        "produits": len(PRODUCTS),
        "artisanat": "100%",
        "categories": sorted(set(p["category"] for p in PRODUCTS)),
    })


# ===== Lancement =====
if __name__ == "__main__":
    print("🍞 La Mie Dorée API — http://localhost:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)
