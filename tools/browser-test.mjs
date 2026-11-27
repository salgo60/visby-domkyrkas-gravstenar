import assert from 'node:assert/strict'
import { setTimeout as delay } from 'node:timers/promises'

const [base, debug] = process.argv.slice(2)
const pages = await fetch(debug + '/json/list').then(response => response.json())
const socket = new WebSocket(pages.find(page => page.type === 'page').webSocketDebuggerUrl)
const pending = new Map()
const requests = []
const exceptions = []
let id = 0
socket.addEventListener('message', event => {
  const { id, result, error, method, params } = JSON.parse(event.data)
  if (id && pending.has(id)) {
    const { resolve, reject } = pending.get(id)
    pending.delete(id)
    if (error) reject(new Error(error.message))
    else resolve(result)
  }
  if (method === 'Runtime.exceptionThrown') exceptions.push(params.exceptionDetails)
  if (method === 'Network.requestWillBeSent') requests.push(params.request.url)
})
await new Promise((resolve, reject) => {
  socket.addEventListener('open', resolve, { once: true })
  socket.addEventListener('error', reject, { once: true })
})
function cdp(method, params = {}) {
  const command = ++id
  return new Promise((resolve, reject) => {
    pending.set(command, { resolve, reject })
    socket.send(JSON.stringify({ method, params, id: command }))
  })
}
async function evalJS(expression) {
  const value = await cdp('Runtime.evaluate', { expression, returnByValue: true })
  if (value.exceptionDetails) throw new Error(value.result.description)
  return value.result.value
}
async function waitFor(expression) {
  for (let attempt = 0; attempt < 100; attempt++) {
    if (await evalJS(expression).catch(() => false)) return
    await delay(100)
  }
  throw new Error('Timed out: ' + expression)
}
async function open(path, expression) {
  await cdp('Page.navigate', { url: new URL(path, base).href })
  await waitFor(expression)
}
try {
  await cdp('Page.enable')
  await cdp('Runtime.enable')
  await cdp('Network.enable')
  await cdp('Network.setBlockedURLs', { urls: ['https://*'] })

  await open('?lang=sv', 'typeof setLanguage === "function"')
  assert.equal(await evalJS('document.documentElement.lang'), 'sv')
  await evalJS(`document.querySelector('[data-view="database"]').click()`)
  assert.equal(await evalJS(`!document.querySelector('#database').classList.contains('hidden')`), true)
  const totals = await evalJS(`document.querySelector('#resultCount').textContent`)
  assert.match(totals, /414/)
  await evalJS(`document.querySelector('#search').value='Hans Grade';
    document.querySelector('#search').dispatchEvent(new Event('input'))`)
  assert.match(await evalJS(`document.querySelector('#results').textContent`), /Hans Grade/i)
  assert.notEqual(await evalJS(`document.querySelector('#resultCount').textContent`), totals)
  await evalJS(`document.querySelector('#langEn').click()`)
  assert.equal(await evalJS('document.documentElement.lang'), 'en')
  assert.match(await evalJS(`document.querySelector('#search').placeholder`), /search/i)
  await evalJS(`document.querySelector('[data-view="fair"]').click()`)
  assert.equal(await evalJS(`[...document.querySelectorAll('#fairList a')].every(a=>a.href.startsWith(${JSON.stringify(base)}))`), true)
  await evalJS(`document.querySelector('[data-view="iiif"]').click()`)
  await waitFor(`document.querySelector('#iiifImage img').naturalWidth===2986`)
  await evalJS(`document.getElementById('mark-manual').click();
    document.getElementById('mark-form').elements.label.value='Exit restore test';
    document.getElementById('mark-form').elements.text.value='Round-trip annotation';
    document.getElementById('mark-form').requestSubmit()`)
  assert.match(await evalJS(`localStorage.getItem('visby-iiif47-annotations-v1')`), /Round-trip annotation/)
  await cdp('Page.reload')
  await waitFor(`document.querySelector('.user-zone') !== null`)

  await open('dela/grav-47.html?lang=en', `location.search.includes('grav=47') &&
    document.documentElement.lang==='en' && !!document.querySelector('.modal')`)
  assert.match(await evalJS(`document.querySelector('.modal').textContent`), /Hans Grade/)
  assert.equal(await evalJS(`[...document.querySelectorAll('.modal a')].some(a=>
    a.href.startsWith(${JSON.stringify(base)}+'id/person/'))`), true)
  await open('id/person/Q12316420.html', `location.pathname.endsWith('/person-000001.html')`)
  assert.match(await evalJS('document.querySelector("h1").textContent'), /Henrik/)
  assert.equal(exceptions.length, 0, JSON.stringify(exceptions))
  assert.deepEqual(requests.filter(url => /chatgpt\.site|openai\.com|oaiusercontent\.com/.test(url)), [])
  console.log('Browser PASS: Swedish/English, search, navigation, local FAIR links, share and PID redirects, IIIF image and saved annotation. No OpenAI network requests.')
} finally {
  socket.close()
}
