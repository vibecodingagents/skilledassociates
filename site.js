const menu = document.querySelector('.bar button')
const nav = document.querySelector('nav')
function toggle(open) {
  nav.classList.toggle('open', open)
  menu.setAttribute('aria-expanded', open)
}
menu.onclick = () => toggle(!nav.classList.contains('open'))
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && nav.classList.contains('open')) {
    toggle(false)
    menu.focus()
  }
})
const rail = document.querySelector('.rail')
document.querySelectorAll('.row button').forEach((button, index) => {
  button.onclick = () => {
    const end = rail.scrollWidth - rail.clientWidth
    const step = rail.children[1].offsetLeft - rail.children[0].offsetLeft
    const left = index ? (rail.scrollLeft >= end - 2 ? 0 : rail.scrollLeft + step)
                       : (rail.scrollLeft <= 2 ? end : rail.scrollLeft - step)
    rail.scrollTo({left, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'})
  }
})

if ('IntersectionObserver' in window) {
  const reveal = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue
      entry.target.classList.add('arrive')
      reveal.unobserve(entry.target)
    }
  })
  document.querySelectorAll('.split, .process li, .closing .wrap').forEach(item => reveal.observe(item))
}

// Keep analytics failures independent of enquiry and call handling.
function trackContactEvent(name, parameters) {
  try {
    window.gtag?.('event', name, parameters)
  } catch {
    // Tracking may be blocked by the browser.
  }
}

document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="tel:"]')
  if (!link) return
  const placement = link.closest('header, footer, main')?.localName || 'other'
  trackContactEvent('phone_click', {link_placement: placement})
})
