import { Celery } from 'celery'
import * as dotenv from 'dotenv'
dotenv.config()

const celery = new Celery({
  broker: process.env.CELERY_BROKER_URL || 'redis://localhost:6379/0',
  backend: process.env.CELERY_RESULT_BACKEND || 'redis://localhost:6379/0'
})

export default celery
