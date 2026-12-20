# SummarizeAI

> **Status: early prototype.** This repo is an experimental scaffold (it mixes Node.js and Python entry points and has not been tested end to end). It is not maintained or production-ready; treat it as a starting point. Issues and pull requests are welcome.

AI-powered summarization API.

## Endpoints

- `POST /summarize`: Accepts a URL, text, or audio file and returns a request ID.
- `GET /summarize/{request_id}`: Returns the status and result of the summarization request.

## Environment Variables

- `PORT`: The port the server listens on (default: 3000).
