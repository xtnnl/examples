import { strict as assert } from 'node:assert'
import { once } from 'node:events'
import { mkdtempSync, rmSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { createGate } from './gates.js'

const folder = mkdtempSync(join(tmpdir(), 'ticket-gates-'))
async function test(shared) {
  const name = shared ? 'one' : 'split'
  const gates = ['a', 'b'].map(id =>
    createGate(join(folder, (shared ? name : name + id) + '.sqlite')))
  try {
    for (const app of gates) {
      app.listen(0, '127.0.0.1')
      await once(app, 'listening')
    }
    async function send(app) {
      const url = 'http://127.0.0.1:' + app.address().port + '/check/41'
      const res = await fetch(url, { method: 'POST', headers: { 'X-Ticket-Demo': '1' } })
      const data = await res.json()
      assert.equal(data.id, 41)
      assert.equal(data.accepted, res.status === 200)
      return res.status
    }
    console.log(shared ? 'Общая таблица' : 'Разные списки')
    const results = await Promise.all(gates.map(send))
    assert.deepEqual(results.sort(), shared ? [200, 409] : [200, 200])
    console.log('Разрешений на вход — ' + results.filter(n => n === 200).length + '\n')
  } finally {
    await Promise.all(gates.map(app => new Promise(resolve => app.close(resolve))))
  }
}

try {
  await test(false)
  await test(true)
} finally {
  rmSync(folder, { recursive: true, force: true })
}
