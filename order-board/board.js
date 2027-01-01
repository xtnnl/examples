const byId = id => document.getElementById(id)
const socket = io({ transports: ['websocket'], autoConnect: false })

function list(id, codes) {
  const items = codes.map(code => {
    const item = document.createElement('li')
    item.textContent = code
    return item
  })
  byId(id).replaceChildren(...items)
}

function pause(offline = true) {
  byId('active').hidden = true
  list('ready', [])
  list('preparing', [])
  document.body.dataset.state = offline ? 'offline' : 'sync'
  byId('connection').textContent = offline ? 'Нет связи' : 'Подключено'
  byId('notice').textContent = offline ? 'Связь потеряна' : 'Сверяем заказы'
  byId('reason').textContent = offline
    ? 'Скрыли номера до получения свежего списка'
    : 'Ждём список от кассы'
  byId('transport').textContent = offline ? 'Ждём соединения' : 'Обновление'
  byId('revision').textContent = ''
  byId('paused').hidden = false
}

socket.on('connect', () => pause(false))
socket.on('disconnect', () => pause())
socket.on('connect_error', () => pause())

// Снимок заменяет содержимое обеих секций за один проход. Ничего не дописываем в старый список.
socket.on('orders', ({ revision, ready, preparing }) => {
  if (!socket.connected || !navigator.onLine) return
  list('ready', ready)
  list('preparing', preparing)
  byId('empty').textContent = preparing.length ? 'Готовых заказов пока нет' : 'Все заказы выданы'
  byId('empty').hidden = ready.length > 0
  byId('preparing').parentElement.hidden = preparing.length === 0
  byId('revision').textContent = 'Версия ' + revision
  const transport = socket.io.engine.transport.name
  byId('transport').textContent = transport === 'websocket' ? 'WebSocket' : transport
  byId('connection').textContent = 'В сети'
  document.body.dataset.state = 'online'
  byId('paused').hidden = true
  byId('active').hidden = false
})

// Если браузер уже знает об отключении, нет смысла ждать тайм-аута heartbeat.
window.addEventListener('offline', () => {
  socket.disconnect()
  pause()
})
window.addEventListener('online', () => socket.connect())
if (navigator.onLine) socket.connect()
else pause()
