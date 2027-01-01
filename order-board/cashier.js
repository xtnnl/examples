const byId = id => document.getElementById(id)
const labels = { preparing: 'Готовится', ready: 'Готов', issued: 'Выдан' }
const next = { preparing: 'ready', ready: 'issued' }
let revision
let busy = false

function draw(data) {
  revision = data.revision
  byId('revision').textContent = 'Версия ' + revision
  const rows = data.orders.map(({ code, status }) => {
    const row = byId('row').content.firstElementChild.cloneNode(true)
    row.dataset.status = status
    row.querySelector('strong').textContent = code
    row.querySelector('.status').textContent = labels[status]
    const button = row.querySelector('button')
    if (next[status]) {
      button.textContent = labels[next[status]]
      button.setAttribute('aria-label', code + ' · ' + button.textContent)
      button.onclick = () => update('/api/status', { code, status: next[status] })
    } else button.remove()
    return row
  })
  byId('orders').replaceChildren(...rows)
}

async function update(url, change) {
  if (busy) return
  busy = true
  byId('message').textContent = ''
  document.querySelectorAll('button').forEach(button => { button.disabled = true })
  try {
    const res = await fetch(url, change ? {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...change, revision })
    } : {})
    if (!res.ok && res.status !== 409) throw new Error()
    draw(await res.json())
    if (res.status === 409) byId('message').textContent = 'Заказы изменились в другой вкладке. Список обновлён.'
    byId('reset').disabled = false
  } catch {
    byId('message').textContent = 'Касса недоступна. Проверьте запуск сервера и обновите страницу.'
  } finally {
    busy = false
  }
}

byId('reset').onclick = () => update('/api/reset', {})
update('/api/orders')
