import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

load_dotenv()


def send_price_alert(product_name: str, old_price: float, new_price: float, url: str):
    sender = os.getenv("EMAIL_SENDER")
    receiver = os.getenv("EMAIL_RECEIVER")
    password = os.getenv("EMAIL_PASSWORD")

    if not sender or not password:
        print("⚠️ Configuração de e-mail incompleta no .env")
        return

    subject = f"🚨 Queda de preço detectada: {product_name}"
    body = f"""
    Preço caiu!

    Produto: {product_name}
    Preço anterior: R$ {old_price:.2f}
    Novo preço: R$ {new_price:.2f}
    Economia: R$ {old_price - new_price:.2f}

    Link: {url}
    """

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()
        print(f"✅ Alerta enviado para {product_name}")
    except Exception as e:
        print(f"❌ Erro ao enviar e-mail: {e}")