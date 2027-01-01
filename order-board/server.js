import { readFileSync } from 'node:fs'
import { createServer } from 'node:http'
import { Server } from 'socket.io'

const host = '127.0.0.1'
const cashierPort = 8381
const boardPort = 8382
const cashierOrigin = 'http://' + host + ':' + cashierPort

// Оба номера начинаются с кириллической А.
const orders = new Map([['А17', 'preparing'], ['А18', 'preparing']])
const next = { preparing: 'ready', ready: 'issued' }
let revision = 0

function publicSnapshot() {
  const ready = [], preparing = []
  for (const [code, status] of orders) {
    if (status === 'ready') ready.push(code)
    if (status === 'preparing') preparing.push(code)
  }
  return { revision, ready, preparing }
}

function cashierSnapshot() {
  return { revision, orders: Array.from(orders, ([code, status]) => ({ code, status })) }
}

function reply(res, status, data = null) {
  res.statusCode = status
  res.setHeader('Content-Type', 'application/json; charset=utf-8')
  res.end(data === null ? '' : JSON.stringify(data))
}

// В каждом сервере разрешены только перечисленные файлы.
function files(page) {
  const file = name => readFileSync(new URL(name, import.meta.url))
  const allowed = new Map([
    ['/', ['text/html', file(page + '.html')]],
    ['/' + page + '.js', ['text/javascript', file(page + '.js')]],
    ['/style.css', ['text/css', file('style.css')]]
  ])
  return (req, res) => {
    res.setHeader('Cache-Control', 'no-store')
    res.setHeader('X-Content-Type-Options', 'nosniff')
    res.setHeader('X-Frame-Options', 'DENY')
    res.setHeader('Referrer-Policy', 'no-referrer')
    const connect = page === 'board' ? "'self' ws: wss:" : "'self'"
    res.setHeader('Content-Security-Policy', "default-src 'self'; connect-src " + connect +
      "; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'; object-src 'none'")
    const resource = allowed.get(req.url)
    if (!resource || (req.method !== 'GET' && req.method !== 'HEAD')) return false
    const [type, body] = resource
    res.setHeader('Content-Type', type + '; charset=utf-8')
    res.end(body)
    return true
  }
}

const boardFiles = files('board')
const board = createServer((req, res) => {
  if (!boardFiles(req, res)) reply(res, 404)
})

// На табло нет обработчиков команд. Каждое подключение начинает с текущего списка.
const io = new Server(board, {
  transports: ['websocket'],
  maxHttpBufferSize: 2048,
  pingInterval: 3000,
  pingTimeout: 4000
})
io.on('connection', socket => {
  socket.emit('orders', publicSnapshot())
})

const cashierFiles = files('cashier')
const cashier = createServer(async (req, res) => {
  const headers = req.headers
  const forwarded = Object.keys(headers).some(h =>
    h.startsWith('x-forwarded-') || ['forwarded', 'via', 'x-real-ip'].includes(h))
  if (req.socket.remoteAddress !== host || headers.host !== host + ':' + cashierPort ||
      forwarded || (headers.origin && headers.origin !== cashierOrigin)) {
    return reply(res, 403)
  }
  if (cashierFiles(req, res)) return
  if (req.method === 'GET' && req.url === '/api/orders') return reply(res, 200, cashierSnapshot())
  if (req.method !== 'POST' || !['/api/status', '/api/reset'].includes(req.url)) {
    return reply(res, 404)
  }
  // Для браузерных запросов сверяем точный адрес кассы. Локальным процессам доверяем.
  if (headers.origin !== cashierOrigin || headers['content-type'] !== 'application/json' ||
      (headers['sec-fetch-site'] && headers['sec-fetch-site'] !== 'same-origin')) {
    return reply(res, 403)
  }
  if (!headers['content-length'] || Number(headers['content-length']) > 256) return reply(res, 413)
  let data
  try {
    let body = ''
    req.setEncoding('utf8')
    for await (const chunk of req) body += chunk
    data = JSON.parse(body)
  } catch {
    return reply(res, 400)
  }
  if (!Number.isSafeInteger(data?.revision)) return reply(res, 400)
  // Запоздалое нажатие в другой вкладке не должно выдать только что готовый заказ.
  if (data.revision !== revision) return reply(res, 409, cashierSnapshot())
  if (req.url === '/api/reset') {
    for (const code of orders.keys()) orders.set(code, 'preparing')
  } else {
    const { code, status } = data
    if (!orders.has(code) || !status || next[orders.get(code)] !== status) return reply(res, 422)
    orders.set(code, status)
  }
  revision++
  io.emit('orders', publicSnapshot())
  reply(res, 200, cashierSnapshot())
})

for (const [server, port, title] of [[cashier, cashierPort, 'Касса'], [board, boardPort, 'Табло']]) {
  server.on('error', error => {
    console.error('Не удалось запустить «' + title + '» (' + error.code + '). Проверьте порт ' + port)
    process.exit(1)
  })
  server.listen(port, host, () => console.log(title + '  http://' + host + ':' + port + '/'))
}
