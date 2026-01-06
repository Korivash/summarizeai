const fastify = require('fastify')({ logger: true })
const { v4: uuidv4 } = require('uuid');
require('dotenv').config()

// In-memory storage for simplicity
const summaryRequests = {};

// API Key Authentication
fastify.addHook('preHandler', async (request, reply) => {
  if (request.routerPath === '/summarize') {
    const apiKey = request.headers['x-api-key'];
    if (!apiKey || apiKey !== process.env.API_KEY) {
      reply.status(401).send({ error: 'Unauthorized' });
    }
  }
});

// Summarization task simulation (replace with actual Celery integration)
async function summarize(input) {
  // Simulate speech-to-text conversion if audio URL is provided
  const text = input.text || 'This is a dummy summary.';
  // Simulate summarization
  return `Summarized: ${text}`;
}

// POST /summarize
fastify.post('/summarize', async (request, reply) => {
  const { url, text, audio_url, audio_file, summary_length, summary_focus } = request.body;

  // Validate input (basic validation for now)
  if (!url && !text && !audio_url && !audio_file) {
    reply.status(400).send({ error: 'Missing input: Provide either URL, text, or audio URL/file' });
    return;
  }

  const requestId = uuidv4();
  summaryRequests[requestId] = { status: 'pending' };

  // Asynchronously process the summarization task
  (async () => {
    try {
      summaryRequests[requestId].status = 'processing';
      const summaryText = await summarize({ url, text, audio_url, audio_file, summary_length, summary_focus });
      summaryRequests[requestId] = { status: 'completed', result: summaryText };
    } catch (error) {
      summaryRequests[requestId].status = 'failed';
      summaryRequests[requestId].error = error.message;
      fastify.log.error(error);
    }
  })();

  reply.send({ request_id: requestId });
});

// GET /summarize/{request_id}
fastify.get('/summarize/:request_id', async (request, reply) => {
  const { request_id } = request.params;
  const summaryRequest = summaryRequests[request_id];

  if (!summaryRequest) {
    reply.status(404).send({ error: 'Request not found' });
    return;
  }

  reply.send(summaryRequest);
});

// Run the server!
const start = async () => {
  try {
    await fastify.listen({ port: 3000 })
  } catch (err) {
    fastify.log.error(err)
    process.exit(1)
  }
}
start()
