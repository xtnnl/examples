const el = id => document.getElementById(id)
const video = el('camera')
const file = el('file')
const scan = el('scan')
const choose = el('choose')
const canvas = document.createElement('canvas')
const ctx = canvas.getContext('2d', { willReadFrequently: true })
let active = false
let frame
let token = 0

function show(state, label, title, note) {
  el('screen').hidden = false
  el('screen').dataset.state = state
  el('number').textContent = label
  el('decision').textContent = title
  el('detail').textContent = note
}

function stop() {
  active = false
  token++
  clearTimeout(frame)
  video.srcObject?.getTracks().forEach(track => track.stop())
  video.srcObject = null
  video.hidden = true
  scan.textContent = 'Сканировать'
  choose.disabled = false
}

function decode(source, width, height) {
  const scale = Math.min(1, 960 / Math.max(width, height))
  const w = canvas.width = Math.round(width * scale)
  const h = canvas.height = Math.round(height * scale)
  ctx.drawImage(source, 0, 0, w, h)
  const qr = jsQR(ctx.getImageData(0, 0, w, h).data, w, h)
  ctx.clearRect(0, 0, w, h)
  return qr?.data
}

async function submit(data) {
  stop()
  const id = /^GATE-LAB:(41|42)$/.exec(data)?.[1]
  if (!id) {
    show('stop', 'Нет отметки', 'Билет не найден', 'Проверьте, что выбрали учебный билет из папки tickets')
    return
  }
  scan.disabled = choose.disabled = true
  show('', 'Билет ' + id, 'Проверяем…', 'Дождитесь ответа сервера')
  try {
    const res = await fetch('/check/' + id, {
      method: 'POST', headers: { 'X-Ticket-Demo': '1' },
      signal: AbortSignal.timeout(10000)
    })
    const body = await res.json()
    if (body.id !== Number(id)) throw Error()
    if (res.status === 200 && body.accepted === true) {
      show('ok', 'Билет ' + id, 'Можно пройти', 'Первый проход по этому билету отмечен в списке')
    } else if (res.status === 409 && body.accepted === false) {
      show('stop', 'Билет ' + id, 'Уже прошёл', 'Этот билет использовали раньше. Повторный вход запрещён')
    } else throw Error()
  } catch {
    show('stop', 'Требуется проверка', 'Решение неизвестно', 'Сверьтесь с организатором. Сервер мог успеть отметить билет')
  } finally {
    scan.disabled = choose.disabled = false
  }
}

scan.onclick = async () => {
  if (active) {
    stop()
    show('', 'Пауза', 'Камера выключена', 'Можно выбрать PNG с билетом')
    return
  }
  active = true
  const attempt = ++token
  choose.disabled = true
  scan.textContent = 'Остановить камеру'
  show('', 'Камера', 'Разрешите доступ', 'Разрешение можно изменить в настройках сайта')
  try {
    const stream = await navigator.mediaDevices.getUserMedia({video:{facingMode:{ideal:'environment'}}, audio:false})
    if (attempt !== token) return stream.getTracks().forEach(track => track.stop())
    video.srcObject = stream
    video.hidden = false
    el('screen').hidden = true
    await video.play()
    const read = () => {
      if (attempt !== token) return
      const code = video.readyState >= 2 && decode(video, video.videoWidth, video.videoHeight)
      if (code) submit(code)
      else frame = setTimeout(read, 140)
    }
    read()
  } catch {
    if (attempt !== token) return
    stop()
    show('stop', 'Нет доступа', 'Камера недоступна', 'Проверьте HTTPS и разрешение в браузере или выберите PNG')
  }
}
choose.onclick = () => file.click()
file.onchange = async () => {
  const item = file.files[0]
  if (!item) return
  file.value = ''
  scan.disabled = choose.disabled = true
  try {
    if (item.type !== 'image/png' || item.size > 2000000) throw Error()
    const image = await createImageBitmap(item)
    const result = decode(image, image.width, image.height)
    image.close()
    await submit(result)
  } catch {
    show('stop', 'Ошибка', 'Проверьте файл', 'Выберите PNG из папки tickets')
  } finally {
    scan.disabled = choose.disabled = false
  }
}
window.addEventListener('pagehide', () => {
  if (active) {
    stop()
    show('', 'Пауза', 'Камера выключена', 'Запустите сканирование снова')
  }
})
