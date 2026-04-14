import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import re
from datetime import datetime


def get_headers():
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
        "Referer": "https://www.magazineluiza.com.br/",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "same-origin",
    }


def clean_price(price_text: str) -> float:
    """Limpa o texto do preço e converte para float."""
    if not price_text:
        return 0.0
    # Remove R$, pontos de milhar e deixa só números e vírgula
    cleaned = re.sub(r'[^\d,]', '', price_text)
    cleaned = cleaned.replace(',', '.')
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def scrape_magalu(url: str):
    """Scraper específico para Magazine Luiza (2026)"""
    headers = get_headers()
    try:
        response = requests.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # === Nome do Produto (múltiplos seletores possíveis) ===
        name = None
        name_selectors = [
            'h1[data-testid="product-title"]',
            'h1.product-title',
            'h1.title',
            '[data-testid="heading-product-title"]',
            'h1'
        ]
        for selector in name_selectors:
            tag = soup.select_one(selector)
            if tag and tag.get_text(strip=True):
                name = tag.get_text(strip=True)
                break
        if not name:
            name = soup.title.string.split('|')[0].strip() if soup.title else "Produto Magalu"

        # === Preço (prioridade para preço à vista / principal) ===
        price = 0.0
        price_selectors = [
            '[data-testid="price-value"]',  # preço principal atual
            'span.price__value',  # preço com desconto
            'p.price__value',
            '[data-testid="price-current"]',
            '.price__regular',  # fallback
        ]
        for selector in price_selectors:
            tag = soup.select_one(selector)
            if tag:
                price_text = tag.get_text(strip=True)
                price = clean_price(price_text)
                if price > 0:
                    break

        # Se não encontrou preço principal, tenta preço de lista
        if price == 0:
            list_price_tag = soup.select_one('[data-testid="list-price-value"], .price__list')
            if list_price_tag:
                price = clean_price(list_price_tag.get_text(strip=True))

        # === Disponibilidade / Estoque ===
        availability = "Indisponível"
        avail_selectors = [
            '[data-testid="stock-info"]',
            '[data-testid="availability"]',
            '.stock-status',
            'span:contains("em estoque")',
            'button[data-testid="buy-button"]'  # se o botão de comprar existe
        ]
        for selector in avail_selectors:
            tag = soup.select_one(selector)
            if tag:
                text = tag.get_text(strip=True).lower()
                if any(word in text for word in ["estoque", "disponível", "comprar", "adicionar"]):
                    availability = "Em estoque"
                    break
                elif "indisponível" in text or "esgotado" in text:
                    availability = "Indisponível"
                    break

        # Último fallback: se encontrou botão de comprar
        if availability == "Indisponível":
            buy_button = soup.select_one('button[data-testid="buy-button"], button.buy-button')
            if buy_button and "comprar" in buy_button.get_text(strip=True).lower():
                availability = "Em estoque"

        return name, price, availability

    except requests.exceptions.RequestException as e:
        print(f"❌ Erro de conexão ao acessar Magalu: {e}")
        return "Erro ao acessar página", 0.0, "Indisponível"
    except Exception as e:
        print(f"❌ Erro inesperado no scraper Magalu: {e}")
        return "Erro no parsing", 0.0, "Indisponível"


def get_scraper(url: str):
    """Detecta automaticamente o scraper com base no domínio"""
    domain = urlparse(url).netloc.lower()

    if "magazineluiza.com.br" in domain:
        return scrape_magalu
    elif "books.toscrape.com" in domain:
        return scrape_books_toscrape
    else:
        return scrape_generic  # fallback genérico


# === Scraper antigo mantido para compatibilidade ===
def scrape_books_toscrape(url: str):
    headers = get_headers()
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    name = soup.find("h1").get_text(strip=True) if soup.find("h1") else "Nome não encontrado"
    price_text = soup.find("p", class_="price_color")
    price = float(price_text.get_text(strip=True).replace("£", "").strip()) if price_text else 0.0
    availability_tag = soup.find("p", class_="instock availability")
    availability = availability_tag.get_text(strip=True) if availability_tag else "Indisponível"

    return name, price, availability


def scrape_generic(url: str):
    headers = get_headers()
    response = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(response.text, "html.parser")
    name = soup.title.string.strip() if soup.title else "Produto sem título"
    return name, 0.0, "Verifique manualmente"


def scrape_product(url: str):
    """Função principal chamada pelo sistema"""
    scraper = get_scraper(url)
    name, price, availability = scraper(url)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {name[:60]}... → R$ {price:.2f} | {availability}")
    return name, price, availability