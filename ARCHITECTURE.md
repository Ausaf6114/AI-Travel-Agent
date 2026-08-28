# Architecture — AI Travel Agent

## 1. High-Level Architecture

```text
User
 ↓
React + Vite
 ↓
HTTP / REST API
 ↓
FastAPI Backend
 ↓
Application Services
 ├── PostgreSQL
 ├── LLM API
 ├── RAG
 │    └── pgvector
 ├── Tools
 ├── LangGraph
 └── External Travel APIs
       ├── Amadeus
       └── Google Places / Routes