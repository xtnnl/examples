const form = document.querySelector('#request')
const times = document.querySelector('#times')
const send = document.querySelector('#send')
const code = document.querySelector('#code')
const seats = document.querySelector('#seats')
const minus = document.querySelector('#minus')
const plus = document.querySelector('#plus')
const error = document.querySelector('#error')
const receipt = document.querySelector('#received')
const again = document.querySelector('#again')

// Номер пригоден для сверки с запуском n8n. Он уникален лишь в рамках этого показа.
let serial = 501
let count = 1
let pending = false

function update() {
  code.textContent = 'MK-' + serial
  seats.value = String(count)
  minus.disabled = pending || count <= 1
  plus.disabled = pending || count >= 4
  send.disabled = pending || !form.elements.slot.value
  times.disabled = pending
  send.textContent = pending ? 'Отправляем…' : 'Отправить заявку'
}

function resetForm() {
  form.reset()
  count = 1
  error.hidden = true
  receipt.hidden = true
  form.hidden = false
  update()
}

form.onchange = update
minus.onclick = () => { count = Math.max(1, count - 1); update() }
plus.onclick = () => { count = Math.min(4, count + 1); update() }

form.onsubmit = async event => {
  event.preventDefault()
  const slot = form.elements.slot.value
  if (pending || form.hidden || !slot) return
  const body = { code: 'MK-' + serial, slot, seats: count }
  pending = true
  error.hidden = true
  update()

  try {
    const response = await fetch('/api/requests', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
      redirect: 'error',
      credentials: 'omit',
      signal: AbortSignal.timeout(30000)
    })
    if (!response.ok) throw new Error()
    const result = await response.json()
    if (result?.ok !== true || result.code !== body.code) throw new Error()

    document.querySelector('#confirmed').textContent = body.code
    document.querySelector('#summary').textContent =
      body.slot + ' · ' + body.seats + (body.seats === 1 ? ' место' : ' места')
    form.hidden = true
    receipt.hidden = false
    again.hidden = serial >= 999
    document.querySelector('#result').focus({ preventScroll: true })
  } catch {
    // При обрыве связи запрос уже мог дойти. Не отправляем его повторно автоматически.
    error.textContent = 'Нет подтверждения. Перед повтором проверьте заявку ' + body.code + ' в n8n.'
    error.hidden = false
  } finally {
    pending = false
    update()
  }
}

again.onclick = () => {
  if (pending || receipt.hidden || serial >= 999) return
  serial++
  resetForm()
  form.querySelector('input').focus({ preventScroll: true })
}

resetForm()
