LLM FastAPI Demo

This project demonstrates a minimal backend system built using FastAPI
that exposes an API endpoint for LLM-style question answering.

Features:
- FastAPI-based REST API
- Prompt handling via query parameters
- Mock LLM response (used to avoid external API quota limits)
- Clear separation of API logic

Tech Stack:
- Python 3.12
- FastAPI
- Uvicorn

Endpoints:
GET /
Returns a health check message.

GET /ask?prompt=your_text
Accepts a prompt and returns a mock LLM-style response.

Notes:
The mock response is intentionally used to demonstrate system integration
without relying on external API quotas.