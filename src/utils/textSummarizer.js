const { pipeline } = require('@xenova/transformers');

let summarizer = null;

async function loadSummarizer() {
  if (!summarizer) {
    summarizer = await pipeline('summarization', 'Xenova/distilbart-cnn-12-6');
  }
  return summarizer;
}

async function summarizeText(text) {
  const summarizer = await loadSummarizer();
  const output = await summarizer(text, { max_length: 130, min_length: 30, do_sample: false });
  return output[0].summary_text;
}

module.exports = { summarizeText };
