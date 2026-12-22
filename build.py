from pathlib import Path
from html import escape
import json

services = [
("Debt Collection and Recovery","hand-coins","Recover overdue payments through structured follow-ups and payment discussions.","Start with a timeline of the missed payments. We review the balance, check previous reminders and discuss whether a payment schedule could resolve the account."),
("Consumer Debt Collection","users","Manage overdue consumer accounts with respectful, individual communication.","We help banks check personal account balances and discuss repayment with the account holder. If a charge is disputed, the first step is to clarify the transaction before pursuing payment."),
("Commercial / B2B Debt Collection","building-2","Review overdue invoices linked to commercial banking facilities.","Match purchase orders and delivery records to outstanding invoices. We help identify whether a missing approval, a credit note or a disagreement over terms is holding up payment."),
("Corporate Recovery","briefcase-business","Coordinate recovery across complex corporate accounts and multiple stakeholders.","For accounts with several divisions or signatories, we help reconcile balances by entity, identify the right finance contacts and prioritise outstanding items by age and value."),
("Loan Recovery","banknote","Review missed instalments and explore practical repayment arrangements.","We compare the loan schedule with payments received, separate overdue amounts from upcoming dues and help borrowers and lenders discuss a realistic plan."),
("Banking Receivables Management","landmark","Organise overdue banking accounts and prioritise follow-ups by payment status.","We help banking teams group accounts by days overdue, track promises to pay and identify exceptions that need review. Discuss your reporting and authorisation requirements before sharing data."),
("Field Recovery","map-pin","Arrange authorised in-person follow-ups when remote contact is insufficient.","We discuss whether a visit is appropriate, agree on a permitted time and location and document the outcome. Account details should remain private between authorised parties."),
("Tele-calling for Recovery","headset","Follow up on missed payments by phone and record agreed next steps.","We help plan payment reminders, verify the person before discussing balances and record payment commitments or disputes for the next review."),
("Skip Tracing","search","Review outdated contact details to reconnect with an account holder.","We first review your authority to request a search and the last verified contact information. Any potential match needs verification before an account can be discussed."),
("Asset Tracing","files","Assess available ownership records to inform recovery decisions.","We help organise lawfully available records and identify gaps in ownership information. A possible match does not establish ownership or give a right to seize property."),
("Legal and Negotiation Support for Debt Recovery","scale","Prepare case records and negotiation options for disputed debts.","We help compile agreements, correspondence and a chronology of the dispute for discussions with the other party or your lawyer. Consult qualified counsel for legal opinions or court proceedings."),
("Advice Before Settling a Debt","messages-square","Review a borrower’s settlement proposal before your bank decides.","We organise the payment history, proposed dates and any disputed amounts for your team. Your bank decides whether to accept, decline or request revised terms."),
("Debt Negotiation for Waivers","handshake","Discuss requests to reduce interest, penalties or other outstanding charges.","We record the borrower’s request and separate principal, interest and fees. We discuss only the options your bank authorises and refer exceptions to your team.")
]
slugs='debt-collection-and-recovery consumer-debt-collection commercial-b2b-debt-collection corporate-recovery loan-recovery banking-receivables-management field-recovery tele-calling-for-recovery skip-tracing asset-tracing legal-and-negotiation-support debt-settlement-advice debt-negotiation-for-waivers'.split()
urls=['/services/'+s+'/' for s in slugs]
base='https://skilledassociates.com'
ga_id='G-C7RWP4EGWT'
pages=[]
def icon(i):
    return f'<svg aria-hidden="true"><use href="/assets/icons.svg#{i}"/></svg>'
arrow=icon('arrow-right')
logo='<a href="/"><img src="/images/logo.png" alt="Skilled Associates" width="3330" height="1254" style="height:auto"></a>'
phone=f'<a class="phone" href="tel:+918660690253">{icon("phone")} +91 86606 90253</a>'
contact=f'<a class="btn red" href="/contact/">Contact Us {icon("arrow-up-right")}</a>'
address='19/3-4, YES Complex, Opp. Navodaya School,<br>Dinnur Main Road, RT Nagar Post,<br>Bangalore, Karnataka 560032, India'
nav={'/':'Home','/services/':'Services','/about/':'About Us','/faq/':'FAQs'}
cards=[f'<a class="card" href="{url}"><span>{icon(i)}</span>{icon("arrow-up-right")}<h3>{t}</h3><p>{d}</p></a>' for url,(t,i,d,_) in zip(urls,services)]
email='<a class="email" href="mailto:info@skilledassociates.com">info@skilledassociates.com</a>'
business={'email':'info@skilledassociates.com','@context':'https://schema.org','@type':'LocalBusiness','name':'Skilled Associates','url':base+'/','telephone':'+918660690253','logo':base+'/images/logo.png','address':{'@type':'PostalAddress','streetAddress':address.split('<br>Bangalore')[0].replace('<br>',' '),'addressLocality':'Bangalore','addressRegion':'KA','addressCountry':'IN','postalCode':'560032'}}
policies=json.loads(Path('policies.json').read_text())
policy_links = ''.join(f'<a href="/{slug}/">{escape(policies[slug]["title"])}</a>'
                       for slug in ('grievance-redressal', 'privacy-policy'))

def finance_strip():
    template = Path('components/finance-strip.html').read_text()
    group = Path('components/finance-group.html').read_text()
    return template.format(primary=group.format(hidden=''),
                           duplicate=group.format(hidden=' aria-hidden="true"'))

def page(path,title,desc,body):
    pages.append(path)
    stylesheets = ['/style.css']
    if 'class="finance-strip"' in body:
        stylesheets.append('/assets/finance-strip.css')
    if path == '/':
        # Discover the CSS background before rendering and avoid two blocking requests.
        styles = '<link rel="preload" as="image" href="/images/tower.webp" fetchpriority="high">'
        styles += ''.join(f'<style>{Path("." + url).read_text()}</style>' for url in stylesheets)
    else:
        styles = ''.join(f'<link rel="stylesheet" href="{url}">' for url in stylesheets)
    folder=Path('.'+path)
    folder.mkdir(parents=True,exist_ok=True)
    links=''.join(f'<a href="{u}" class="{"active" if path==u or u=="/services/" and path in urls else ""}">{n}</a>' for u,n in nav.items())
    schema=business if path not in urls else {'@context':'https://schema.org','@type':'Service','name':services[urls.index(path)][0],'description':desc,'provider':business,'url':base+path}
    card = base + '/images/social/' + (path.strip('/').split('/')[-1] or 'home') + '.jpg'
    title=escape(title)+' | Skilled Associates'
    (folder/'index.html').write_text(f'''<!doctype html>
<html lang="en-IN"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preload" href="/assets/dm.woff2" as="font" type="font/woff2" crossorigin="anonymous">
<script async src="https://www.googletagmanager.com/gtag/js?id={ga_id}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag() {{ dataLayer.push(arguments); }}
  gtag('js', new Date());
  gtag('config', '{ga_id}');
</script>
<title>{title}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{base+path}"><meta property="og:title" content="{title}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Skilled Associates">
<meta property="og:locale" content="en_IN">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{card}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{card}">
<meta name="twitter:image:alt" content="{title}">
<meta property="og:url" content="{base+path}">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
{styles}<script defer src="/site.js"></script>
<script type="application/ld+json">{json.dumps(schema)}</script></head>
<body><header><div class="wrap bar">{logo}<nav id="nav">{links}</nav>{phone}{contact}
<button aria-label="Toggle navigation" aria-expanded="false" aria-controls="nav">{icon('menu')}{icon('x')}</button></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><h3>Skilled Associates</h3>{address}</div><div>{links}</div><div><a href="/services/">Services</a><a href="{urls[4]}">Loan recovery</a><a href="{urls[2]}">B2B collections</a><a href="{urls[11]}">Settlement advice</a></div><div>{phone}{email}<a href="/contact/">Contact Us {arrow}</a></div></div>
<div class="wrap policies"><a href="/legal-compliance/"><strong>Legal &amp; Compliance</strong></a>{policy_links}</div></footer>
</body></html>''')

photo_alt = {
    'consultation': 'Two professionals reviewing paperwork across a desk',
    'about': 'Four colleagues gathered around a laptop',
    'faq': 'Open notebook and pen beside a coffee cup',
    'debt-collection-and-recovery': 'Calculator and receipts beside a handwritten payment ledger',
    'consumer-debt-collection': 'Woman checking her phone while holding a statement',
    'commercial-b2b-debt-collection': 'Two warehouse staff reviewing an invoice',
    'corporate-recovery': 'Business representatives meeting in a conference room',
    'loan-recovery': 'Loan schedule beside a model house, keys and calculator',
    'banking-receivables-management': 'Analyst reviewing financial charts on a monitor',
    'field-recovery': 'Field representative carrying a folder outside a building',
    'tele-calling-for-recovery': 'Telephone representative wearing a headset',
    'skip-tracing': 'Staff member checking correspondence in a mail sorting cabinet',
    'asset-tracing': 'Excavators lined up in an equipment yard',
    'legal-and-negotiation-support': 'Legal files and a balance scale on a desk',
    'debt-settlement-advice': 'Two people reading a document beside a calculator',
    'debt-negotiation-for-waivers': 'Two people shaking hands over paperwork',
}

def intro(label,title,copy,photo=None):
    photo=photo or {'Our Services':'consultation','About Us':'about','Frequently Asked Questions':'faq','Contact Us':'contact'}[title]
    width, height = (1200, 800) if photo == 'consultation' else (744, 488)
    return f'<section class="banner"><div class="wrap"><div><small>{label}</small><h1>{title}</h1><p>{copy}</p></div><img src="/images/{photo}.webp" alt="{photo_alt[photo]}" width="{width}" height="{height}"></div></section>'
def detail(text):
    return f'<section class="wrap detail"><h2>How we can help</h2><p>{text}</p>{contact} <a class="more" href="/services/">All services {arrow}</a></section>'
faq=[
('Who does Skilled Associates work for?','Banks are our clients. We follow up on assigned accounts on their behalf. If you are a borrower seeking a settlement, contact your bank directly.'),
('Can you help with unpaid business invoices?','Yes. We help banks review overdue invoices linked to commercial facilities. Purchase orders and delivery confirmations can help establish what is owed.'),
('Can you guarantee a waiver or recovery?','No. Outcomes depend on the account, supporting documents and the parties involved. Only the bank can approve a waiver.'),
('Where is your office?',address)]
questions=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)
audiences=[('Banking receivables',5,'Organise overdue accounts, track missed instalments and plan borrower follow-ups.'),
           ('Commercial lending',2,'Review invoice disputes that affect repayment on business accounts.'),
           ('Settlement reviews',11,'Compare borrower proposals with outstanding dues before a bank decision.')]
paths=''.join(f'<a href="{urls[n]}"><strong>{label} {icon("arrow-up-right")}</strong><p>{copy}</p></a>' for label,n,copy in audiences)
approach=f"""
<section class="audience"><div class="wrap split">
<img src="/images/consultation.webp" alt="Two professionals reviewing paperwork" width="1200" height="800" loading="lazy">
<div><small>Our experience</small><h2>How we support banks</h2>{paths}</div>
</div></section>
<section class="wrap process"><small>Our approach</small><h2>How recovery works</h2>
<ol>
<li><h3>Review the account</h3><p>We start with the agreement, payment history and any disputed charges to understand what remains unpaid.</p></li>
<li><h3>Discuss the balance</h3><p>We discuss the overdue amount with the authorised parties and clarify any difference in their records.</p></li>
<li><h3>Agree on next steps</h3><p>We help document payment terms or identify what needs further review if a dispute remains open.</p></li>
</ol><a class="more" href="/about/">About Skilled Associates {arrow}</a></section>"""
closing=f"""<section class="closing"><div class="wrap"><div><h2>Discuss your bank’s needs</h2><p>Call our RT Nagar office in Bangalore to talk through your options.</p></div>{contact}</div></section>"""
page('/','Debt Recovery Agency in Bangalore','Skilled Associates provides debt collection, loan recovery, field recovery and receivables management services for banks in Bangalore.',f'''
<section class="hero"><div class="wrap">
<small>Bangalore, India</small>
<h1>Recovering Dues<span>.</span><br>Restoring Trust<span>.</span></h1>
<p>Debt collection and recovery services for banks in Bangalore.</p>
<div class="actions"><a class="btn" href="/services/">Explore Services {arrow}</a><a class="btn outline" href="tel:+918660690253">{icon("phone")} Call Us</a></div>
</div></section>
{finance_strip()}
<section class="wrap listing"><small>What we do</small><div class="row"><h2>Our Services</h2><a class="more" href="/services/">All 13 services {icon('arrow-up-right')}</a>
<button aria-label="Previous services">{icon('arrow-left')}</button><button aria-label="Next services">{arrow}</button></div>
<div class="rail">{''.join(cards)}</div></section>
{approach}
<section class="answers"><div class="wrap split"><div><small>FAQs</small><h2>Common questions</h2></div><div>{questions}</div></div></section>
{closing}''')
page('/services/','Debt Collection Services for Banks in Bangalore','Explore all 13 debt recovery, receivables management, tracing and negotiation services offered by Skilled Associates in Bangalore.',intro('Skilled Associates','Our Services','Explore recovery services for your bank’s retail and commercial portfolios.')+'<div class="grid wrap">'+''.join(cards)+'</div>')
guides=json.loads(Path('guides.json').read_text())
service_titles = {
    'commercial-b2b-debt-collection': 'B2B Debt Collection in Bangalore',
    'legal-and-negotiation-support': 'Legal Support for Debt Recovery in Bangalore',
    'debt-settlement-advice': 'Debt Settlement Advice for Banks',
    'debt-negotiation-for-waivers': 'Debt Waiver Negotiation for Banks',
    'tele-calling-for-recovery': 'Debt Recovery Calling Services in Bangalore',
    'banking-receivables-management': 'Receivables Management for Banks',
    'loan-recovery': 'Loan Recovery for Banks in Bangalore',
}
for slug,url,(title,i,desc,text) in zip(slugs,urls,services):
    heading,lead,example,items,q1,a1,q2,a2,related=guides[slug]
    checks=''.join(f'<li>{item}</li>' for item in items)
    links=''.join(cards[n] for n in related)
    body=f"""
    <div class="service">
    {intro('<a href="/services/">Our services</a> / Bangalore',title,desc,slug)}
    <div class="wrap overview">
      <article><small>How we support banks</small><h2>{heading}</h2>
        <p>{lead}</p><p>{text}</p>
        <div class="example"><strong>{icon('files')} A practical example</strong><p>{example}</p></div>
      </article>
      <aside><span>{icon(i)}</span><h3>What to prepare</h3><ul>{checks}</ul>
        <p>For the first call, describe your bank’s requirements. Please keep borrower data out of email.</p>
        {contact}{email}
      </aside>
    </div>
    <section class="answers"><div class="wrap split"><div><small>FAQs</small><h2>Common questions</h2></div>
    <div><details><summary>{q1}</summary><p>{a1}</p></details>
    <details><summary>{q2}</summary><p>{a2}</p></details></div></div></section>
    <section class="wrap related"><div class="row"><h2>Related services</h2><a class="more" href="/services/">All services {arrow}</a></div>
    <div class="pair">{links}</div></section>
    {closing}</div>"""
    page(url, service_titles.get(slug, title+' in Bangalore'),
         desc+' Skilled Associates supports bank recovery teams in Bangalore.', body)
page('/about/','About Our Bangalore Debt Recovery Agency','Meet Skilled Associates, a debt collection and recovery business based in RT Nagar, Bangalore.',intro('Skilled Associates','About Us','Based in RT Nagar, Bangalore, we support banks with collections across retail and commercial loan portfolios.')+detail('We work on behalf of banks to reconcile accounts and follow up on missed payments by phone or in person. We document borrower proposals for the bank’s review. The bank makes all settlement and waiver decisions.')+finance_strip()+approach[approach.index('<section class="wrap process"'):])
page('/faq/','Bank Debt Recovery FAQs','Find out how to prepare for a debt recovery enquiry, discuss unpaid invoices and understand waiver decisions.',intro('FAQs','Frequently Asked Questions','Common questions about recovery and settlement.')+'<section class="wrap detail">'+questions+contact+'</section>')
options=''.join(f'<option>{escape(service[0])}</option>' for service in services)
enquiry=f"""
<img class="contact-photo wrap" src="/images/contact.webp" alt="Office telephone on a reception desk" width="744" height="488">
<section class="wrap contact-grid">
<form id="enquiry" method="post" action="/api/enquiry">
<small>Bank enquiries</small><h1>Contact Us</h1>
<p>Tell us about your bank’s recovery needs. Please leave out borrower names, account numbers and other sensitive information.</p>
<div class="fields">
<label>Full name<input name="name" autocomplete="name" required maxlength="100"></label>
<label>Bank or organisation<input name="bank" autocomplete="organization" required maxlength="150"></label>
<label>Work email<input type="email" name="email" autocomplete="email" required maxlength="254"></label>
<label>Phone number (optional)<input type="tel" name="phone" autocomplete="tel" pattern="(?:[ +\\(\\)\\-]*[0-9]){{7,}}[ +\\(\\)\\-]*" maxlength="24" title="Enter at least 7 digits, optionally with spaces, plus, brackets or hyphens"></label>
</div>
<label>Service<select name="service"><option>General enquiry</option>{options}<option>Other</option></select></label>
<label>Message<textarea name="message" rows="4" maxlength="1000" required></textarea></label>
<input hidden name="website" tabindex="-1" autocomplete="off">
<p class="notice">We’ll use your details to respond to this enquiry. <a href="/privacy-policy/">Privacy Policy</a></p>
<button class="btn red" type="submit">Send enquiry {arrow}</button>
<p id="status" role="status"></p>
</form>
<aside><div><h2>Speak with us</h2>{phone}{email}
<h3>Office address</h3><p>{address}</p>
<a class="more" href="https://www.google.com/maps/search/?api=1&amp;query=19%2F3-4+YES+Complex+Opp+Navodaya+School+Dinnur+Main+Road+RT+Nagar+Bangalore+560032">{icon('map-pin')} Get directions</a></div></aside>
</section><script defer src="/enquiry.js"></script>"""
page('/contact/','Contact Us in Bangalore','Contact Skilled Associates about bank recovery services in Bangalore. Send an enquiry or call +91 8660690253.',enquiry)
policy_icons = {
    'privacy-policy': 'shield-check',
    'terms-and-conditions': 'files',
    'code-of-conduct': 'handshake',
    'fair-recovery-practices': 'scale',
    'grievance-redressal': 'messages-square',
}
policy_cards = ''.join(f"""
    <a class="card" href="/{slug}/">
      <span>{icon(policy_icons[slug])}</span>
      <h2>{escape(item['title'])}</h2>
      <p>{escape(item['intro'])}</p>
      <div class="more">Read more {arrow}</div>
    </a>""" for slug, item in policies.items())
overview = 'Read our policies on privacy, website use and recovery practices, or find out how to raise a concern.'
page('/legal-compliance/', 'Legal & Compliance', overview, f"""
<section class="policy-heading"><div class="wrap">
  <small>Skilled Associates</small>
  <h1>Legal &amp; Compliance</h1><p>{overview}</p>
</div></section>
<div class="wrap grid policy-cards">{policy_cards}</div>""")

for slug, policy in policies.items():
    sections = ''.join(f'<section><h2>{heading}</h2><p>{copy}</p></section>'
                       for heading, copy in policy['sections'])
    page(f'/{slug}/', policy['title'], policy['intro'], f"""
    <div class="policy-heading"><div class="wrap">
      <small><a href="/legal-compliance/">Legal &amp; Compliance</a> · Draft for review</small>
      <h1>{escape(policy['title'])}</h1><p>{policy['intro']}</p>
    </div></div>
    <div class="wrap policy-layout">
      <article>{sections}</article>
      <aside><h2>Skilled Associates</h2>{phone}{email}<p>{address}</p></aside>
    </div>""")

Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{base+p}</loc></url>\n' for p in pages)+'</urlset>')
Path('robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')

def write_llms():
    lines = [
        f"# {business['name']}", "",
        "> Skilled Associates provides debt collection and recovery services for banks in Bangalore, India.", "",
        "Skilled Associates works on behalf of banks. Only the bank can approve a settlement, waiver or revised repayment schedule.", "",
        f"Office: {address.replace('<br>', ' ')}",
        f"Phone: {business['telephone']}",
        f"Email: {business['email']}", "",
        "## Company and enquiries", "",
        f"- [Home]({base}/): Overview of recovery services and the collection process.",
        f"- [About us]({base}/about/): How Skilled Associates supports bank recovery teams.",
        f"- [FAQs]({base}/faq/): Common questions about recovery and settlement.",
        f"- [Contact us]({base}/contact/): Bank enquiry form and office directions. Do not submit borrower details or account numbers.",
        "", "## Services", "",
        f"- [Service directory]({base}/services/): Browse all recovery services.",
    ]
    for url, (title, _, description, _) in zip(urls, services):
        lines.append(f"- [{title}]({base}{url}): {description}")
    lines.extend(["", "## Legal and compliance", "",
                  f"- [Legal and compliance]({base}/legal-compliance/): Directory of policies currently marked as drafts for review."])
    for slug, policy in policies.items():
        lines.append(f"- [{policy['title']}]({base}/{slug}/): {policy['intro']}")
    Path('llms.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')

write_llms()


def write_ard():
    manifest = {
        "specVersion": "0.9",
        "entries": [{
            "identifier": "urn:air:skilledassociates:website:directory",
            "displayName": "Skilled Associates services and policies",
            "type": "application/agent-skills+md",
            "url": f"{base}/.well-known/skills/skilled-associates/SKILL.md",
            "representativeQueries": [
                "What debt recovery services does Skilled Associates offer banks?",
                "Where can I find the fair recovery practices and grievance policy?",
                "How can I contact Skilled Associates in Bangalore?",
            ],
        }],
    }
    directory = Path('.well-known')
    directory.mkdir(exist_ok=True)
    # Discovery clients check both paths and compare their contents.
    content = json.dumps(manifest, indent=2) + '\n'
    for filename in ('ai-catalog.json', 'ard.json'):
        (directory / filename).write_text(content, encoding='utf-8')


write_ard()
