import { DatabaseSync } from 'node:sqlite'
import { createServer } from 'node:http'
import { readFileSync } from 'node:fs'

const files = new Map([
  ['/', ['text/html', 'index.html']],
  ['/scanner.js', ['text/javascript', 'scanner.js']],
  ['/jsQR.js', ['text/javascript', 'node_modules/jsqr/dist/jsQR.js']],
  ['/style.css', ['text/css', 'style.css']]
])

export function createGate(filename) {
  const db = new DatabaseSync(filename)
  db.exec(`
    PRAGMA busy_timeout = 2000;
    CREATE TABLE IF NOT EXISTS tickets (id INTEGER PRIMARY KEY, used_at TEXT);
    INSERT OR IGNORE INTO tickets(id) VALUES (41), (42);
  `)
  const check = db.prepare(`
    UPDATE tickets
       SET used_at = CURRENT_TIMESTAMP
     WHERE id = ? AND used_at IS NULL
    RETURNING id
  `)

  const app = createServer((req, res) => {
    res.setHeader('Cache-Control', 'no-store')
    res.setHeader('X-Content-Type-Options', 'nosniff')
    res.setHeader('Content-Security-Policy', "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
    res.setHeader('Permissions-Policy', 'camera=(self), microphone=()')
    const asset = files.get(req.url)
    if (asset && req.method === 'GET') {
      const [type, name] = asset
      const contents = readFileSync(new URL(name, import.meta.url))
      res.writeHead(200, { 'Content-Type': type + '; charset=utf-8' })
      return res.end(contents)
    }
    const match = /^\/check\/(41|42)$/.exec(req.url)
    if (match && req.method === 'POST' && req.headers['x-ticket-demo'] === '1') {
      const id = Number(match[1])
      req.resume()
      try {
        const accepted = Boolean(check.get(id))
        const status = accepted ? 200 : 409
        console.log('Билет ' + id + ' → ' + status)
        res.writeHead(status, { 'Content-Type': 'application/json' })
        return res.end(JSON.stringify({ id, accepted }))
      } catch {
        res.writeHead(503)
        return res.end()
      }
    }
    res.writeHead(404)
    res.end()
  })
  app.on('close', () => db.close())
  return app
}
