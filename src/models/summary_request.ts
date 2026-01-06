import { v4 as uuidv4 } from 'uuid';
import { SummaryLengthEnum } from '../types/summary'

export class SummaryRequest {
  request_id: string;
  user_id: string;
  input_url: string | null;
  input_text: string | null;
  input_audio_s3_key: string | null;
  summary_length: SummaryLengthEnum;
  summary_focus: string;
  status: string;
  created_at: Date;
  completed_at: Date | null;

  constructor(
    request_id: string,
    user_id: string,
    input_url: string | null,
    input_text: string | null,
    input_audio_s3_key: string | null,
    summary_length: SummaryLengthEnum,
    summary_focus: string,
    status: string
  ) {
    this.request_id = request_id;
    this.user_id = user_id;
    this.input_url = input_url;
    this.input_text = input_text;
    this.input_audio_s3_key = input_audio_s3_key;
    this.summary_length = summary_length;
    this.summary_focus = summary_focus;
    this.status = status;
    this.created_at = new Date();
    this.completed_at = null;
  }
}
