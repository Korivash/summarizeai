const { v4: uuidv4 } = require('uuid');
const { convertAudioToText } = require('../utils/audioConverter');
const { summarizeText } = require('../utils/textSummarizer');

async function summarizeRoutes (fastify, options) {
  fastify.post('/summarize', async (request, reply) => {
    const requestId = uuidv4();
    let inputText = null;

    if (request.body.url) {
      try {
        const response = await axios.get(request.body.url);
        inputText = response.data;
      } catch (error) {
        console.error('Error fetching URL:', error.message);
        return reply.status(400).send({ error: 'Failed to fetch URL' });
      }
    } else if (request.body.text) {
      inputText = request.body.text;
    } else if (request.body.audio_url) {
      try {
        inputText = await convertAudioToText(request.body.audio_url);
      } catch (error) {
        console.error('Error converting audio to text:', error.message);
        return reply.status(400).send({ error: 'Failed to convert audio to text' });
      }
    } else {
      return reply.status(400).send({ error: 'Missing input: Please provide a URL, text, or audio_url.' });
    }

    if (!inputText) {
      return reply.status(400).send({ error: 'No input text to summarize.' });
    }

    try {
      // Summarize the text
      const summary = await summarizeText(inputText);

      // Simulate saving the request and summary to a database
      // In a real application, you would save the requestId, inputText, and summary to a database

      reply.send({ request_id: requestId, summary: summary });
    } catch (error) {
      console.error('Error during summarization:', error);
      reply.status(500).send({ error: 'Summarization failed' });
    }
  });

  fastify.get('/summarize/:request_id', async (request, reply) => {
    const { request_id } = request.params;

    // TODO: Implement status and result retrieval logic here
    // In a real application, you would query a database to get the status and result

    // Dummy implementation - replace with actual logic
    reply.send({ status: 'completed', result: 'This is a dummy summary result.' });
  });
}

module.exports = summarizeRoutes;
