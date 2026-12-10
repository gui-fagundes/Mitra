# Mitra

Plataforma web de intermediação de serviços locais com **ranqueamento orgânico por reputação**.
A ordem dos prestadores na busca depende da reputação construída na própria plataforma, sem
posições pagas, e cada avaliação só é liberada depois de uma contratação registrada no chat e
confirmada pelos dois lados.

Trabalho de Conclusão de Curso do curso de Tecnologia em Análise e Desenvolvimento de Sistemas
do IFRS, Campus Rio Grande. Autor: Guilherme Lemos Fagundes. Orientador: Prof. Me. Vinicius
Fritzen Machado. Piloto previsto em Rio Grande, RS.

## Funcionalidades

- **Conta:** cadastro como cliente, prestador ou ambos, com confirmação de e-mail; entrada e
  saída; recuperação de senha por e-mail; edição dos dados e da foto.
- **Vitrine do prestador:** até três serviços, faixa de preço, descrição, portfólio com até dez
  imagens e validação de CNPJ na BrasilAPI (selo no perfil).
- **Busca pública:** sem cadastro, por termo, categoria, cidade, nota, preço e CNPJ, com
  ordenação orgânica (nota média, volume de avaliações e atividade recente).
- **Chat e contratação:** conversa entre cliente e prestador; proposta com serviço, local, data
  e valor; aceite das duas partes; conclusão confirmada pelos dois, com o valor final. Cada passo
  gera um evento na conversa.
- **Avaliação:** só o cliente avalia, uma vez por contratação concluída, em até 30 dias e sem
  edição; o prestador pode responder uma vez.
- **Avisos por e-mail:** novo contato, mensagens, proposta, conclusão e avaliação, em HTML, com
  controle de excesso e opção de desligar.
- **LGPD e registros:** aceite dos termos, exportação dos próprios dados, auditoria de ações
  sensíveis e log de erros, com prazos de guarda.

## Stack

| Camada | Tecnologias |
|---|---|
| Backend | Python 3.13, FastAPI, Pydantic, SQLAlchemy 2, Alembic, psycopg 3, bcrypt, python-jose (JWT), aiosmtplib, httpx |
| Banco de dados | PostgreSQL 17 |
| Frontend | Vue 3 (`<script setup>`) com TypeScript, Vite, Pinia, Vue Router, Tailwind CSS 4, axios |
| Qualidade | pytest e pytest-cov, Ruff, pre-commit, vue-tsc |
| Gerenciadores | uv (Python) e npm |
| Infraestrutura | Docker Compose, Caddy (HTTPS), GitHub Actions, DigitalOcean |

## Estrutura

```
Mitra/
├── backend/
│   ├── app/
│   │   ├── config/        # banco, dependências (sessão, usuário logado), constantes
│   │   ├── middlewares/   # id da requisição, sessão deslizante, tratamento de erros
│   │   ├── models/        # <entidade>_model.py (SQLAlchemy)
│   │   ├── schemas/       # <entidade>_schema.py (Pydantic)
│   │   ├── services/      # <entidade>_services.py (regras de negócio)
│   │   ├── routes/        # <entidade>_routes.py (endpoints)
│   │   ├── utils/         # e-mail, arquivos, CNPJ, datas, segurança
│   │   └── cli.py         # comandos `uv run ...`
│   ├── migrations/        # Alembic
│   ├── tests/             # pytest
│   └── main.py
├── frontend/
│   └── src/
│       ├── api/           # chamadas à API, tipadas
│       ├── components/    # componentes reutilizáveis
│       ├── stores/        # Pinia
│       ├── utils/         # formatadores
│       ├── views/         # telas
│       ├── router.ts
│       └── style.css      # design system (tokens do Tailwind)
├── deploy/                # Docker Compose, Caddy e scripts do servidor
└── .github/workflows/     # CI e deploy automático
```

O backend é organizado por agregado de domínio: cada um tem model, schema, service e route lado
a lado. As rotas só recebem a requisição e devolvem a resposta; as regras ficam nos services.
Os nomes do código (tabelas, colunas, funções, rotas e campos JSON) estão em português.

## Como rodar localmente

Pré-requisitos: Python 3.13+ com [uv](https://docs.astral.sh/uv/), Node.js 22+ com npm e um
PostgreSQL acessível com **dois bancos**, um para a aplicação e outro para os testes.

### Backend

```bash
cd backend
cp .env.example .env   # preencha as variáveis (ver abaixo)
uv sync
uv run dev             # aplica as migrações e sobe a API em http://127.0.0.1:8000
```

A documentação interativa da API fica em `http://127.0.0.1:8000/docs`.

| Comando | O que faz |
|---|---|
| `uv run dev` | Migra o banco e sobe a API com recarga automática |
| `uv run producao` | Migra o banco e sobe a API com vários workers |
| `uv run migrar` | Aplica as migrações (`alembic upgrade head`) |
| `uv run reverter` | Desfaz a última migração |
| `uv run criar-migracao "descrição"` | Gera uma migração a partir dos models (revise o arquivo gerado) |
| `uv run testar` | Roda os testes |
| `uv run cobertura` | Roda os testes com cobertura (resumo no terminal e `htmlcov/index.html`) |
| `uv run verificar` | Verifica estilo com o Ruff |
| `uv run formatar` | Formata o código com o Ruff |
| `uv run expurgar-registros` | Apaga auditoria com mais de 365 dias e erros com mais de 90 |

O banco é sempre criado e alterado pelas migrações do Alembic, que também inserem os dados
iniciais (cidades, categorias e serviços).

### Frontend

```bash
cd frontend
npm install
npm run dev            # http://localhost:5173
```

O Vite repassa `/api/*` para a API em `127.0.0.1:8000`, então não há problema de CORS em
desenvolvimento. `npm run build` verifica os tipos e gera a versão de produção.

### Git hooks

Uma vez, depois de clonar:

```bash
cd backend && uv run pre-commit install
```

Cada commit passa a rodar o Ruff e verificações de higiene dos arquivos (finais de linha LF,
espaços sobrando, arquivos grandes).

## Variáveis de ambiente (backend)

Ficam em `backend/.env`, que não é versionado. O modelo é o [`.env.example`](backend/.env.example).

| Variável | Obrigatória | O que é |
|---|---|---|
| `DATABASE_URL` | sim | PostgreSQL da aplicação |
| `TEST_DATABASE_URL` | para testes | Banco separado, recriado pelas migrações a cada execução |
| `TOKEN_SECRET_KEY` | sim | Chave de assinatura do JWT |
| `TOKEN_ALGORITHM` | sim | Ex.: `HS256` |
| `ENCRYPTION_KEY` | sim | Chave Fernet (gerar com o comando no `.env.example`) |
| `ENV` | não | `development` ou `production` (liga o cookie `Secure`) |
| `CORS_ORIGINS` | não | Origens permitidas, separadas por vírgula |
| `FRONTEND_URL` | não | Endereço usado nos links dos e-mails |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_FROM` | não | Envio de e-mail. Sem `SMTP_HOST`, os e-mails só aparecem no log |
| `EMAIL_SUPORTE` | não | Endereço de resposta (Reply-To) dos e-mails |
| `CONFIAR_PROXY` | não | Usa o IP do `X-Forwarded-For` na auditoria (só atrás de proxy) |
| `UPLOADS_DIR` | não | Pasta das imagens enviadas (padrão `backend/arquivos`) |
| `BRASILAPI_URL` | não | Endereço da BrasilAPI para a consulta de CNPJ |

## Testes

```bash
cd backend
uv run testar                          # tudo
uv run testar tests/test_busca.py      # um arquivo
uv run testar -k avaliacao             # filtro por nome
```

São 297 testes contra um PostgreSQL real, criado pelas próprias migrações. Cada teste roda numa
transação desfeita ao final, então nenhum interfere no outro. A cobertura é de cerca de 89%.

## API

| Prefixo | Assunto |
|---|---|
| `/conta` | Cadastro, entrada, sessão, dados, foto, senha, confirmação de e-mail e exportação |
| `/conta/vitrine` | Vitrine do prestador: serviços, portfólio e CNPJ |
| `/prestadores` | Busca pública e perfil do prestador |
| `/conversas` | Chat e contratação dentro da conversa |
| `/contratacoes` | Aceite, conclusão, cancelamento e avaliação da contratação |
| `/avaliacoes` | Resposta do prestador a uma avaliação |
| `/cidades`, `/categorias`, `/servicos` | Dados de referência |

A sessão é um JWT em cookie `httpOnly` (`SameSite=Lax`, `Secure` em produção), renovado a cada
requisição: a conta só sai sozinha depois de 60 minutos sem uso.

## Integração contínua e deploy

A cada push, o GitHub Actions verifica o estilo, confere as migrações, roda os testes com
cobertura e gera o build do frontend. Um merge na `main` que passe nessas etapas é publicado
automaticamente no servidor. Para pausar o deploy automático, crie a variável
`DEPLOY_AUTOMATICO=false` no repositório.

A produção roda num único servidor com Docker Compose (Caddy, API e PostgreSQL). O passo a passo
está em [`deploy/README.md`](deploy/README.md).

## Licença

[MIT](LICENSE).
