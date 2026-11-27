"""Rebuild docs/index.html from the model.  python src/build_docs.py"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import funnel as F  # noqa: E402
import segments as S  # noqa: E402

OUT = ROOT / "docs" / "index.html"
REPO = "https://github.com/f20220970-debug/kaho-genz-growth"


def main() -> int:
    stig = S.stigma_framing()
    comp = S.real_competitor()
    trap = F.cheap_install_trap()
    be = F.breakeven_paid_rate()
    lever = F.registration_lever()

    chan_rows = "".join(
        f"<tr{' class=hi' if c.name.startswith('Creator') else ''}>"
        f"<td>{c.name}</td><td class='n'>₹{c.cpi_inr:,.0f}</td>"
        f"<td class='n'>₹{c.cac_inr:,.0f}</td>"
        f"<td class='n'>{F.breakeven_paid_rate(c)['breakeven_week1_paid_rate'] * 100:.2f}%</td></tr>"
        for c in sorted(F.CHANNELS, key=lambda c: c.cac_inr))

    seg_rows = "".join(
        f"<div class='panel'><h3>{s.name}</h3>"
        f"<p class='who'>{s.who}</p>"
        f"<p><strong>Moment:</strong> {s.moment}</p>"
        f"<p><strong>Barrier:</strong> {s.barrier}</p>"
        f"<p class='say'>&ldquo;{s.message}&rdquo;</p>"
        f"<p class='note'><strong>Evidence:</strong> {s.evidence}.<br>"
        f"<strong>Do not say:</strong> {s.do_not_say}</p></div>"
        for s in S.SEGMENTS)

    html = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kaho Growth Teardown</title>
<style>
:root{{--bg:#fbfaf9;--panel:#fff;--ink:#17171a;--muted:#6a6a72;--line:#e7e4e0;
  --accent:#5b4bd6;--warn:#c2410c;--rule:#dcd8d3}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{
  --bg:#131318;--panel:#1c1c23;--ink:#eceaf0;--muted:#9b99a3;--line:#2b2b35;
  --accent:#a99cf5;--warn:#f0894f;--rule:#33333f}}}}
:root[data-theme="dark"]{{--bg:#131318;--panel:#1c1c23;--ink:#eceaf0;--muted:#9b99a3;
  --line:#2b2b35;--accent:#a99cf5;--warn:#f0894f;--rule:#33333f}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.65 ui-sans-serif,-apple-system,"Segoe UI",Inter,system-ui,sans-serif}}
.wrap{{max-width:880px;margin:0 auto;padding:48px 16px 80px}}
h1{{font-size:clamp(1.7rem,4.5vw,2.4rem);line-height:1.15;margin:0 0 8px;letter-spacing:-.025em}}
h2{{font-size:1.15rem;margin:46px 0 6px;letter-spacing:-.01em}}
h3{{font-size:1rem;margin:0 0 2px}}
.sub{{color:var(--muted);margin:0 0 6px}}
.lede{{color:var(--muted);max-width:62ch;margin:0 0 26px}}
.panel{{background:var(--panel);border:1px solid var(--line);border-radius:12px;
  padding:18px 20px;margin:14px 0;overflow-x:auto}}
.flag{{border-left:3px solid var(--warn)}}
.who{{color:var(--muted);font-size:.9rem;margin:0 0 10px}}
.say{{border-left:2px solid var(--accent);padding-left:12px;font-size:1.02rem}}
.kpis{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));margin:24px 0}}
.kpi{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px}}
.kpi .n{{font-size:1.5rem;font-weight:650;letter-spacing:-.02em;font-variant-numeric:tabular-nums}}
.kpi .l{{color:var(--muted);font-size:.82rem;margin-top:2px}}
table{{width:100%;border-collapse:collapse;font-size:.9rem;font-variant-numeric:tabular-nums}}
th,td{{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);white-space:nowrap}}
td.n{{text-align:right}}
th{{color:var(--muted);font-weight:600;font-size:.76rem;text-transform:uppercase;letter-spacing:.05em}}
tbody tr:last-child td{{border-bottom:none}}
tr.hi td{{color:var(--warn);font-weight:600}}
.note{{font-size:.85rem;color:var(--muted);max-width:64ch}}
a{{color:var(--accent)}}
</style></head><body><div class="wrap">

<h1>Kaho: who it&rsquo;s for, and what I&rsquo;d test before spending</h1>
<p class="sub">Positioning &middot; creative briefs &middot; acquisition arithmetic</p>
<p class="lede">Built for a Marketing Lead application, from published research on
Indian youth and mental health, before any access to Kaho&rsquo;s own data. Every
figure is cited or labelled an assumption with its tested range.</p>

<div class="kpis">
  <div class="kpi"><div class="n">{stig['ratio']}&times;</div><div class="l">social stigma over self-stigma</div></div>
  <div class="kpi"><div class="n">{comp['multiple']}&times;</div><div class="l">chatbot use over mental-health-app use</div></div>
  <div class="kpi"><div class="n">{trap['yet_cac_higher_by_pct']:.0f}%</div><div class="l">higher CAC on the cheapest installs</div></div>
  <div class="kpi"><div class="n">{lever['cac_reduction_pct']}%</div><div class="l">CAC cut from the sign-up lever alone</div></div>
</div>

<h2>1. The competitor is ChatGPT, not a therapy app</h2>
<div class="panel flag">
<p><strong>{comp['used_general_chatbot_pct']:.0f}%</strong> of Indian adolescents have used a chatbot for a
personal problem. <strong>{comp['used_mental_health_app_pct']}%</strong> have used a mental health app &mdash;
<strong>{comp['multiple']}&times; fewer</strong> &mdash; and {comp['found_chatbot_helpful_pct']:.0f}% of the chatbot users found it helpful.</p>
<p class="note">So the category framing &mdash; &ldquo;therapy is expensive, here is an affordable
alternative&rdquo; &mdash; aims at the wrong incumbent. The creative problem is narrow and
answerable: <strong>why not just ask ChatGPT?</strong> Kaho already has the answer
(built with therapists, challenges you, remembers you); it just isn&rsquo;t the first
three seconds of anything yet.</p>
</div>

<h2>2. The barrier is being seen, not feeling broken</h2>
<div class="panel flag">
<p><strong>{stig['social_stigma_pct']}%</strong> worried about others&rsquo; reactions to seeking therapy.
<strong>{stig['self_stigma_pct']}%</strong> would feel inadequate for needing it. Social stigma outweighs
self-stigma <strong>{stig['ratio']} to 1</strong>.</p>
<p class="note">Most category advertising addresses the {stig['self_stigma_pct']}% &mdash; destigmatising the
feeling. The larger barrier is logistical: no private room, no appointment you can
explain, nothing on a family bill. {S.RARELY_DISCUSS_WITH_FAMILY_PCT:.0f}% rarely or never discuss mental
health with family. <strong>Sell privacy and ordinariness, not recovery.</strong></p>
</div>

<h2>3. Sign-up is probably leaking more than creative is</h2>
<div class="panel">
<p>Anonymity is the most wanted feature (<strong>{S.WANT_ANONYMITY_PCT:.0f}%</strong>); privacy the top concern
(<strong>{S.PRIVACY_TOP_CONCERN_PCT:.0f}%</strong>). One study participant abandoned a mental health chatbot
mid-registration: <em>&ldquo;if it takes your phone number and email address, that feeling
of being anonymous goes away.&rdquo;</em></p>
<p class="note">Registration sits upstream of every rupee of media spend. Recovering 15 points
of sign-up drop-off cuts CAC by <strong>{lever['cac_reduction_pct']}%</strong> across every channel at once, at
zero media cost. Test it before buying more installs.</p>
</div>

<h2>&ldquo;The right users, not cheap installs&rdquo; &mdash; the arithmetic</h2>
<div class="panel">
<table><thead><tr><th>Channel</th><th class='n'>CPI</th><th class='n'>Cost per paying user</th>
<th class='n'>Breakeven week-1 paid rate</th></tr></thead><tbody>{chan_rows}</tbody></table>
</div>
<p class="note">The cheapest channel costs <strong>{trap['cpi_cheaper_by_x']}&times; less per install</strong> and
<strong>{trap['yet_cac_higher_by_pct']:.0f}% more per paying user</strong>. To merely tie, its CPI would have to fall to
₹{trap['cheap_cpi_needed_to_tie']} &mdash; another {trap['ie_must_be_cheaper_still_by_x']}&times; cheaper than it already is. Install price ranks
creatives in the wrong order, and it is the number dashboards show first.</p>
<p class="note"><strong>The uncomfortable part:</strong> against Kaho&rsquo;s disclosed <strong>2.0%</strong> week-1 paid
conversion, creator-led acquisition breaks even at <strong>{be['breakeven_week1_paid_rate'] * 100:.2f}%</strong> &mdash; a
{be['relative_lift_needed_pct']}% relative lift away. Partnerships clear it today; broad paid install needs
3.56% and is not close. Paid acquisition is at the edge of working, not comfortably
inside it, so the first job is the {be['relative_lift_needed_pct']:.0f}% &mdash; and the sign-up lever is worth more than
that on its own.</p>

<h2>Three segments</h2>
{seg_rows}

<p class="note" style="margin-top:40px">
Research: Dhanasekaran et al.,
<a href="https://arxiv.org/html/2503.08562v1">Designing Mental Health Chatbots for Adolescents in India</a>
(278 adolescents, 12 interviews); Youth Pulse Survey 2025 via
<a href="https://healthpolicy-watch.news/indias-youth-are-texting-chatbots-for-support-but-this-may-increase-their-social-isolation/">Health Policy Watch</a>.
Price and retention are my assumptions, and both move the answer more than creative quality does &mdash; see
<a href="{REPO}/blob/main/data/SOURCES.md">SOURCES.md</a>. &middot;
<a href="{REPO}/blob/main/reports/positioning_memo.md">Memo</a> &middot;
<a href="{REPO}/blob/main/reports/creative_briefs.md">Creative briefs</a> &middot;
<a href="{REPO}">Model and tests</a>
</p>
</div></body></html>"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html)
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
