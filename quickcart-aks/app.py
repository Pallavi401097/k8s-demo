import os, socket
from flask import Flask, render_template_string, jsonify, abort

app = Flask(__name__)

# ---------- Settings (developers change these for a release) ----------
VERSION   = os.getenv("APP_VERSION", "1.0")
HEADLINE  = "Festival Sale is live! 🎉"

# ---------- Product catalog: one entry = one page (/mobiles, /tablets, ...) ----------
CATALOG = {
    "mobiles": {
        "title": "Mobiles", "icon": "📱",
        "products": [
            {"name": "Galaxy Nova 5G",   "detail": "8 GB · 128 GB", "price": 18999},
            {"name": "Pixel Lite",       "detail": "8 GB · 256 GB", "price": 32999},
            {"name": "Redmi Spark",      "detail": "6 GB · 128 GB", "price": 11499},
            {"name": "iPhone Mini SE",   "detail": "128 GB",        "price": 49900},
        ],
    },
    "tablets": {
        "title": "Tablets", "icon": "📲",
        "products": [
            {"name": "iPad Air 11",      "detail": "Wi-Fi · 128 GB",  "price": 59900},
            {"name": "Galaxy Tab S9 FE", "detail": "Wi-Fi · 128 GB",  "price": 36999},
            {"name": "Lenovo Tab M11",   "detail": "LTE · 128 GB",    "price": 17999},
            {"name": "Redmi Pad Pro",    "detail": "Wi-Fi · 256 GB",  "price": 24999},
        ],
    },
    "laptops": {
        "title": "Laptops", "icon": "💻",
        "products": [
            {"name": "ThinkBook 14",     "detail": "i5 · 16 GB · 512 GB", "price": 58990},
            {"name": "MacBook Air M3",   "detail": "8 GB · 256 GB",       "price": 99900},
            {"name": "Vivobook 15",      "detail": "Ryzen 5 · 16 GB",     "price": 46990},
            {"name": "Inspiron 14",      "detail": "i3 · 8 GB · 512 GB",  "price": 38990},
        ],
    },
    "accessories": {
        "title": "Accessories", "icon": "🎧",
        "products": [
            {"name": "Wireless Earbuds", "detail": "40 hr battery",  "price": 1999},
            {"name": "Power Bank",       "detail": "20000 mAh",      "price": 1499},
            {"name": "Smart Watch",      "detail": "AMOLED display", "price": 3499},
            {"name": "65W Fast Charger", "detail": "USB-C",          "price": 1299},
        ],
    },
}

# ---------- One HTML template for all pages ----------
PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{ title }} · QuickCart</title>
  <style>
    body   { margin:0; font-family: system-ui, Segoe UI, sans-serif; background:#f4f6fb; color:#222; }
    a      { color:inherit; text-decoration:none; }
    header { display:flex; flex-wrap:wrap; gap:12px; justify-content:space-between; align-items:center;
             padding:14px 24px; background:#1f3a93; color:#fff; }
    .brand { font-size:22px; font-weight:700; }
    nav a  { margin:0 6px; padding:6px 10px; border-radius:8px; }
    nav a:hover, nav a.active { background:rgba(255,255,255,.2); }
    .badge { background:#fff; color:#1f3a93; padding:4px 12px; border-radius:999px; font-weight:600; }
    main   { max-width:1000px; margin:24px auto; padding:0 16px; }
    .hero  { background:#fff; border-radius:12px; padding:24px; margin-bottom:24px;
             box-shadow:0 2px 8px rgba(0,0,0,.06); }
    .hero h2 { margin:0 0 6px; }
    .crumb { color:#666; font-size:14px; }
    .grid  { display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:16px; }
    .card  { display:block; background:#fff; border-radius:12px; padding:20px; text-align:center;
             box-shadow:0 2px 8px rgba(0,0,0,.08); }
    .tile:hover { transform:translateY(-2px); box-shadow:0 6px 16px rgba(0,0,0,.12); }
    .icon  { font-size:42px; }
    .pack  { color:#777; font-size:14px; }
    .price { font-size:20px; font-weight:700; color:#1f3a93; margin:8px 0; }
    button { background:#1f3a93; color:#fff; border:0; padding:8px 16px; border-radius:8px; cursor:pointer; }
    footer { text-align:center; color:#777; padding:24px; font-size:14px; }
  </style>
</head>
<body>
  <header>
    <a class="brand" href="/">🛒 QuickCart</a>
    <nav>
      <a href="/" class="{{ 'active' if active == 'home' else '' }}">Home</a>
      {% for key, c in catalog.items() %}
        <a href="/{{ key }}" class="{{ 'active' if active == key else '' }}">{{ c.icon }} {{ c.title }}</a>
      {% endfor %}
    </nav>
    <span class="badge">v{{ version }}</span>
  </header>

  <main>
  {% if page == "home" %}
    <section class="hero">
      <h2>{{ headline }}</h2>
      <p>Mobiles, tablets, laptops and accessories — delivered tomorrow, free.</p>
    </section>
    <h3>Shop by category</h3>
    <div class="grid">
      {% for key, c in catalog.items() %}
        <a class="card tile" href="/{{ key }}">
          <div class="icon">{{ c.icon }}</div>
          <h3>{{ c.title }}</h3>
          <div class="pack">{{ c.products|length }} products</div>
        </a>
      {% endfor %}
    </div>

  {% elif page == "category" %}
    <p class="crumb"><a href="/">Home</a> / {{ category.title }}</p>
    <h2>{{ category.icon }} {{ category.title }}</h2>
    <div class="grid">
      {% for p in category.products %}
        <div class="card">
          <h3>{{ p.name }}</h3>
          <div class="pack">{{ p.detail }}</div>
          <div class="price">₹{{ "{:,}".format(p.price) }}</div>
          <button>Add to cart</button>
        </div>
      {% endfor %}
    </div>

  {% else %}
    <section class="hero">
      <h2>404 — Page not found 😕</h2>
      <p>This page doesn't exist. Pick a category from the menu above.</p>
    </section>
  {% endif %}
  </main>

  <footer>Served by pod <b>{{ host }}</b> · QuickCart v{{ version }}</footer>
</body>
</html>
"""


def render(page, title, active="", category=None):
    return render_template_string(
        PAGE, page=page, title=title, active=active, category=category,
        catalog=CATALOG, headline=HEADLINE, version=VERSION,
        host=socket.gethostname(),
    )


# ---------- Web pages ----------
@app.get("/")
def home():
    return render("home", "Home", active="home")


@app.get("/<category>")
def category_page(category):
    if category not in CATALOG:
        abort(404)
    c = CATALOG[category]
    return render("category", c["title"], active=category, category=c)


@app.errorhandler(404)
def not_found(error):
    return render("notfound", "Not found"), 404


# ---------- JSON API (used later by other services / testing) ----------
@app.get("/api/products")
def api_all_products():
    return jsonify({key: c["products"] for key, c in CATALOG.items()})


@app.get("/api/products/<category>")
def api_category_products(category):
    if category not in CATALOG:
        return jsonify({"error": f"unknown category '{category}'"}), 404
    return jsonify(CATALOG[category]["products"])


# ---------- Health check (CI tests + Kubernetes probes) ----------
@app.get("/health")
def health():
    return {"status": "healthy", "version": VERSION}
