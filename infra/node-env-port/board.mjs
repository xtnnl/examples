import {createServer} from 'node:http'
const port = Number(process.env.BOARD_PORT)
if (![19557,19657].includes(port)) throw new Error('Check BOARD_PORT')
const server = createServer((req,res)=>{
  const ok = req.method === 'GET' && req.url === '/board'
  res.writeHead(ok ? 200 : 404, {'Content-Type':'text/plain','Cache-Control':'no-store'})
  res.end(ok ? 'board ' + server.address().port + '\n' : 'missing')
})
server.listen(port,'127.0.0.1',()=>console.log('listening',server.address().port))
