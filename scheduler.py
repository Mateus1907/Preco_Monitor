from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from datetime import datetime
from models import db, Product, PriceHistory
from scraper import scrape_product
from alerts import send_price_alert
import os
from dotenv import load_dotenv

load_dotenv()

scheduler = BackgroundScheduler()


def scrape_all_products():
    print(f"🔄 Iniciando scraping em {datetime.now()}")
    products = Product.query.all()
    for product in products:
        try:
            name, price, availability = scrape_product(product.url)

            # Salvar histórico
            history = PriceHistory(
                product_id=product.id,
                price=price,
                availability=availability
            )
            db.session.add(history)

            # Verificar alteração de preço
            if product.last_price > 0 and price < product.last_price * 0.95:  # queda de 5% ou mais
                send_price_alert(product.name, product.last_price, price, product.url)

            # Atualizar último preço
            product.name = name
            product.last_price = price
            db.session.commit()

            print(f"✅ {name} → R$ {price:.2f}")
        except Exception as e:
            print(f"❌ Erro ao scrapear {product.url}: {e}")


def start_scheduler(app):
    interval = int(os.getenv("SCRAPE_INTERVAL_MINUTES", 60))
    scheduler.add_job(
        func=scrape_all_products,
        trigger=IntervalTrigger(minutes=interval),
        id="price_scraper",
        replace_existing=True
    )
    scheduler.start()
    print(f"⏰ Scheduler iniciado (a cada {interval} minutos)")
    return scheduler