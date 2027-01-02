import {createServer} from 'node:http'
import {readFileSync} from 'node:fs'

const {name, demoPort} = JSON.parse(readFileSync('package.json', 'utf8'))
if (!['cashier', 'kitchen'].includes(name)) throw new Error('Select workspace')
const http = createServer((req, res) => {
  const ok = req.method === 'GET' && req.url === '/screen'
  res.writeHead(ok ? 200 : 404, {'Content-Type':'text/plain', 'Cache-Control':'no-store'})
  res.end(ok ? name+' #18'+String.fromCharCode(10) : 'missing')
})
http.listen(demoPort, '127.0.0.1', () => console.log(name, http.address().port))
