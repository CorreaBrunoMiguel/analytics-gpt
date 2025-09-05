# Sprint Zero – Passo a Passo Diretor (PADI GPT\_H)

> Objetivo: ao final, `docker-compose up` sobe **backend** (FastAPI) e **frontend** (React/Vite) com hot-reload; PRs para `dev`/`main` rodam lint+test automáticos; progresso persiste em `user_progress.json` via volume.

---

## ✅ Checkpoint 0 — Pré‑requisitos

1. Confirme versões (qualquer >= sugerido):

```bash
docker --version
docker compose version
python3 --version   # >= 3.11
node -v             # >= 18
npm -v              # ou pnpm -v/yarn -v
git --version
```

2. Estrutura de pastas no repositório raiz:

```
backend/
frontend/
docs/
.github/workflows/   # será criado neste sprint
```

---

## 1) Convenções & READMEs

### 1.1 .editorconfig (raiz)

Crie `.editorconfig` na raiz:

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 2
max_line_length = 100
```

### 1.2 Convenção de commits (Conventional Commits)

Use prefixos: `feat:`, `fix:`, `chore:`, `docs:`, `test:`, `refactor:`, `build:`, `ci:`.

### 1.3 READMEs mínimos

* `README.md` (raiz): visão geral + comandos Docker Compose.
* `backend/README.md`: rodar app e testes.
* `frontend/README.md`: rodar app e testes.

Modelos:

**README.md (raiz)**

````md
# PADI GPT_H – Plataforma Gamificada

## Como rodar (DEV)
```bash
docker compose up --build
````

* Frontend: [http://localhost:3000](http://localhost:3000)
* Backend Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

## Branches

* `main`: produção
* `dev`: integração
* `feature/*`: novas features

## Commits

Conventional Commits (ex.: `feat: adiciona XP no completar continente`).

````

**backend/README.md**
```md
# Backend (FastAPI)

## Dev local (sem Docker)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
````

## Testes & Lint

```bash
pytest -q
black . --check
isort . --check-only
flake8 .
```

````

**frontend/README.md**
```md
# Frontend (React + Vite + Tailwind + shadcn/ui)

## Dev local (sem Docker)
```bash
npm ci
npm run dev
````

## Testes & Lint

```bash
npm run test
npm run lint
```

````

---

## 2) CI/CD — GitHub Actions (lint + testes)

Crie `.github/workflows/ci.yml`:
```yaml
name: CI

on:
  push:
    branches: [main, dev]
  pull_request:
    branches: [main, dev]

jobs:
  backend:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: backend
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
          cache: 'pip'
      - name: Install deps
        run: |
          pip install -r requirements-dev.txt
      - name: Lint (black/isort/flake8)
        run: |
          black . --check
          isort . --check-only
          flake8 .
      - name: Tests
        run: pytest --maxfail=1 --disable-warnings -q

  frontend:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: frontend
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      - name: Install deps
        run: npm ci
      - name: Lint
        run: npm run lint
      - name: Tests
        run: npm run test -- --run
      - name: Build
        run: npm run build
````

**Arquivos de dependências (backend):**
Crie `backend/requirements-dev.txt` (ajuste versões se necessário):

```txt
fastapi
uvicorn[standard]
pydantic
python-dotenv
httpx
pytest
pytest-cov
black
isort
flake8
```

**Scripts (frontend):** no `frontend/package.json` inclua:

```json
{
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview --port 4173",
    "lint": "eslint .",
    "test": "vitest"
  }
}
```

> Observação: garanta que `eslint`, `vitest`, `@vitejs/plugin-react` e `typescript` estão nas devDependencies.

---

## 3) Docker (dev com hot‑reload) + Compose

### 3.1 Backend Dockerfile — `backend/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Dependências do sistema (opcional, minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
  && rm -rf /var/lib/apt/lists/*

COPY requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt

# Código como volume em dev; ainda copiamos para permitir import discovery
COPY . .

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PROGRESS_PATH=/data/user_progress.json

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

### 3.2 Frontend Dockerfile — `frontend/Dockerfile`

```dockerfile
FROM node:20-alpine
WORKDIR /app

COPY package*.json ./
RUN npm ci

# Código será montado como volume em dev
COPY . .

EXPOSE 5173
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "5173"]
```

### 3.3 docker-compose — `docker-compose.yml` (raiz)

```yaml
version: "3.9"
services:
  backend:
    build: ./backend
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    volumes:
      - ./backend:/app
      - progress_data:/data
    environment:
      - PROGRESS_PATH=/data/user_progress.json
    ports:
      - "8000:8000"
    networks:
      - padi-net

  frontend:
    build: ./frontend
    command: npm run dev -- --host 0.0.0.0 --port 5173
    volumes:
      - ./frontend:/app
    ports:
      - "3000:5173"   # Acesse em http://localhost:3000
    depends_on:
      - backend
    networks:
      - padi-net

volumes:
  progress_data:

networks:
  padi-net:
    driver: bridge
```

---

## 4) Backend mínimo (FastAPI) com persistência JSON

Estrutura sugerida:

```
backend/
  app/
    __init__.py
    main.py
    models.py
    storage.py
```

**app/main.py**

```python
from fastapi import FastAPI, HTTPException
from .models import Progress
from .storage import load_progress, save_progress

app = FastAPI(title="PADI GPT_H API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/progress", response_model=Progress)
def get_progress():
    return load_progress()

@app.post("/progress", response_model=Progress)
def post_progress(p: Progress):
    save_progress(p)
    return p
```

**app/models.py**

```python
from pydantic import BaseModel
from typing import Dict, List

class Progress(BaseModel):
    xp: int = 0
    badges: List[str] = []
    unlocked: Dict[str, List[str]] = {}  # galaxia->planetas/continentes
```

**app/storage.py**

```python
import json
import os
from .models import Progress

PATH = os.getenv("PROGRESS_PATH", "./user_progress.json")

_empty = {"xp": 0, "badges": [], "unlocked": {}}

def load_progress() -> Progress:
    if not os.path.exists(PATH):
        return Progress(**_empty)
    with open(PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return Progress(**data)


def save_progress(p: Progress) -> None:
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(p.dict(), f, ensure_ascii=False, indent=2)
```

---

## 5) Frontend mínimo (Vite + React + Tailwind + Fetch API)

Rotas básicas: `/` (dashboard), `/galaxias`, `/planetas/:id`. Componente que exibe `xp` e `badges` puxando de `/progress`.

Exemplo de util:

```ts
// frontend/src/api.ts
export async function getProgress() {
  const res = await fetch("http://localhost:8000/progress");
  if (!res.ok) throw new Error("Falha ao carregar progresso");
  return res.json();
}
```

Componente simples:

```tsx
// frontend/src/components/ProgressBar.tsx
import { useEffect, useState } from 'react';
import { getProgress } from '../api';

export default function ProgressBar(){
  const [xp, setXp] = useState(0);
  const [badges, setBadges] = useState<string[]>([]);
  useEffect(() => { getProgress().then(p => { setXp(p.xp); setBadges(p.badges); }); }, []);
  return (
    <div className="p-4 rounded-2xl shadow">
      <div className="font-semibold">XP: {xp}</div>
      <div className="text-sm opacity-80">Badges: {badges.join(', ') || '—'}</div>
    </div>
  );
}
```

---

## 6) Testes mínimos

**backend/tests/test\_health.py**

```python
from fastapi.testclient import TestClient
from app.main import app

def test_health():
    c = TestClient(app)
    r = c.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
```

**frontend**

* Instale `vitest`, `@testing-library/react`, `@testing-library/jest-dom`.
* Teste inicial que renderiza componente.

---

## 7) Documentação Viva

* Swagger: `/docs` já disponível no FastAPI.
* `docs/SETUP.md`: copie comandos principais (Docker, testes, lint).

Modelo:

````md
# Setup Dev

## Requisitos
- Docker / Docker Compose
- Node 18+, Python 3.11+

## Rodando
```bash
docker compose up --build
````

## Testes

* Backend: `pytest`
* Frontend: `npm run test`

```

---

## ✅ Critérios de conclusão do Sprint Zero
- `docker compose up` → FE em `http://localhost:3000` e BE em `http://localhost:8000/docs`.
- PRs para `dev`/`main` executam CI (lint + testes) e bloqueiam merge se falhar.
- `user_progress.json` persiste no volume `progress_data`.
- Board de tarefas (GitHub Projects) criado, Sprint Zero mapeado.
- READMEs e `docs/SETUP.md` claros para onboarding em 15 min.

```
