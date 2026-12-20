const form = document.querySelector('#enquiry')
const statusBox = document.querySelector('#status')
form.addEventListener('submit', async event => {
  event.preventDefault()
  const button = form.querySelector('button')
  if (button.disabled) return
  const data = new URLSearchParams(new FormData(form))
  const body = ['name','bank','email','phone','service','message'].map(key => key + ': ' + data.get(key)).join('\n')
  const draft = 'mailto:info@skilledassociates.com?subject=Bank%20enquiry&body=' + encodeURIComponent(body)
  if (form.dataset.mode === 'draft') {
    statusBox.textContent = 'Send the draft in your email app. If it didn’t open, copy the text below and email info@skilledassociates.com.'
    const copy = document.createElement('textarea')
    copy.readOnly = true
    copy.rows = 6
    copy.value = body
    copy.setAttribute('aria-label','Enquiry to copy')
    statusBox.append(copy)
    location.href = draft
    return
  }
  button.disabled = true
  statusBox.textContent = 'Sending…'
  try {
    const response = await fetch(form.action, {method:'POST',body:data,signal:AbortSignal.timeout(15000)})
    if (response.status === 400) {
      statusBox.textContent = 'Please check your entries, including your email address and message.'
      return
    }
    if (response.status === 201 && (await response.json()).received === true) {
      form.reset()
      statusBox.textContent = 'Thank you. We received your enquiry.'
      return
    }
  } catch {
    // Keep the visitor’s entries available for a retry or email.
  } finally {
    button.disabled = false
  }
  const link = document.createElement('a')
  link.href = draft
  link.textContent = 'Open an email draft'
  statusBox.textContent = 'We couldn’t confirm receipt. '
  statusBox.append(link, ' and send it to info@skilledassociates.com, or call our office.')
})
