const http = require('node:http')
const fs = require('node:fs')
const path = require('node:path')

const users = []
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

// Stands in for the database round trip.
async function saveUser(user) {
  await sleep(50)
  users.push(user)
  return user
}

function readJson(req) {
  return new Promise((resolve, reject) => {
    let body = ''
    req.on('data', (c) => (body += c))
    req.on('end', () => {
      try { resolve(JSON.parse(body || '{}')) } catch (e) { reject(e) }
    })
  })
}

function send(res, status, data) {
  res.writeHead(status, { 'content-type': 'application/json' })
  res.end(JSON.stringify(data))
}

async function signup(req, res) {
  let body
  try { body = await readJson(req) } catch { return send(res, 400, { error: 'Invalid JSON' }) }
  const email = String(body.email || '').trim()
  const name = String(body.name || '').trim()
  const plan = body.plan === 'pro' ? 'pro' : 'free'
  if (!email.includes('@')) return send(res, 400, { error: 'Invalid email' })
  if (!name) return send(res, 400, { error: 'Name required' })
  if (users.find((u) => u.email === email)) return send(res, 409, { error: 'Email already registered' })
  const user = await saveUser({ id: users.length + 1, email, name: name.slice(0, 40), plan })
  send(res, 201, { id: user.id })
}

const files = { '/': 'index.html', '/app.js': 'app.js' }

function createServer() {
  return http.createServer((req, res) => {
    if (req.method === 'POST' && req.url === '/api/signup') return signup(req, res)
    if (req.method === 'GET' && req.url === '/api/users') return send(res, 200, users)
    const file = files[req.url]
    if (req.method === 'GET' && file) {
      const type = file.endsWith('.js') ? 'text/javascript' : 'text/html'
      res.writeHead(200, { 'content-type': type })
      return res.end(fs.readFileSync(path.join(__dirname, 'public', file)))
    }
    send(res, 404, { error: 'Not found' })
  })
}

if (require.main === module) {
  const port = Number(process.env.PORT || 3000)
  createServer().listen(port, () => console.log(`http://localhost:${port}`))
}

module.exports = { createServer }
