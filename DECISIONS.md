# Architectural Decisions

## Decision 001 — Web First

Decision:
Build the web application before the mobile application.

Reason:
The primary learning goal is understanding full-stack and AI architecture. Web development allows us to focus on frontend/backend/API concepts without introducing native mobile complexity.

Future:
A React Native/Expo mobile client may use the same backend.

---

## Decision 002 — Hosted AI Models First

Decision:
Use hosted/API-based LLMs rather than local models.

Reason:
The goal is to learn application architecture and AI integration first.

---

## Decision 003 — PostgreSQL

Decision:
Use PostgreSQL as the primary database.

Reason:
It is production-relevant and suitable for users, trips, preferences, conversations and bookings.

---

## Decision 004 — pgvector Initially

Decision:
Use pgvector initially for vector storage/search.

Reason:
It allows us to learn vector search while keeping infrastructure simple through PostgreSQL.

Dedicated vector databases can be evaluated later.

---

## Decision 005 — Grok/xAI Initially

Decision:
Use a hosted Grok/xAI API as the initial LLM provider.

Reason:
It provides the capabilities required for our planned AI and tool-calling workflows.

The application should keep the LLM layer replaceable.

---

## Decision 006 — Mock Booking First

Decision:
Use simulated booking workflows before real-money booking.

Reason:
Real travel booking introduces payments, commercial requirements, availability, cancellations and other complexities.

---

## Decision 007 — Human Approval

Decision:
Require explicit user approval before consequential actions.

Reason:
The AI should not independently make purchases or bookings.

---

## Decision 008 — Progressive Complexity

Decision:
Introduce technologies only when the project reaches the problem they solve.

Reason:
This keeps the learning process understandable and avoids unnecessary infrastructure.