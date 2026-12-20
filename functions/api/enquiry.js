export async function onRequestPost({request, env}) {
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
    return reply(result.success && result.meta.changes === 1 ? 201 : 503)
  } catch {
    return reply(503)
  }
}
