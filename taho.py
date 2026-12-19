
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)
app.secret_key = "shopping-secret-key"

products = [
    {"id": 1, "name": "iPhone 15", "price": 750, "category": "Electronics", "emoji": "📱"},
    {"id": 2, "name": "Laptop", "price": 1200, "category": "Electronics", "emoji": "💻"},
    {"id": 3, "name": "Headphones", "price": 45, "category": "Electronics", "emoji": "🎧"},
    {"id": 4, "name": "Running Shoes", "price": 65, "category": "Fashion", "emoji": "👟"},
    {"id": 5, "name": "ass", "price": 90, "category": "Fashion", "emoji": "⌚"},
    {"id": 6, "name": "dick", "price": 35, "category": "Fashion", "emoji": "🎒"},
]

cart = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>TAHO MARKET</title>
    <style>
        body {
            margin: 0;
            font-family: Arial;
            background: #f4f6f9;
        }
        header {
            background: #172554;
            color: white;
            padding: 22px;
            text-align: center;
        }
        .search {
            text-align: center;
            padding: 25px;
        }
        input {
            padding: 12px;
            width: 250px;
            border: 1px solid #ccc;
            border-radius: 8px;
        }
        button {
            padding: 12px 18px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
        .products {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 25px;
        }
        .card {
            background: white;
            padding: 20px;
            text-align: center;
            border-radius: 12px;
            box-shadow: 0 3px 10px #ddd;
        }
        .emoji {
            font-size: 65px;
        }
        .price {
            color: #16a34a;
            font-weight: bold;
        }
        a {
            text-decoration: none;
        }
        .cart {
            background: white;
            margin: 25px;
            padding: 20px;
            border-radius: 12px;
        }
    </style>
</head>
<body>

<header>
    <h1>🛒 TAHO MARKET</h1>
    <p>Your Online Shopping Destination</p>
    <a href="/cart" style="color:white">🛍️ Shopping Cart ({{ count }})</a>
</header>

<div class="search">
    <form action="/" method="GET">
        <input name="search" placeholder="Search products...">
        <button type="submit">Search</button>
    </form>
</div>

<h2 style="text-align:center">Explore Our Products</h2>

<div class="products">
{% for product in products %}
    <div class="card">
        <div class="emoji">{{ product.emoji }}</div>
        <h3>{{ product.name }}</h3>
        <p>{{ product.category }}</p>
        <p class="price">${{ product.price }}</p>
        <a href="/add/{{ product.id }}">
            <button>Add to Cart</button>
        </a>
    </div>
{% endfor %}
</div>

</body>
</html>
"""

CART_HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Shopping Cart</title>
</head>
<body style="font-family:Arial;background:#f4f6f9;padding:30px">
<h1>🛒 Your Shopping Cart</h1>

{% for item in cart %}
<div style="background:white;padding:15px;margin:10px;border-radius:10px">
    <h3>{{ item.name }}</h3>
    <p>${{ item.price }}</p>
</div>
{% else %}
<p>Your cart is empty!</p>
{% endfor %}

<h2>Total: ${{ total }}</h2>
<a href="/">Continue Shopping</a>
</body>
</html>
"""

@app.route("/")
def home():
    search = request.args.get("search", "").lower()

    filtered = [
        p for p in products
        if search in p["name"].lower()
    ]

    return render_template_string(
        HTML,
        products=filtered,
        count=len(cart)
    )

@app.route("/add/<int:product_id>")
def add_to_cart(product_id):
    for product in products:
        if product["id"] == product_id:
            cart.append(product)
            break

    return redirect(url_for("home"))

@app.route("/cart")
def show_cart():
    total = sum(item["price"] for item in cart)

    return render_template_string(
        CART_HTML,
        cart=cart,
        total=total
    )

if __name__ == "__main__":
    app.run(debug=True)
