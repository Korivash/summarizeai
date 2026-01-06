const fastify = require('fastify')({ logger: true })
require('dotenv').config()

// Register routes
fastify.register(require('./api/summarizeRoutes'))

const start = async () => {
  try {
    await fastify.listen({ port: process.env.PORT || 3000 })
  } catch (err) {
    fastify.log.error(err)
    process.exit(1)
  }
}
start()
