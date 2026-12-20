// Only send a reference. Never include form fields in email headers or logs.
async function notify(key, id) {
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      const response = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: 'Bearer ' + key,
          'Content-Type': 'application/json',
          'Idempotency-Key': 'skilledassociates-enquiry-' + id
        },
        body: JSON.stringify({
          from: 'Skilled Associates <notifications@skilledassociates.com>',
          to: ['info@skilledassociates.com'],
          subject: 'New website enquiry #' + id,
          text: 'A new contact enquiry was saved. Open Cloudflare D1, select skilledassociates-enquiries and look up ID ' + id + ' in the enquiries table.'
        }),
        signal: AbortSignal.timeout(6000)
      })
      if (response.ok) return
      if (response.status < 500 && response.status !== 429) {
        console.error('Enquiry email rejected', id, response.status)
        return
      }
    } catch {
      // Retry an ambiguous network failure using the same idempotency key.
    }
    if (!attempt) await new Promise(resolve => setTimeout(resolve, 1500))
  }
  console.error('Enquiry email unconfirmed', id)
}

export async function onRequestPost({request, env, waitUntil}) {
  const reply = status => Response.json({received: status === 201}, {
    status, headers: {'Cache-Control': 'no-store'}
  })
  if (request.headers.get('Origin') !== new URL(request.url).origin) return reply(403)
  if (!request.headers.get('Content-Type')?.startsWith('application/x-www-form-urlencoded')) return reply(415)
  if (Number(request.headers.get('Content-Length') ?? Infinity) > 20000) return reply(413)
  const form = await request.formData()
  const limits = {name:100, bank:150, email:254, phone:24, service:160, message:1000}
  const data = {}
  for (const [key, limit] of Object.entries(limits)) {
    const value = (form.get(key) || '').trim()
    if ((!value && key !== 'phone') || value.length > limit) return reply(400)
    data[key] = value
  }
  if (form.get('website') || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email) ||
      (data.phone && (!/^[0-9 +()-]+$/.test(data.phone) || data.phone.replace(/\D/g, '').length < 7))) return reply(400)
  if (!env.DB) return reply(503)
  try {
    const result = await env.DB.prepare(
      'INSERT INTO enquiries (name,bank,email,phone,service,message) VALUES (?,?,?,?,?,?)'
    ).bind(data.name,data.bank,data.email,data.phone,data.service,data.message).run()
    if (!result.success || result.meta.changes !== 1) return reply(503)
    if (env.RESEND_API_KEY) {
      waitUntil(notify(env.RESEND_API_KEY, result.meta.last_row_id))
    }
    return reply(201)
  } catch {
    return reply(503)
  }
}
