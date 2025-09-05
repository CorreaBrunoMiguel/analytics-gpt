# 🚀 Roadmap Executivo de Desenvolvimento – PADI com GPT Humanizado

## 🎯 Missão Principal

Construir a **infraestrutura fullstack completa** da plataforma gamificada, com
hierarquia **Galáxias → Planetas → Continentes → Satélites**, sistema de
progresso, XP, badges, autenticação e interface de navegação.  
👉 Meta: Aplicação funcional, sem conteúdos pedagógicos, mas **pronta para
receber módulos de ensino**.

---

## 🏗️ Estrutura de Desenvolvimento

### 1. **Planejamento Inicial – Sprint Zero**

**Objetivo:** preparar ambiente de desenvolvimento, repositórios e práticas.

- Configuração de **repositórios Git**:
  - `backend/` (Python + FastAPI)
  - `frontend/` (React SPA + Tailwind + shadcn/ui)
  - `docs/` (documentação viva)
- Configuração de **CI/CD inicial**:
  - Testes automatizados (pytest no backend, jest no frontend)
  - Lint/formatter (black, flake8, eslint, prettier)
- Definição de **workflow Git**:
  - Branches: `main` (prod), `dev` (integração), `feature/*` (funcionalidades)
- Setup de **tracking de tarefas**:
  - GitHub Projects ou Trello
  - Cada galáxia = épico
  - Cada planeta = tarefa
  - Continentes/satélites = subtarefas
- Ambiente de dev local:
  - Docker com containers separados para backend e frontend
  - Volume para persistência de `user_progress.json`

📌 **Entregável:** projeto organizado, containers configurados, repositórios
prontos.

---

### 2. **MVP – Núcleo Funcional**

**Objetivo:** primeiro fluxo jogável completo (um planeta com continentes e XP).

- Backend:
  - Autenticação básica (login/cadastro)
  - CRUD de progresso (salvo em JSON)
  - Serviços: XP, badges, desbloqueios
  - Endpoints: `/auth`, `/progress`, `/modules`
- Frontend:
  - Login/register
  - Dashboard de galáxia atual
  - Exibição de planetas desbloqueados
  - Tela de continentes → botão “Completar”
  - Barra de progresso (XP + badges)
- Gamificação:
  - Ganho de XP ao completar continentes
  - Badges básicas (iniciais)
  - Checkpoints automáticos

📌 **Entregável:** jogador pode **entrar na aplicação, logar, navegar até um
planeta, completar continentes, ganhar XP/badges e ver progresso salvo**.

---

### 3. **Desenvolvimento Iterativo por Sprints**

Adotaremos ciclos curtos (1–2 semanas), cada um entregando parte funcional:

#### Sprint 1 – Backend Foundation

- Estrutura FastAPI com rotas modulares
- Modelo de progresso (JSON + schemas Pydantic)
- Autenticação com JWT
- Testes unitários iniciais

📌 **Entregável:** API rodando, login/cadastro funcionando, progresso gravado.

---

#### Sprint 2 – Frontend Foundation

- Estrutura React SPA (Vite + Tailwind + shadcn/ui)
- Rotas: Login, Dashboard, Galáxias, Planetas, Continentes
- Integração inicial com API backend

📌 **Entregável:** usuário consegue logar e visualizar galáxias/planetas
mockados.

---

#### Sprint 3 – Progresso & Gamificação

- Backend: serviços XP, badges, desbloqueios por hierarquia
- Frontend: barra de XP, badges exibidas no dashboard
- Atualização em tempo real ao completar continente

📌 **Entregável:** fluxo jogável com XP e badges.

---

#### Sprint 4 – Satélites e Hierarquia Avançada

- Backend: suportar satélites como extras opcionais
- Frontend: visualização de satélites extras
- Progresso diferenciado (XP bônus, badges especiais)

📌 **Entregável:** hierarquia completa implementada.

---

#### Sprint 5 – Testes e UX Refinement

- Melhorar responsividade e UI
- Testes integrados frontend+backend
- Documentação viva atualizada (Swagger + Storybook)
- Preparação de deploy (Heroku, Vercel, ou Docker Compose local)

📌 **Entregável:** plataforma funcional, testada e com deploy inicial.

---

### 4. **QA e Deploy Inicial**

- Deploy de backend (FastAPI)
- Deploy de frontend (Vercel/Netlify)
- CI/CD com testes antes de merge em `main`
- Documentação viva (Swagger + Readme)

📌 **Entregável:** primeira versão pública da aplicação.

---

### 5. **Expansão Pós-MVP**

- Melhorias de UX (animações, feedback instantâneo, gamificação avançada)
- Adição de leaderboards, conquistas especiais
- Integração com banco de dados real (Postgres)
- Preparação para conteúdos pedagógicos

---

## 📊 Roadmap Visual (Etapas Reais)

```txt
Sprint Zero  → Infraestrutura + Setup
Sprint 1     → Backend foundation (API, auth, progresso)
Sprint 2     → Frontend foundation (SPA, rotas, integração API)
Sprint 3     → Progresso e gamificação (XP, badges, checkpoints)
Sprint 4     → Satélites e hierarquia avançada
Sprint 5     → Testes integrados + UX + Deploy inicial
Expansão     → Conteúdos pedagógicos + features avançadas
```

---

## ✅ Resultado Esperado

Ao final deste ciclo, teremos:

- Backend robusto (FastAPI, modular, testado, com progresso salvo)
- Frontend React SPA, navegável e integrado ao backend
- Sistema de XP, badges, desbloqueio de galáxias/planetas/continentes/satélites
- Estrutura modular pronta para inserir **conteúdo pedagógico** no futuro
- Aplicação funcional com deploy inicial, apta a receber usuários
