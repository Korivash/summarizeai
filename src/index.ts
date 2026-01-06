import Fastify from 'fastify'
import cors from 'fastify-cors'
import * as dotenv from 'dotenv'
dotenv.config()

import summarizeRoutes from './api/summarize'
import userRoutes from './api/users'

const fastify = Fastify({ logger: true })

fastify.register(cors, {
  origin: '*'
})

// Register routes
fastify.register(summarizeRoutes, { prefix: '/summarize' })
fastify.register(userRoutes, { prefix: '/users' })

const start = async () => {
  try {
    await fastify.listen({ port: parseInt(process.env.PORT || '3000'), host: '0.0.0.0' })
    console.log(`Server listening on port ${fastify.server.address()}`)
  } catch (err) {
    fastify.log.error(err)
    process.exit(1)
  }
}
start()
