import { FastifyInstance, FastifyPluginOptions } from 'fastify'
import { v4 as uuidv4 } from 'uuid'
import { SummaryLengthEnum } from '../types/summary'
import { CreateSummaryRequestSchema, GetSummaryRequestSchema } from '../schemas/summary'
import { SummaryRequest, SummaryResult } from '../models'

async function summarizeRoutes (fastify: FastifyInstance, options: FastifyPluginOptions) {
  // POST /summarize
  fastify.post(
    '/',
    { schema: CreateSummaryRequestSchema },
    async (request, reply) => {
      // @ts-ignore
      const { url, text, audio_url, audio_file, summary_length, summary_focus } = request.body

      const request_id = uuidv4()

      // TODO: Implement summarization logic here (Celery task dispatch)
      console.log(
        `Received summarization request: ${request_id} - URL: ${url} - Text: ${text} - Audio URL: ${audio_url} - Audio File: ${audio_file} - Length: ${summary_length} - Focus: ${summary_focus}`
      )

      // Placeholder: Save request to database (pending status)
      const summaryRequest = new SummaryRequest(
        request_id,
        'user_id_placeholder', // Replace with actual user ID from auth
        url,
        text,
        'audio_s3_key_placeholder', // Replace with S3 key if audio file is uploaded
        summary_length,
        summary_focus,
        'pending'
      )

      // Placeholder: Dispatch Celery task
      // celery.send_task('summarize_task', [request_id, url, text, audio_url, audio_file, summary_length, summary_focus])

      reply.status(202).send({ request_id: request_id, status: 'processing' })
    }
  )

  // GET /summarize/:request_id
  fastify.get(
    '/:request_id',
    { schema: GetSummaryRequestSchema },
    async (request, reply) => {
      // @ts-ignore
      const { request_id } = request.params

      // TODO: Retrieve summary result from database
      const summaryResult: SummaryResult = {
        result_id: uuidv4(),
        request_id: request_id,
        summary_text: 'This is a sample summary.',
        error_message: null
      }

      console.log(`Retrieving summary for request: ${request_id}`)

      // Placeholder: Return summary result
      reply.send(summaryResult)
    }
  )
}

export default summarizeRoutes
