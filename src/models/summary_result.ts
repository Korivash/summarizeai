import { v4 as uuidv4 } from 'uuid';

export interface SummaryResult {
  result_id: string;
  request_id: string;
  summary_text: string;
  error_message: string | null;
}
