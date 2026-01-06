# SummarizeAI

AI-powered summarization API.

## Endpoints

- `POST /summarize`: Accepts a URL, text, or audio file and returns a request ID.
- `GET /summarize/{request_id}`: Returns the status and result of the summarization request.

## Environment Variables

- `PORT`: The port the server listens on (default: 3000).
