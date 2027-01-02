# Computer Networks Study Agent

An API that answers questions about my computer networks notes, with page citations. Only logged-in users can ask.

**Built with:** FastAPI, LangGraph, Gemini, ChromaDB, sentence-transformers, PostgreSQL, Redis, Alembic, Docker, GitHub Actions.

## How a question is answered

The request passes the rate limiter, the JWT check, then the agent. The agent decides whether to search the notes or use a calculator tool, and replies in a fixed JSON shape.

```python
builder.add_edge(START, "model")
builder.add_conditional_edges("model", tools_condition)
builder.add_edge("tools", "model")
```

## Search small, return big

Notes are split into small chunks so they can be searched well. A small chunk can cut a topic in half, so the search only uses chunks to find the page, then returns the whole page.

```python
for meta, distance in zip(results["metadatas"][0], results["distances"][0]):
    if distance <= CUTOFF and meta["page"] not in pages:
        pages.append(meta["page"])
```

## Structured answers

Every answer says whether it came from the notes and which pages it used.

```json
{"answer": "...", "from_notes": true, "pages": [28, 38]}
```

## Auth and rate limiting

Passwords are hashed with Argon2. Login returns an access token and a refresh token. Reading other users' profiles and changing roles is admin only. Each IP address gets 10 requests per minute. If Redis is down, requests are still allowed.

## Run it

1. Create `.env` in the project root (see `.env.example`):

```
GEMINI_API_KEY=your_key
SECRET_KEY=your_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
DATABASE_URL=postgresql+psycopg://notes:notes@db:5432/notes
```

2. Put your notes at `app/seed/CN RAG.pdf` (not included), then build the search database on your machine:

```bash
pip install -r requirements.txt
python -m app.seed.ingest
```

3. Start everything:

```bash
docker compose up --build
```

4. Open `http://localhost:8001/docs`, create a user, click **Authorize**, and call `/ask`.

To make yourself an admin:

```bash
docker compose exec db psql -U notes -d notes -c "UPDATE users SET user_role='ADMIN' WHERE username='your_name';"
```

## Tests and CI

```bash
pytest -q
```

Three tests: no token is rejected, a logged-in user gets an answer (with a fake agent, so no Gemini call), and a normal user cannot read another profile. GitHub Actions runs them and then builds the Docker image.

## Future improvements

- Deploy it
- Evaluate retrieval and answers for this version
- Expose the notes search as an MCP server