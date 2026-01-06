import { FastifyInstance, FastifyPluginOptions } from 'fastify'
import { v4 as uuidv4 } from 'uuid'

async function userRoutes (fastify: FastifyInstance, options: FastifyPluginOptions) {
  // POST /users/register
  fastify.post(
    '/register',
    async (request, reply) => {
      // @ts-ignore
      const { email, password } = request.body

      const user_id = uuidv4()

      // TODO: Implement user registration logic here (database interaction, password hashing)
      console.log(
        `Received registration request: ${email}`
      )

      // Placeholder: Save user to database

      reply.status(201).send({ user_id: user_id, message: 'User registered' })
    }
  )

  // GET /users/:user_id
  fastify.get(
    '/:user_id',
    async (request, reply) => {
      // @ts-ignore
      const { user_id } = request.params

      // TODO: Retrieve user from database

      console.log(`Retrieving user: ${user_id}`)

      // Placeholder: Return user
      reply.send({ user_id: user_id, email: 'test@example.com' })
    }
  )
}

export default userRoutes
