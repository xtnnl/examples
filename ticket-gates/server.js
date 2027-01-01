import { createGate } from './gates.js'

const app = createGate('tickets.sqlite')
app.listen(8461, '127.0.0.1', () => {
  console.log('Сканер открыт на http://127.0.0.1:8461')
})
