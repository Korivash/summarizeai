import { z } from 'zod'

export const CreateSummaryRequestSchema = {
  schema: {
    body: z.object({
      url: z.string().url().optional(),
      text: z.string().optional(),
      audio_url: z.string().url().optional(),
      audio_file: z.any().optional(), // Consider a more specific type for file uploads
      summary_length: z.enum(["short", "medium", "long"]).default("medium"),
      summary_focus: z.string().optional()
    }).refine((data) => {
      return !!(data.url || data.text || data.audio_url || data.audio_file);
    }, "Either URL, text, or audio must be provided")
  }
}

export const GetSummaryRequestSchema = {
  schema: {
    params: z.object({
      request_id: z.string().uuid()
    })
  }
}