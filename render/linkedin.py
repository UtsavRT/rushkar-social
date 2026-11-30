import asyncio, sys
from playwright.async_api import async_playwright
CSS = """
*{box-sizing:border-box;margin:0}
body{width:1200px;height:1500px;font-family:'DejaVu Sans',Arial,sans-serif;background:#0d1f3c;color:#fff;position:relative;overflow:hidden}
.bg{position:absolute;inset:0;background:radial-gradient(900px 700px at 85% 10%,#2b5797 0,transparent 60%),radial-gradient(700px 600px at 0% 100%,#173a6e 0,transparent 60%),#0d1f3c}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:60px 60px}
.wrap{position:relative;padding:90px 90px 0}
.tag{display:inline-block;background:#4cc2ff;color:#0d1f3c;font-weight:700;font-size:26px;padding:10px 22px;border-radius:40px}
h1{font-size:84px;line-height:1.05;margin:34px 0 22px;font-weight:800;letter-spacing:-1px}
h1 b{color:#4cc2ff}
.sub{font-size:34px;line-height:1.4;color:#c9d6ec;max-width:960px}
.list{margin-top:50px;display:grid;gap:22px}
.item{display:flex;gap:24px;align-items:flex-start;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:26px 30px}
.n{flex:none;width:58px;height:58px;border-radius:16px;background:#2b5797;display:grid;place-items:center;font-weight:800;font-size:28px;color:#fff;border:2px solid #4cc2ff}
.item h3{font-size:34px;margin-bottom:6px}
.item p{font-size:26px;color:#b9c7df;line-height:1.35}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:50px}
.stat{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:30px}
.stat b{display:block;font-size:64px;color:#4cc2ff;line-height:1}
.stat span{font-size:28px;color:#c9d6ec}
.foot{position:absolute;left:0;right:0;bottom:0;height:150px;background:#fff;color:#0d1f3c;display:flex;align-items:center;justify-content:space-between;padding:0 90px}
.logo{font-size:40px;font-weight:800;color:#2b5797}.logo small{display:block;font-size:22px;color:#556;font-weight:600}
.cta{background:#2b5797;color:#fff;font-size:28px;font-weight:700;padding:20px 34px;border-radius:14px}
"""
async def render(name, body):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1200,"height":1500})
        await pg.set_content(f"<html><head><style>{CSS}</style></head><body><div class=bg></div><div class=grid></div>{body}</body></html>")
        await pg.screenshot(path=name, type="jpeg", quality=92)
        await b.close()
FOOT = '<div class=foot><div class=logo>Rushkar Technology<small>rushkar.com • Ahmedabad, India</small></div><div class=cta>Book a free consultation →</div></div>'
posts = {
"post1_maui.jpg": '''<div class=wrap><span class=tag>Xamarin → .NET MAUI</span>
<h1>Still on <b>Xamarin?</b><br>Your app is running on borrowed time.</h1>
<p class=sub>Microsoft ended Xamarin support in May 2024. Here's how we move apps to .NET MAUI safely:</p>
<div class=list>
<div class=item><div class=n>1</div><div><h3>Audit</h3><p>Map every screen, plugin and third-party library.</p></div></div>
<div class=item><div class=n>2</div><div><h3>Migrate in sprints</h3><p>Shared code first, then UI — two-week sprints, no big-bang rewrite.</p></div></div>
<div class=item><div class=n>3</div><div><h3>Test on real devices</h3><p>Android + iOS QA before every release.</p></div></div>
<div class=item><div class=n>4</div><div><h3>Ship & support</h3><p>Store release plus 3 months of free bug fixes.</p></div></div>
</div></div>'''+FOOT,
"post2_hire.jpg": '''<div class=wrap><span class=tag>Hire .NET Developers</span>
<h1>Your dedicated<br><b>.NET team</b> in days,<br>not months.</h1>
<p class=sub>Senior .NET, Azure & AWS developers who work in your time zone, on your tools.</p>
<div class=stats>
<div class=stat><b>$12/hr</b><span>hourly hiring, from</span></div>
<div class=stat><b>120+</b><span>in-house team</span></div>
<div class=stat><b>ISO 27001</b><span>& CMMI Level 3</span></div>
<div class=stat><b>Since 2016</b><span>Microsoft partner</span></div>
</div>
<div class=list style="margin-top:34px">
<div class=item><div class=n>✓</div><div><h3>Full-time dedicated developers</h3><p>40 hrs/week, direct communication on Teams.</p></div></div>
</div></div>'''+FOOT,
"post3_ai.jpg": '''<div class=wrap><span class=tag>AI + .NET</span>
<h1>Add an <b>AI assistant</b><br>to your existing .NET app.</h1>
<p class=sub>No rebuild needed. A practical path we follow with clients:</p>
<div class=list>
<div class=item><div class=n>1</div><div><h3>Pick one use case</h3><p>Support answers, document search or report summaries.</p></div></div>
<div class=item><div class=n>2</div><div><h3>Connect your data (RAG)</h3><p>Your manuals, tickets and DB — kept private and secure.</p></div></div>
<div class=item><div class=n>3</div><div><h3>Plug into your app</h3><p>A chat panel or API inside your current ASP.NET / .NET Core app.</p></div></div>
<div class=item><div class=n>4</div><div><h3>Measure & improve</h3><p>Track answer quality and time saved every sprint.</p></div></div>
</div></div>'''+FOOT,
}
async def main():
    for k,v in posts.items(): await render(k,v)
asyncio.run(main())
