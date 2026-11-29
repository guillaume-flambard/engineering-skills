const { test } = require('node:test')
const assert = require('node:assert')
const { createServer } = require('../server.js')

function start() {
  return new Promise((resolve) => {
    const server = createServer().listen(0, () => resolve(server))
  })
}

async function post(server, body) {
  const { port } = server.address()
  const res = await fetch(`http://localhost:${port}/api/signup`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(body),
  })
  return res.status
}

test('creates an account', async () => {
  const server = await start()
  assert.strictEqual(await post(server, { email: 'ada@example.com', name: 'Ada', plan: 'free' }), 201)
  server.close()
})

test('rejects an invalid email', async () => {
  const server = await start()
  assert.strictEqual(await post(server, { email: 'not-an-email', name: 'Ada' }), 400)
  server.close()
})

test('rejects a second account for the same email', async () => {
  const server = await start()
  await post(server, { email: 'bob@example.com', name: 'Bob' })
  assert.strictEqual(await post(server, { email: 'bob@example.com', name: 'Bob' }), 409)
  server.close()
})
