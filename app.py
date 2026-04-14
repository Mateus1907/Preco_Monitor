from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, Product, PriceHistory
from scraper import scrape_product
from scheduler import start_scheduler
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

scheduler = start_scheduler(app)


@app.route("/")
def index():
    products = Product.query.all()
    return render_template("index.html", products=products)


@app.route("/add", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        url = request.form.get("url")
        if not url:
            return "URL é obrigatória", 400

        try:
            name, price, availability = scrape_product(url)
            product = Product(url=url, name=name, last_price=price)
            db.session.add(product)
            db.session.commit()

            # Histórico inicial
            history = PriceHistory(product_id=product.id, price=price, availability=availability)
            db.session.add(history)
            db.session.commit()

            return redirect(url_for("index"))
        except Exception as e:
            return f"Erro ao adicionar produto: {e}", 500

    return render_template("add.html")


@app.route("/history/<int:product_id>")
def history(product_id):
    product = Product.query.get_or_404(product_id)
    history = PriceHistory.query.filter_by(product_id=product_id).order_by(PriceHistory.scraped_at).all()

    dates = [h.scraped_at.strftime("%d/%m %H:%M") for h in history]
    prices = [h.price for h in history]

    return render_template("history.html", product=product, dates=dates, prices=prices)


@app.route("/scrape-all")
def scrape_all_manual():
    from scheduler import scrape_all_products
    scrape_all_products()
    return redirect(url_for("index"))


if __name__ == "__main__":
    print("🚀 PreçoMonitor iniciado!")
    app.run(debug=True, use_reloader=False)