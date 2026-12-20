import { test } from 'node:test'
import assert from 'node:assert/strict'
import { onRequestPost } from '../functions/api/enquiry.js'

async function submit(t, {key='test', success=true, email='test@example.org', status=200} = {}) {
  const calls = []
  const tasks = []
  t.mock.method(globalThis, 'fetch', async (url, options) => {
    calls.push({url, ...options})
    return new Response(null, {status})
  })
  const origin = 'https://example.org'
  const body = new URLSearchParams({name:'Test', bank:'Example', email, service:'Other', message:'Confidential'})
  const request = new Request(origin + '/api/enquiry', {
    method:'POST', body, headers:{Origin:origin, 'Content-Length':String(body.toString().length)}
  })
  const DB = {prepare:()=>({bind:()=>({run:async()=>({success,meta:{changes:1,last_row_id:42}})})})}
  const response = await onRequestPost({request,env:{DB, RESEND_API_KEY:key},waitUntil:p=>tasks.push(p)})
  await Promise.all(tasks)
  return {status:response.status, calls}
}

test('saved enquiry sends one reference to the fixed inbox', async t => {
  const {status,calls} = await submit(t)
  assert.equal(status,201)
  assert.equal(calls.length,1)
  const mail = JSON.parse(calls[0].body)
  assert.deepEqual(mail.to,['info@skilledassociates.com'])
  assert.match(mail.subject,/#42/)
  assert.doesNotMatch(calls[0].body,/Confidential|test@example.org/)
})
for (const [title,options,status] of [
  ['invalid enquiry',{email:'bad'},400],
  ['failed insert',{success:false},503],
  ['no sending key',{key:''},201]
]) test(title,async t=>assert.deepEqual(await submit(t,options),{status,calls:[]}))
test('provider outage preserves success and retries with the same key',async t=>{
  t.mock.method(console,'error',()=>{})
  const {status,calls}=await submit(t,{status:503})
  assert.equal(status,201)
  assert.equal(calls.length,2)
  assert.equal(calls[0].headers['Idempotency-Key'],calls[1].headers['Idempotency-Key'])
})
