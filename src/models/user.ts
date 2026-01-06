import { v4 as uuidv4 } from 'uuid';

export class User {
  user_id: string;
  email: string;
  password_hash: string;
  api_key: string;
  rate_limit: number;
  created_at: Date;

  constructor(email: string, password_hash: string, rate_limit: number) {
    this.user_id = uuidv4();
    this.email = email;
    this.password_hash = password_hash;
    this.api_key = uuidv4();
    this.rate_limit = rate_limit;
    this.created_at = new Date();
  }
}
