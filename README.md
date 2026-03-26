# Controle Financeiro Pessoal

**Controle financeiro premium** para registrar receitas, despesas, contas a pagar e valores a receber com **visao clara**, **insights reais** e **dashboard estrategico**. 💚

## ✨ Visao Geral
Este sistema foi pensado para quem quer **tomar decisoes financeiras com base em dados**, e nao apenas registrar gastos. Aqui voce acompanha o que entra, o que sai e o que esta comprometendo seu mes.

## 🧭 Como o Sistema Funciona
- **Cadastre receitas, despesas, contas a pagar e a receber**.
- **Classifique por categoria** e defina se e fixa ou esporadica.
- **Acompanhe o saldo disponivel, metas e alertas** em tempo real.
- **Veja a evolucao financeira** e o ranking de categorias que mais consomem seu orcamento.

## 🧩 Modulos Principais
- **Dashboard**: KPIs, grafico de evolucao, donut por categoria, metas e alertas.
- **Transacoes**: cadastro completo com filtros por periodo, status e tipo.
- **Analises**: leitura de saude financeira, ranking de gastos e insights automaticos.
- **Calendario**: vencimentos e recebimentos organizados por data.
- **Ajustes**: categorias e metas financeiras configuraveis.

## 📸 Screenshots
**Login**
![Login](docs/login.png)

**Dashboard - Overview**
![Dashboard Overview](docs/dashboard-overview.png)

**Dashboard - Insights**
![Dashboard Insights](docs/dashboard-insights.png)

**Transacoes**
![Transacoes](docs/transactions.png)

**Analises**
![Analises](docs/analytics.png)

**Calendario**
![Calendario](docs/calendar.png)

**Ajustes**
![Ajustes](docs/settings.png)

## 🔐 Login e Credenciais
- Para exigir login: `VITE_AUTH_REQUIRED=true` (frontend) e `AUTH_REQUIRED=true` (backend).
- **Credenciais demo** (ambiente local): `caramelo@123.com` / `1234`.
- Em `ENV=local`, o usuario demo e criado automaticamente na primeira tentativa.

## 🚀 Como Rodar
### Backend
1. `cd backend`
2. `python -m venv .venv`
3. `./.venv/Scripts/activate` (Windows) ou `source .venv/bin/activate`
4. `pip install -r requirements.txt`
5. `python -m uvicorn app.main:app --reload --port 8000`

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

## 🛠️ Stack
- **Backend**: Python, FastAPI, SQLAlchemy, Alembic, JWT
- **Frontend**: Vue 3, Vite, Tailwind, ECharts, Motion

## 🧪 Testes
- `cd backend`
- `pip install -r requirements-dev.txt`
- `pytest`

---

Feito com foco em **qualidade**, **clareza** e **experiencia premium**. 🚀
