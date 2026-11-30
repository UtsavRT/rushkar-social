import asyncio
from playwright.async_api import async_playwright
CSS = """
*{box-sizing:border-box;margin:0}
body{width:1200px;height:900px;font-family:'DejaVu Sans',Arial,sans-serif;background:#0d1f3c;color:#fff;position:relative;overflow:hidden}
.bg{position:absolute;inset:0;background:radial-gradient(800px 600px at 90% 0%,#2b5797 0,transparent 60%),radial-gradient(600px 500px at 0% 100%,#173a6e 0,transparent 60%),#0d1f3c}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:60px 60px}
.wrap{position:relative;height:780px;padding:0 80px;display:grid;grid-template-columns:1.25fr 1fr;gap:50px;align-items:center}
.tag{display:inline-block;background:#4cc2ff;color:#0d1f3c;font-weight:700;font-size:22px;padding:8px 20px;border-radius:40px}
h1{font-size:68px;line-height:1.08;margin:28px 0 22px;font-weight:800}
h1 b{color:#4cc2ff}
.sub{font-size:29px;line-height:1.4;color:#c9d6ec}
.side{display:grid;gap:18px;align-content:center}
.chip{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:22px 24px;font-size:27px;font-weight:600;display:flex;gap:14px;align-items:center}
.chip i{flex:none;width:34px;height:34px;border-radius:10px;background:#2b5797;border:2px solid #4cc2ff;display:grid;place-items:center;font-style:normal;font-size:18px}
.foot{position:absolute;left:0;right:0;bottom:0;height:120px;background:#fff;color:#0d1f3c;display:flex;align-items:center;justify-content:space-between;padding:0 80px}
.logo{font-size:34px;font-weight:800;color:#2b5797}.logo small{display:block;font-size:19px;color:#556;font-weight:600}
.cta{background:#2b5797;color:#fff;font-size:24px;font-weight:700;padding:16px 28px;border-radius:12px}
"""
FOOT='<div class=foot><div class=logo>Rushkar Technology<small>rushkar.com • SG Highway, Ahmedabad</small></div><div class=cta>{cta}</div></div>'
def card(tag,h1,sub,chips,cta="Free consultation →"):
    c="".join(f'<div class=chip><i>✓</i>{x}</div>' for x in chips)
    return f'<div class=wrap><div><span class=tag>{tag}</span><h1>{h1}</h1><p class=sub>{sub}</p></div><div class=side>{c}</div></div>'+FOOT.format(cta=cta)
P=[
("gmb01_custom.jpg",card("Ahmedabad • Since 2016","Custom <b>software</b> built for your business","Web apps, portals and enterprise systems — designed, built and supported by one in-house team.",["120+ in-house team","ISO 27001 & CMMI Level 3","Microsoft partner","3-month bug warranty"])),
("gmb02_hire.jpg",card("Hire .NET Developers","Dedicated <b>.NET developers</b> from $12/hr","Full-time developers who join your team, work your hours and use your tools.",["ASP.NET & .NET Core","Azure & AWS","40 hrs / week","Scale up in days"])),
("gmb03_maui.jpg",card("Xamarin → .NET MAUI","Move your <b>Xamarin app</b> before it breaks","Xamarin support ended in May 2024. We migrate apps sprint by sprint — no risky rewrite.",["Code & plugin audit","Two-week sprints","Android + iOS testing","Store release support"])),
("gmb04_mobile.jpg",card("Mobile Apps","<b>Android & iOS</b> apps people love to use","Native and cross-platform apps with secure backend, admin panel and APIs.",["Flutter & React Native","Native Android / iOS",".NET MAUI","App Store & Play Store launch"])),
("gmb05_ai.jpg",card("AI for Business","Your own <b>AI assistant</b>, trained on your data","Chatbots and smart search that answer from your documents, tickets and database.",["RAG chatbots","AI agents","Private & secure","Works with your current app"])),
("gmb06_web.jpg",card("Web & E-commerce","Websites that <b>bring enquiries</b>, not just visits","Fast, SEO-ready websites, web portals and online stores.",["Custom web apps","Shopify & WooCommerce","Admin panels & CMS","Mobile-friendly & fast"])),
("gmb07_cloud.jpg",card("Cloud & DevOps","Move to the <b>cloud</b> without the downtime","Planned migration, automated deployments and monitoring on Azure or AWS.",["Azure & AWS","CI/CD pipelines","Docker & Kubernetes","Cost optimisation"])),
("gmb08_qa.jpg",card("QA & Testing","Ship software that <b>just works</b>","Manual and automated testing on every release, before your users see a bug.",["Manual testing","Selenium & Cypress","Real-device testing","3-month bug warranty"])),
("gmb09_2027.jpg",card("Plan for 2027","Start <b>2027</b> with the right tech partner","Planning a new app, a migration or an AI project? Let's map it out together.",["Free consultation","Clear estimate","Milestone payments","Team ready in days"],cta="Talk to us →")),
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1200,"height":900})
        for n,body in P:
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body><div class=bg></div><div class=grid></div>{body}</body></html>")
            await pg.screenshot(path="dec/"+n,type="jpeg",quality=90)
        await b.close()
asyncio.run(main())
