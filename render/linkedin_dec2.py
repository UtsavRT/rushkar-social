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
"post4_questions.jpg": '''<div class=wrap><span class=tag>Hiring Guide</span>
<h1>5 questions to ask<br>before you hire an<br><b>offshore .NET team</b></h1>
<div class=list>
<div class=item><div class=n>1</div><div><h3>Who exactly will work on my project?</h3><p>Ask for profiles — and an interview with them.</p></div></div>
<div class=item><div class=n>2</div><div><h3>How will we communicate?</h3><p>Daily updates, shared tools, overlapping hours.</p></div></div>
<div class=item><div class=n>3</div><div><h3>Who owns the code?</h3><p>It should be you — from the first commit.</p></div></div>
<div class=item><div class=n>4</div><div><h3>How is my data protected?</h3><p>Look for ISO 27001 and signed NDAs.</p></div></div>
<div class=item><div class=n>5</div><div><h3>What happens after launch?</h3><p>Bug-fix warranty and ongoing support.</p></div></div>
</div></div>'''+FOOT,
"post5_dotnet10.jpg": '''<div class=wrap><span class=tag>.NET Upgrade</span>
<h1><b>.NET 8 & 9</b> support<br>ended on 10 Nov 2026.</h1>
<p class=sub>No more security patches. .NET 10 (LTS) is supported until November 2028.</p>
<div class=stats>
<div class=stat><b>.NET 8</b><span>LTS · ended 10 Nov 2026</span></div>
<div class=stat><b>.NET 9</b><span>STS · ended 10 Nov 2026</span></div>
<div class=stat style="grid-column:span 2"><b>.NET 10 LTS</b><span>supported until November 2028 — the safe target</span></div>
</div>
<div class=list style="margin-top:30px"><div class=item><div class=n>✓</div><div><h3>Free upgrade check</h3><p>We review your app and estimate the move to .NET 10.</p></div></div></div>
</div>'''+FOOT,
"post6_team.jpg": '''<div class=wrap><span class=tag>Dedicated Team</span>
<h1>A complete<br><b>product team</b><br>without the hiring.</h1>
<p class=sub>One monthly price. One team that plans, builds, tests and ships with you.</p>
<div class=stats>
<div class=stat><b>1</b><span>Project Manager</span></div>
<div class=stat><b>1</b><span>Tech Lead</span></div>
<div class=stat><b>3</b><span>Developers</span></div>
<div class=stat><b>$10K</b><span>per month, all-inclusive</span></div>
</div>
<div class=list style="margin-top:30px"><div class=item><div class=n>✓</div><div><h3>Two-week sprints, demo every sprint</h3><p>You see working software — not just status reports.</p></div></div></div>
</div>'''+FOOT,
"post7_sprint.jpg": '''<div class=wrap><span class=tag>How We Work</span>
<h1>Inside a <b>two-week<br>sprint</b> at Rushkar</h1>
<div class=list>
<div class=item><div class=n>1</div><div><h3>Day 1 · Plan</h3><p>We agree the goals and stories with you.</p></div></div>
<div class=item><div class=n>2</div><div><h3>Every day · Update</h3><p>A short written update on Teams — done, next, blockers.</p></div></div>
<div class=item><div class=n>3</div><div><h3>Continuous · Test</h3><p>QA tests each feature as it is built.</p></div></div>
<div class=item><div class=n>4</div><div><h3>Day 10 · Demo</h3><p>You see and try working software.</p></div></div>
<div class=item><div class=n>5</div><div><h3>Retro</h3><p>What to keep, what to improve next sprint.</p></div></div>
</div></div>'''+FOOT,
"post8_xmas.jpg": '''<div class=wrap style="text-align:center;padding-top:200px"><span class=tag>Season's Greetings</span>
<h1 style="font-size:110px;margin-top:60px">Merry<br><b>Christmas</b></h1>
<p class=sub style="margin:30px auto 0;font-size:40px">Thank you to every client and partner<br>who built with us in 2026.</p>
<p class=sub style="margin:60px auto 0;font-size:30px;color:#4cc2ff">— Team Rushkar</p>
</div>'''+FOOT,
"post9_trends.jpg": '''<div class=wrap><span class=tag>Looking Ahead</span>
<h1>What our clients are<br>planning for <b>2027</b></h1>
<p class=sub>The topics coming up most in our project calls:</p>
<div class=list>
<div class=item><div class=n>1</div><div><h3>AI assistants & agents</h3><p>Inside existing apps, on their own data.</p></div></div>
<div class=item><div class=n>2</div><div><h3>Upgrading to .NET 10</h3><p>Moving off .NET 8, 9 and older .NET Framework.</p></div></div>
<div class=item><div class=n>3</div><div><h3>Cloud cost control</h3><p>Right-sizing Azure and AWS bills.</p></div></div>
<div class=item><div class=n>4</div><div><h3>Xamarin to .NET MAUI</h3><p>Finishing long-delayed mobile migrations.</p></div></div>
</div></div>'''+FOOT,
"post10_newyear.jpg": '''<div class=wrap style="text-align:center;padding-top:200px"><span class=tag>Happy New Year</span>
<h1 style="font-size:150px;margin-top:50px"><b>2027</b></h1>
<p class=sub style="margin:30px auto 0;font-size:40px">New year, new product?<br>Let's build it together.</p>
<p class=sub style="margin:50px auto 0;font-size:30px;color:#4cc2ff">Free consultation · Clear estimate · Team ready in days</p>
</div>'''+FOOT,
}
async def main():
    for k,v in posts.items(): await render("dec/"+k,v)
asyncio.run(main())
