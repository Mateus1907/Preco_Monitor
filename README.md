# 💰 PreçoMonitor

**Monitoramento automatizado e inteligente de preços** em sites de e-commerce.

Um sistema completo em Python que rastreia variações de preço, registra histórico e envia alertas quando o preço cai.

---

## ✨ Funcionalidades

- **Web Scraping** periódico de produtos
- Suporte oficial a **Magazine Luiza** (atualizado 2026)
- Cadastro simples via URL
- Histórico completo de preços com **gráficos interativos**
- **Alertas por e-mail** automáticos quando o preço cair
- Agendamento automático de coletas (APScheduler)
- Dashboard web moderno e responsivo
- Estrutura preparada para adicionar novos sites (Amazon, Americanas, etc.)
- Banco de dados SQLite (fácil de migrar)

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Flask** – Framework web
- **SQLAlchemy** – ORM
- **BeautifulSoup4** + Requests – Web Scraping
- **APScheduler** – Agendamento de tarefas
- **Chart.js** – Gráficos interativos
- **Bootstrap 5** + CSS customizado – Interface moderna
- **dotenv** – Gerenciamento de variáveis de ambiente

---

## 🚀 Como Rodar o Projeto

### 1. Clone o repositório

```bash
git clone https://github.com/seuusuario/precomonitor.git
cd precomonitor
2. Crie e ative o ambiente virtual (recomendado)
Bashpython -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
3. Instale as dependências
Bashpip install -r requirements.txt
4. Configure as variáveis de ambiente
Copie o arquivo de exemplo:
Bashcp .env.example .env
Edite o arquivo .env com suas informações:
envEMAIL_SENDER=seuemail@gmail.com
EMAIL_PASSWORD=sua-senha-de-app-do-gmail
EMAIL_RECEIVER=seuemail@gmail.com
SCRAPE_INTERVAL_MINUTES=60
Importante: Para Gmail, use uma Senha de Aplicativo (App Password).
5. Execute o sistema
Bashpython app.py
Acesse no navegador: http://127.0.0.1:5000

📋 Como Usar

Clique em "Novo Produto"
Cole a URL do produto (ex: Magazine Luiza)
O sistema fará o primeiro scraping automaticamente
Aguarde o scheduler ou clique em "Atualizar Agora"
Acesse o Histórico de cada produto para ver o gráfico de evolução de preço


🛒 Sites Suportados

























SiteStatusObservaçãoMagazine Luiza✅ FuncionalScraper principalBooksToScrape (teste)✅ FuncionalUsado para testesAmazon Brasil🔄 Em brevePode ser adicionado

📁 Estrutura do Projeto
textPreçoMonitor/
├── app.py                 # Aplicação Flask principal
├── models.py              # Modelos do banco de dados
├── scraper.py             # Scrapers por site (Magazine Luiza incluso)
├── scheduler.py           # Agendamento automático
├── alerts.py              # Envio de e-mails
├── templates/             # Arquivos HTML
├── static/                # CSS e assets
├── .env.example
├── requirements.txt
└── database.db            # Banco de dados (gerado automaticamente)

⚙️ Configurações Importantes

SCRAPE_INTERVAL_MINUTES: Intervalo entre coletas (padrão: 60 minutos)
Recomendado não deixar abaixo de 30 minutos para evitar bloqueios


🔮 Próximos Passos / Melhorias Futuras

 Suporte a Amazon Brasil
 Integração com Telegram / WhatsApp
 Scraper com Playwright (para sites mais dinâmicos)
 Autenticação de usuários
 Exportação de relatório em PDF/Excel
 Deploy em servidor (Railway, Render, etc.)


📄 Licença
Este projeto é open-source e está sob a licença MIT.

👨‍💻 Desenvolvido por
Mateus Henrique Rodrigues
Desenvolvedor Full Stack & Mobile
Santa Isabel - SP, Brasil
