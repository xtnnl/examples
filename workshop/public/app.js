const API = '/api/slots'

const form = document.querySelector('#booking')
const times = document.querySelector('#times')
const notice = document.querySelector('#notice')
const book = document.querySelector('#book')
const retry = document.querySelector('#retry')
const success = document.querySelector('#success')

let selected = ''
let slots = []

function render(message = '') {
  times.replaceChildren()
  for (const { time, booked } of slots) {
    const button = document.createElement('button')
    button.type = 'button'
    button.dataset.time = time
    button.dataset.booked = String(booked)
    button.disabled = booked || !success.hidden
    button.setAttribute('aria-pressed', String(time === selected))
    const status = document.createElement('small')
    status.textContent = booked ? 'Занято' : time === selected ? 'Выбрано' : 'Свободно'
    button.append(time, status)
    button.onclick = () => {
      selected = time
      render()
      times.querySelector('[aria-pressed=true]').focus({ preventScroll: true })
    }
    times.append(button)
  }
  const full = !slots.some(slot => !slot.booked)
  notice.textContent = full && success.hidden ? 'На этот день свободных мест нет' : message
  book.hidden = !success.hidden || full
  book.disabled = !selected
  retry.hidden = !full || !success.hidden
}

function showError(message) {
  notice.textContent = message
  times.replaceChildren()
  book.hidden = true
  retry.hidden = false
  retry.disabled = false
}

async function refresh(message = '') {
  selected = ''
  book.disabled = retry.disabled = true
  try {
    const response = await fetch(API, { cache: 'no-store', signal: AbortSignal.timeout(30000) })
    if (!response.ok) throw new Error()
    slots = (await response.json()).slots
    render(message)
  } catch {
    showError('Не удалось получить расписание. Проверьте соединение и попробуйте ещё раз')
  } finally {
    retry.disabled = false
  }
}

form.onsubmit = async event => {
  event.preventDefault()
  if (!selected || book.disabled) return
  book.disabled = true
  for (const button of times.children) button.disabled = true
  notice.textContent = 'Проверяем место…'
  try {
    const response = await fetch(API, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ time: selected }),
      signal: AbortSignal.timeout(30000)
    })
    if (response.status === 409) {
      await refresh(selected + ' уже заняли. Выберите другое время')
      return
    }
    if (response.status !== 201) throw new Error()
    const { time, code } = await response.json()
    if (time !== selected || !code) throw new Error()
    document.querySelector('#booked-time').textContent = time
    document.querySelector('#code').textContent = code
    success.hidden = false
    slots.find(slot => slot.time === time).booked = true
    selected = ''
    render()
  } catch {
    showError('Ответ не пришёл. Обновите расписание и проверьте время перед повторной записью')
  }
}

retry.onclick = () => refresh()
refresh()
