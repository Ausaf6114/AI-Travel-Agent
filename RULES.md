# Project Rules

## 1. Architecture Rules

- Frontend communicates with backend through APIs.
- Frontend must never directly access PostgreSQL.
- Business logic should remain primarily in the backend.
- Keep components modular.
- Avoid unnecessary technologies.

## 2. Backend Rules

- Use Python and FastAPI.
- Use Pydantic for request/response validation.
- Use clear API routes.
- Keep secrets out of source code.
- Use environment variables for API keys and credentials.

## 3. Database Rules

- PostgreSQL is the primary database.
- Use SQLAlchemy where appropriate.
- pgvector is the initial vector solution.
- Do not introduce another database without a clear reason.

## 4. AI Rules

- Use hosted LLM APIs initially.
- Local ML/LLM models are deferred.
- Keep the LLM provider replaceable.
- Do not allow the LLM to directly access databases.
- AI actions should occur through controlled tools.

## 5. Agent Rules

- Use deterministic workflows when an agent is unnecessary.
- Introduce LangGraph when workflows become genuinely multi-step/stateful.
- Tool calls must be validated.
- Consequential actions require human approval.

## 6. Security Rules

- Never commit `.env`.
- Never hard-code API keys.
- Never expose secrets in frontend code.
- Validate user input.
- Restrict external API keys where possible.

## 7. Development Rules

- Build one phase at a time.
- Test each major feature before moving forward.
- Prefer simple solutions first.
- Do not introduce a framework merely because it is popular.
- Document important architectural decisions.

## 8. Learning Rules

The project must remain understandable to the learner.

For every major technology:

1. Explain what it is.
2. Explain why it is needed.
3. Show where it sits in the architecture.
4. Implement it.
5. Explain how it connects to existing components.

## 9. AI Coding Assistant Rules

An AI assistant working on this repository should:

- Read the project documentation before making major architectural changes.
- Respect the PRD.
- Respect the architecture.
- Respect these rules.
- Update MEMORY.md after meaningful milestones.
- Record important architectural decisions.
- Avoid rewriting working systems without justification.