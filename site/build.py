#!/usr/bin/env python3
"""ContractorRules static site. Reads data/ and writes dist/. Standard library only.

Usage: python3 site/build.py   (from the repo root)
"""
import html, json, shutil
import guides, insight, seo
from datetime import date, datetime
from pathlib import Path
import seo_len

ROOT = Path(__file__).resolve().parent.parent
DATA, SRC, DIST = ROOT / "data", ROOT / "site", ROOT / "dist"
SITE = "https://contractorrules.com"
INDEX = True
e = html.escape
LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M6 6h11v41h41v11H6z" fill="#F2A71B"/>'
        '<g stroke="#1F2A33" stroke-width="1.8" stroke-linecap="round"><path d="M8 14h5M8 22h5M8 30h5M8 38h5M23 56v-5M31 56v-5M39 56v-5M47 56v-5"/></g>'
        '<path d="M26 31l9 9 21-23" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
GA_ID = "G-XZDMQS2ZM6"
# Consent Mode v2: storage denied by default for the UK, EEA and Switzerland until a consent message is shown.
CONSENT_REGIONS = ["GB", "IS", "LI", "NO", "CH", "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT",
                   "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"]
TAGS = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
        "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',region:" + json.dumps(CONSENT_REGIONS) + "});"
        "gtag('consent','default',{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'});"
        "gtag('js',new Date());gtag('config','" + GA_ID + "');</script>"
        '<script async src="https://www.googletagmanager.com/gtag/js?id=' + GA_ID + '"></script>')
CSS = " ".join(l.strip() for l in (Path(__file__).resolve().parent / "assets" / "site.css").read_text().splitlines())

GROUPS = {"236": "Construction of buildings", "237": "Heavy and civil engineering construction", "238": "Specialty trade contractors"}
PROPOSED_RULE = "https://www.federalregister.gov/documents/2026/08/20/2026-17042/small-business-size-standards"


def human(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%B %-d, %Y")


def std(r):
    if r["receipts_musd"] is not None:
        v = r["receipts_musd"]
        return f"${v:g} million", "average annual receipts"
    if r["employees"] is not None:
        return f"{r['employees']:,} employees", "average employment"
    return "See SBA footnote", ""


DATASETS, ARTICLES = {}, {}  # path -> schema.org fields (filled in build())


def page(path, title, desc, body, current="", extra=""):
    title, desc = seo_len.short_title(title), seo_len.short_desc(desc)
    nav = [("/federal-bids/", "Federal bids", "bids"), ("/state/", "State licenses", "lic"), ("/naics/construction/", "NAICS size standards", "naics"), ("/guides/", "Guides", "guides"), ("/about/", "About the data", "about")]
    links = "".join(f'<a href="{h}"{" aria-current=page" if k == current else ""}>{t}</a>' for h, t, k in nav)
    robots = "" if INDEX else '<meta name="robots" content="noindex">\n'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ContractorRules">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1F2A33">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
{TAGS}
{seo.script(seo.graph(path, body, SITE, "ContractorRules", "Compliance data for US construction contractors: open federal construction bids, SBA size standards for construction NAICS codes and state contractor license requirements.", guides.GUIDES, guides.REVIEWED, DATASETS, ARTICLES))}<style>{CSS}</style>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1543873596510156" crossorigin="anonymous"></script>
{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="/">{LOGO}ContractorRules</a>
<nav class="nav" aria-label="Main">{links}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div><b>ContractorRules</b>Public government data for US construction contractors. Not legal advice and not affiliated with any government agency.</div>
<div><b>Data</b><ul><li><a href="/federal-bids/">Open federal construction bids</a></li><li><a href="/naics/construction/">Construction NAICS size standards</a></li><li><a href="/state/">Contractor licenses by state</a></li><li><a href="/guides/">Guides</a></li></ul></div>
<div><b>About</b><ul><li><a href="/about/">About the data</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms of use</a></li><li><a href="/editorial-policy/">Editorial policy</a></li><li><a href="/contact/">Contact</a></li></ul></div>
</div>
<div class="wrap" style="margin-top:18px;font-size:13px;opacity:.8">ContractorRules is operated by ZAL Enterprise Ltd, a company registered in England and Wales (company number 17616821). Registered office: 128 City Road, London, EC1V 2NX, United Kingdom.</div>
</footer>
</body>
</html>
"""


def intro(h1, p, crumbs=None):
    c = '<div class="crumbs">' + " / ".join(f'<a href="{u}">{e(t)}</a>' for u, t in crumbs) + "</div>" if crumbs else ""
    return f'<section class="intro"><div class="wrap">{c}<h1>{e(h1)}</h1><p>{p}</p></div></section>'


def proposal_notice():
    return (f'<div class="notice"><p><b>Proposed change, not yet in effect.</b> On August 20, 2026 SBA proposed new size standards that would move '
            f'construction from receipts-based to employee-based limits. Until a final rule takes effect, the current standards on this page apply.</p>'
            f'<p class="note"><a href="{PROPOSED_RULE}">Read the proposed rule in the Federal Register</a>.</p></div>')


STATES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
          "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
          "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
          "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey",
          "NM": "New Mexico", "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon",
          "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah",
          "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico", "GU": "Guam"}


def load_bids():
    p = DATA / "opportunities" / "notices.json"
    if not p.exists():
        return [], None
    today = date.today().isoformat()
    bids = []
    for n in json.loads(p.read_text(encoding="utf-8")):
        dl = (n.get("responseDeadLine") or "")[:10]
        if n.get("baseType", n.get("type")) in ("Award Notice",) or (n.get("type") or "").lower().startswith("award"):
            continue
        if dl and dl < today:
            continue
        bids.append(n)
    # SAM.gov posts each amendment as a new notice: show only the latest one per solicitation
    latest = {}
    for n in bids:
        key = (n.get("solicitationNumber") or "").strip().upper() or ((n.get("title") or "").strip().lower(), n.get("fullParentPathName"))
        if key not in latest or (n.get("postedDate") or "") > (latest[key].get("postedDate") or ""):
            latest[key] = n
    bids = list(latest.values())
    bids.sort(key=lambda n: ((n.get("responseDeadLine") or "9999")[:10], n.get("title") or ""))
    st = DATA / "opportunities" / "state.json"
    return bids, (json.loads(st.read_text()) if st.exists() else None)


ACRO = {"US", "USA", "VA", "DOD", "NASA", "GSA", "NAVFAC", "USACE", "FAA", "NPS", "BLM", "DHS", "DOE", "HHS", "IHS", "NIH", "USDA", "FEMA", "USCG", "AFCEC"}


def agency(n):
    seg = (n.get("fullParentPathName") or "").split(".")[-1].strip()
    words = []
    for i, w in enumerate(seg.split()):
        u = w.upper()
        words.append(u if u in ACRO else (w.lower() if i and u in {"OF", "THE", "AND", "FOR"} else w.capitalize()))
    return " ".join(words)


def setaside(n):
    d = n.get("typeOfSetAsideDescription") or ""
    return d.replace(" (FAR 19.5)", "").replace(" (FAR 19.8)", "").replace(" (FAR 19.13)", "").replace(" (FAR 19.14)", "").replace(" (FAR 19.15)", "") or "None"


CODE_PAGES = set()  # NAICS codes that have their own page (filled in build())


def naics_structure(main):
    """How the construction codes are numbered, built from the SBA table itself."""
    def pick(prefix):
        return [r for r in main if r["naics"].startswith(prefix)]
    groups = {}
    for r in main:
        groups.setdefault(r["naics"][:4], []).append(r)
    li = "".join(f'<li><b>{g}</b>: ' + ", ".join(f'<a href="/naics/{r["naics"]}/">{r["naics"]}</a> {e(r["title"])}' for r in rs) + "</li>"
                 for g, rs in sorted(groups.items()))
    n236, n237, n238 = len(pick("236")), len(pick("237")), len(pick("238"))
    return f"""<h2>How construction NAICS codes are numbered</h2>
<p>NAICS codes get more specific with each digit. Construction is <b>sector 23</b>, which has three subsectors: <b>236</b> construction of buildings ({n236} codes), <b>237</b> heavy and civil engineering construction ({n237} codes) and <b>238</b> specialty trade contractors ({n238} codes). The fourth digit is the industry group, and the full code has six digits.</p>
<p>SBA sets size standards, and federal contracts are tagged, only at the six-digit level. So “NAICS code 23” or “NAICS code 238” names a group of industries, not a code you can put on a bid or a registration, and a number such as 236200 is not a real code: 2362 is a group, and its codes are the six-digit ones listed under it below.</p>
<h3>Six-digit codes in each group</h3>
<ul>{li}</ul>
<h3>Which code fits a construction company</h3>
<ul>
<li><b>Home builders and remodelers</b> use the 2361 codes: 236115 for new single-family homes, 236116 for new multifamily housing, 236117 for builders who build homes for sale on their own land, and 236118 for residential remodelers.</li>
<li><b>Commercial general contractors</b> usually use 236220, commercial and institutional building construction; factories and plants are 236210.</li>
<li><b>Road, utility and other heavy construction</b> falls under 237, such as 237310 for highways, streets and bridges.</li>
<li><b>Trade contractors</b> such as electricians, plumbers, roofers and drywall installers use their own 238 code.</li>
</ul>
<p>A business can hold several codes, but each federal contract has one, and the size standard of that code decides whether the business is small for that contract.</p>"""


def naics_cell(code):
    """Notices sometimes carry a 2- to 5-digit code or a code outside construction: those have no page to link to."""
    return f'<a href="/naics/{e(code)}/">{e(code)}</a>' if code in CODE_PAGES else e(code)


def bid_rows(bids):
    out = []
    for n in bids:
        dl = (n.get("responseDeadLine") or "")[:10]
        place = ", ".join(x for x in (n.get("city"), n.get("state")) if x) or "–"
        out.append(f'<tr data-s="{e(n.get("state") or "")}" data-n="{e(n.get("naicsCode") or "")}" data-a="{e(setaside(n))}">'
                   f'<td><a href="{e(n.get("uiLink") or "#")}" rel="noopener">{e(n.get("title") or "Untitled")}</a>'
                   f'<div class="note">{e(agency(n))} · {e(n.get("type") or "")}</div></td>'
                   f'<td class="code" data-l="NAICS">{naics_cell(n.get("naicsCode") or "")}</td><td data-l="Place">{e(place)}</td>'
                   f'<td data-l="Set-aside">{e(setaside(n))}</td><td class="num" data-l="Responses due">{human(dl) if dl else "–"}</td></tr>')
    return "".join(out)


def bids_table(bids, filters=True):
    head = '<div class="tablewrap"><table class="bids"><thead><tr><th>Notice</th><th>NAICS</th><th>Place of performance</th><th>Set-aside</th><th class="num">Responses due</th></tr></thead><tbody>'
    f = ""
    if filters and bids:
        states = sorted({n.get("state") for n in bids if n.get("state")})
        codes = sorted({n.get("naicsCode") for n in bids if n.get("naicsCode")})
        asides = sorted({setaside(n) for n in bids})
        opt = lambda vals, lab: "".join(f'<option value="{e(v)}">{e(lab(v))}</option>' for v in vals)
        f = (f'<div class="filters"><label>State <select id="fs"><option value="">All states</option>{opt(states, lambda v: STATES.get(v, v))}</select></label>'
             f'<label>NAICS <select id="fn"><option value="">All codes</option>{opt(codes, str)}</select></label>'
             f'<label>Set-aside <select id="fa"><option value="">Any</option>{opt(asides, str)}</select></label>'
             f'<span class="note" id="fc"></span></div>')
    return f + head + bid_rows(bids) + "</tbody></table></div>"


FILTER_JS = """<script>
(function(){var s=document.getElementById('fs');if(!s)return;var n=document.getElementById('fn'),a=document.getElementById('fa'),c=document.getElementById('fc'),r=[].slice.call(document.querySelectorAll('tbody tr'));
var q=new URLSearchParams(location.search);if(q.get('state'))s.value=q.get('state');if(q.get('naics'))n.value=q.get('naics');
function go(){var k=0;r.forEach(function(t){var ok=(!s.value||t.dataset.s===s.value)&&(!n.value||t.dataset.n===n.value)&&(!a.value||t.dataset.a===a.value);t.hidden=!ok;if(ok)k++;});c.textContent=k+' open notices';}
[s,n,a].forEach(function(x){x.addEventListener('change',go);});go();})();
</script>"""

def build():
    rows = json.loads((DATA / "sba" / "size-standards.json").read_text())
    state = json.loads((DATA / "sba" / "state.json").read_text())
    eff = human(state["effective"])
    opp = json.loads((DATA / "opportunities" / "state.json").read_text()) if (DATA / "opportunities" / "state.json").exists() else {}
    DATASETS.update({
        "/naics/construction/": {
            "name": "SBA small business size standards for construction NAICS codes",
            "description": "U.S. Small Business Administration size standards for every construction NAICS code in sectors 236, 237 and 238: the average annual receipts or employee limit that decides whether a contractor counts as a small business for federal contracts.",
            "sources": [state["source"]], "license": seo.PD_US, "spatialCoverage": "United States", "dateModified": state["effective"],
            "keywords": ["SBA size standards", "NAICS 236", "NAICS 237", "NAICS 238", "small business"],
            "variableMeasured": ["Average annual receipts (million USD)", "Number of employees"]},
        "/federal-bids/": {
            "name": "Open federal construction contract opportunities by state and NAICS code",
            "description": "Open construction solicitations and presolicitations posted on SAM.gov by U.S. federal agencies, with agency, place of performance, NAICS code, set-aside type and response deadline, refreshed twice a day.",
            "sources": ["https://sam.gov/"], "license": seo.PD_US, "spatialCoverage": "United States",
            "dateModified": (opp.get("updated_at") or "")[:10],
            "keywords": ["federal construction bids", "SAM.gov", "contract opportunities", "set-aside"]},
    })
    con = [r for r in rows if r["naics"].startswith("23")]
    main = [r for r in con if not r["exception"]]
    CODE_PAGES.update(r["naics"] for r in main)
    exc = {r["naics"]: [x for x in con if x["exception"] and x["naics"] == r["naics"]] for r in main}

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(SRC / "assets", DIST / "assets")
    for f in (SRC / "static").glob("*"):
        shutil.copy(f, DIST / f.name)
    pages = {}

    # ---- table of construction codes
    trs = []
    for g, label in GROUPS.items():
        trs.append(f'<tr class="group"><td colspan="3">{g} · {e(label)}</td></tr>')
        for r in [x for x in main if x["naics"].startswith(g)]:
            v, basis = std(r)
            trs.append(f'<tr><td class="code"><a href="/naics/{r["naics"]}/">{r["naics"]}</a></td><td>{e(r["title"])}</td><td class="num"><b>{v}</b></td></tr>')
            for x in exc[r["naics"]]:
                xv, _ = std(x)
                trs.append(f'<tr><td></td><td class="note">Exception: {e(x["title"])}</td><td class="num">{xv}</td></tr>')
    body = intro("SBA size standards for construction NAICS codes",
                 f'The largest a construction business can be and still count as small for federal contracts and SBA programs, for every construction industry code. '
                 f'Source: SBA table of size standards effective {eff}.', [("/", "ContractorRules"), ("/naics/construction/", "NAICS")])
    body += f"""<section><div class="wrap">{proposal_notice()}</div></section>
<section style="padding-top:0"><div class="wrap">
<h2>All {len(main)} construction industries</h2>
<p class="sub">All construction size standards are measured in average annual receipts. Select a code to check a business against it.</p>
<div class="tablewrap"><table><thead><tr><th>NAICS</th><th>Industry</th><th class="num">Size standard</th></tr></thead><tbody>{"".join(trs)}</tbody></table></div>
<p class="note">Source: U.S. Small Business Administration, Table of Small Business Size Standards (13 CFR 121.201), effective {eff}. Retrieved from data.sba.gov.</p>
</div></section>
<section style="padding-top:0"><div class="wrap prose">{naics_structure(main)}</div></section>"""
    pages["/naics/construction/"] = page("/naics/construction/", "SBA size standards for construction NAICS codes (236, 237, 238) | ContractorRules",
        f"Current SBA small business size standards for all {len(main)} construction NAICS codes: $45 million for building and heavy construction, $19 million for most specialty trades.", body, "naics")

    bids, bstate = load_bids()

    def code_bids(code):
        mine = [n for n in bids if n.get("naicsCode") == code]
        if not mine:
            return ""
        more = f'<p class="note"><a href="/federal-bids/?naics={code}">See all {len(mine)} open notices for {code}</a></p>' if len(mine) > 10 else ""
        return (f'<h2>Open federal bids for NAICS {code}</h2><p class="sub">Construction solicitations on SAM.gov under this code whose response deadline has not passed.</p>'
                f'{bids_table(mine[:10], filters=False)}{more}<div style="height:32px"></div>')

    # ---- federal bids
    upd = human(bstate["updated_at"][:10]) if bstate else None
    if bids:
        lst = bids_table(bids)
    else:
        lst = ('<p class="empty card">The first notices are being collected from SAM.gov. The list fills in over the next few days, '
               'starting with the newest postings.</p>')
    states_n = {}
    for n in bids:
        if n.get("state"):
            states_n[n["state"]] = states_n.get(n["state"], 0) + 1
    sa = sum(1 for n in bids if setaside(n) != "None")
    body = intro("Open federal construction bids",
                 f"Construction solicitations (NAICS 23) posted on SAM.gov whose response deadline has not passed. "
                 f"Updated twice a day{f'; last update {upd}' if upd else ''}.", [("/", "ContractorRules"), ("/federal-bids/", "Federal bids")])
    body += f"""<section><div class="wrap grid">
<div class="card"><div class="k">Open notices</div><div class="v">{len(bids):,}</div><div class="n">construction, all states</div></div>
<div class="card"><div class="k">Set aside for small or disadvantaged businesses</div><div class="v">{sa:,}</div><div class="n">{(sa / len(bids) * 100 if bids else 0):.0f}% of open notices</div></div>
<div class="card"><div class="k">States with open notices</div><div class="v">{len(states_n)}</div><div class="n">by place of performance</div></div>
</div></section>
<section style="padding-top:0"><div class="wrap">
<h2>All open notices</h2><p class="sub">Sorted by response deadline. Each notice links to its official page on SAM.gov, where the documents and instructions are.</p>
{lst}
<p class="note">Source: SAM.gov Contract Opportunities, public API (U.S. General Services Administration). Notice types include solicitations, presolicitations, sources sought and special notices; award notices are left out. Always read the full notice on SAM.gov before responding.</p>
</div></section>{FILTER_JS}"""
    pages["/federal-bids/"] = page("/federal-bids/", "Open federal construction bids by state and NAICS code | ContractorRules",
        f"{len(bids):,} open federal construction solicitations from SAM.gov, filterable by state, NAICS code and small business set-aside. Updated twice a day.", body, "bids")

    # ---- one page per code
    for r in main:
        code, g = r["naics"], r["naics"][:3]
        v, basis = std(r)
        sib = [x for x in main if x["naics"].startswith(g) and x["naics"] != code]
        sib_rows = "".join(f'<tr><td class="code"><a href="/naics/{x["naics"]}/">{x["naics"]}</a></td><td>{e(x["title"])}</td><td class="num">{std(x)[0]}</td></tr>' for x in sib)
        exc_html = ""
        if exc[code]:
            exc_html = "<h2>Exceptions under this code</h2><p class=\"sub\">SBA sets a different standard for these activities within the code.</p><div class=\"tablewrap\"><table><tbody>" + "".join(
                f'<tr><td>{e(x["title"])}</td><td class="num"><b>{std(x)[0]}</b></td><td class="note">{e(x["footnote"] or "")}</td></tr>' for x in exc[code]) + "</tbody></table></div>"
        limit = r["receipts_musd"]
        checker = ""
        if limit is not None:
            checker = f"""<div class="card"><h3>Check a business</h3>
<form class="check" id="check" novalidate>
<label for="rec">Average annual receipts, in US dollars<input id="rec" inputmode="decimal" autocomplete="off" placeholder="e.g. 12,500,000"></label>
<button type="submit">Check against {v}</button>
<div id="out" role="status"></div>
</form>
<p class="note">Use the average of the business’s receipts over its last five completed fiscal years, including affiliates. This is a quick screen, not an official size determination.</p></div>
<script>
(function(){{var f=document.getElementById('check'),i=document.getElementById('rec'),o=document.getElementById('out'),L={limit}*1e6;
f.addEventListener('submit',function(ev){{ev.preventDefault();var n=parseFloat(String(i.value).replace(/[$,\\s]/g,''));
if(!isFinite(n)||n<0){{o.className='result no';o.textContent='Enter an amount in dollars, for example 12500000.';return;}}
if(n<=L){{o.className='result yes';o.textContent='At or under the limit: likely small under NAICS {code} ('+Math.round((L-n)/1e5)/10+' million below {v}).';}}
else{{o.className='result no';o.textContent='Over the limit: not small under NAICS {code} ('+Math.round((n-L)/1e5)/10+' million above {v}).';}}}});}})();
</script>"""
        body = intro(f"NAICS {code}: {r['title']}",
                     f'SBA small business size standard: <b>{v}</b> in {basis}. Effective {eff}.',
                     [("/", "ContractorRules"), ("/naics/construction/", "Construction NAICS codes")])
        body += f"""<section><div class="wrap grid">
<div class="card"><div class="k">SBA size standard</div><div class="v">{v}</div><div class="n">{basis}, including affiliates</div></div>
{checker}
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="prose">
<h2>What the size standard means</h2>
<p>A business whose primary industry is NAICS {code} counts as small for federal contracting and most SBA programs if its {basis} are at or below {v}. Receipts are averaged over the business’s latest five completed fiscal years, and the receipts of affiliated companies are added in.</p>
<p>Federal contracting officers assign one NAICS code to each solicitation. When you bid on a small business set-aside, you must be small under the code on that solicitation, which may differ from your primary code. You represent your size for each NAICS code in your SAM.gov registration.</p>
{insight.size_text(r, main, GROUPS[g])}
{insight.code_market(code, bids, STATES, setaside, upd)}
</div></div></section>
<section style="padding-top:0"><div class="wrap">{proposal_notice()}</div></section>
<section style="padding-top:0"><div class="wrap">{code_bids(code)}{exc_html}
<h2>Other codes in {g} · {e(GROUPS[g])}</h2>
<div class="tablewrap"><table><thead><tr><th>NAICS</th><th>Industry</th><th class="num">Size standard</th></tr></thead><tbody>{sib_rows}</tbody></table></div>
<p class="note">Source: U.S. Small Business Administration, Table of Small Business Size Standards (13 CFR 121.201), effective {eff}. Size is determined under 13 CFR 121.104 (receipts) and 121.103 (affiliation). Confirm with SBA before relying on it for a bid.</p>
<p><a href="/federal-bids/">Open federal construction bids</a> · <a href="/guides/sam-gov-registration-for-contractors/">Register in SAM.gov</a> · <a href="/guides/how-to-bid-federal-construction-contracts/">How to bid federal construction contracts</a> · <a href="/guides/federal-construction-bonds-miller-act/">Miller Act bonds</a></p>
</div></section>"""
        pages[f"/naics/{code}/"] = page(f"/naics/{code}/", f"NAICS {code} size standard: {v} | {r['title']} | ContractorRules",
            f"SBA small business size standard for NAICS {code} ({r['title']}): {v} in {basis}. Check a business in seconds.", body, "naics")

    # ---- state license guides
    from licenses import GUIDES, CHECKED
    chk = human(CHECKED)
    lic_cards = "".join(f'<a class="card" href="/state/{g["slug"]}/license/"><h3>{g["name"]}</h3><p class="note" style="margin:0">{e(g["agency"])}</p><span class="go">Read the guide</span></a>' for g in GUIDES)
    body = intro("Contractor license requirements by state",
                 "Who licenses contractors, when a license is required, and what it costs, taken from each state's licensing agency.",
                 [("/", "ContractorRules"), ("/state/", "State licenses")])
    body += f'''<section><div class="wrap"><div class="grid">{lic_cards}</div>
<p class="note">More states are being added. Each guide shows the date its figures were last checked against the official source.</p></div></section>'''
    pages["/state/"] = page("/state/", "Contractor license requirements by state | ContractorRules",
        "State-by-state contractor license requirements: who licenses, when a license is required, exams, bonds and fees, from official sources.", body, "lic")
    import trades
    by_state = {}
    for t in trades.PAGES:
        by_state.setdefault(t["state"], []).append(t)
    for g in GUIDES:
        sb = [n for n in bids if n.get("state") == g["code"]]
        more = "".join(f'<li><a href="/state/{g["slug"]}/{t["slug"]}/">{e(t["h1"])}</a></li>' for t in by_state.get(g["slug"], []))
        more = f'<h2>More on {g["name"]}</h2><ul>{more}</ul>' if more else ""
        others = " · ".join(f'<a href="/state/{x["slug"]}/license/">{x["name"]}</a>' for x in GUIDES if x is not g)
        facts = "".join(f'<div class="card"><div class="k">{e(k)}</div><div class="v" style="font-size:clamp(22px,3.4vw,28px)">{e(v)}</div></div>' for k, v in g["facts"])
        bidline = (f'<p><a class="btn" href="/federal-bids/?state={g["code"]}">See {len(sb)} open federal construction bids in {g["name"]}</a></p>' if sb else "")
        links = "".join(f'<li><a href="{u}" rel="noopener">{e(t)}</a></li>' for t, u in g["links"])
        body = intro(f"{g['name']} contractor license requirements", e(g["answer"]),
                     [("/", "ContractorRules"), ("/state/", "State licenses"), (f"/state/{g['slug']}/license/", g["name"])])
        body += f'''<section><div class="wrap grid facts">{facts}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="prose">{g["body"]}
{more}
{insight.state_market(g["code"], g["name"], bids, {r["naics"]: r["title"] for r in main}, CODE_PAGES, setaside, upd)}
<h2>Official sources</h2><ul>{links}</ul>
<p class="note">Last checked against these sources on {human(g.get("checked", CHECKED))}. This page is general information, not legal advice. Rules and fees change; confirm with the agency before you bid or sign a contract.</p>
{bidline}
<h2>Other states</h2><p>{others}</p>
<p><a href="/guides/contractor-license-reciprocity-by-state/">Licensed in another state? Reciprocity and trade exam waivers</a> · <a href="/guides/contractor-license-vs-registration-vs-permit/">License vs registration vs permit: what is the difference?</a> · <a href="/guides/how-to-bid-federal-construction-contracts/">Bidding on federal construction work</a></p>
</div></div></section>'''
        ARTICLES[f"/state/{g['slug']}/license/"] = {"title": f"{g['name']} contractor license requirements", "desc": g["answer"],
                                                      "reviewed": g.get("checked", CHECKED), "sources": g["links"]}
        pages[f"/state/{g['slug']}/license/"] = page(f"/state/{g['slug']}/license/",
            f"{g['name']} contractor license requirements ({CHECKED[:4]}) | ContractorRules", g["answer"][:155], body, "lic")

    # ---- state + trade pages (one licence in depth)
    for t in trades.PAGES:
        g = next(x for x in GUIDES if x["slug"] == t["state"])
        u = f"/state/{g['slug']}/{t['slug']}/"
        chk_t = t.get("checked", trades.CHECKED)
        facts = "".join(f'<div class="card"><div class="k">{e(k)}</div><div class="v" style="font-size:clamp(22px,3.4vw,28px)">{e(v)}</div></div>' for k, v in t["facts"])
        links = "".join(f'<li><a href="{h}" rel="noopener">{e(n)}</a></li>' for n, h in t["links"])
        sib = " · ".join(f'<a href="/state/{x["state"]}/{x["slug"]}/">{e(x["h1"])}</a>' for x in trades.PAGES if x is not t)
        body = intro(t["h1"], e(t["answer"]),
                     [("/", "ContractorRules"), ("/state/", "State licenses"), (f"/state/{g['slug']}/license/", g["name"]), (u, t["h1"])])
        body += f'''<section><div class="wrap grid facts">{facts}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="prose">{t["body"]}
<h2>Official sources</h2><ul>{links}</ul>
<p class="note">Last checked against these sources on {human(chk_t)}. This page is general information, not legal advice. Rules and fees change; confirm with the agency before you bid or sign a contract.</p>
<p><a class="btn" href="/state/{g["slug"]}/license/">All {g["name"]} contractor license requirements</a></p>
<h2>Other license guides</h2><p>{sib}</p>
<p><a href="/state/">Contractor licenses by state</a> · <a href="/guides/contractor-license-vs-registration-vs-permit/">License vs registration vs permit</a> · <a href="/guides/contractor-license-reciprocity-by-state/">Reciprocity and exam waivers</a></p>
</div></div></section>'''
        ARTICLES[u] = {"title": t["h1"], "desc": t["answer"], "reviewed": chk_t, "sources": t["links"]}
        pages[u] = page(u, f"{t['title']} | ContractorRules", t["answer"], body, "lic")

    # ---- home
    n45 = sum(1 for r in main if r["receipts_musd"] == 45)
    n19 = sum(1 for r in main if r["receipts_musd"] == 19)
    sa = sum(1 for n in bids if setaside(n) != "None")
    codes_js = json.dumps([[r["naics"], r["title"], std(r)[0]] for r in main], separators=(",", ":"))
    bid_stat = (f'<a href="/federal-bids/"><span class="sl">Open federal construction bids</span><span class="sv">{len(bids):,}<i class="mark"></i></span>'
                f'<span class="sn">{sa:,} set aside for small businesses'
                + (f' · updated {human(bstate["updated_at"][:10])}' if bstate and bstate.get("updated_at") else "")
                + '</span></a>' if bids else
                '<a href="/federal-bids/"><span class="sl">Open federal construction bids</span><span class="sv">Updating<i class="mark"></i></span><span class="sn">from SAM.gov, twice a day</span></a>')
    body = f"""<section class="intro hero"><div class="wrap">
<h1>The rules for construction contractors, in one place</h1>
<p>Federal and state rules are spread across dozens of agencies. ContractorRules collects them from official sources and keeps them current, so you can check a requirement in seconds.</p>
<div class="stats">{bid_stat}
<a href="/naics/construction/"><span class="sl">Small business limit, specialty trades</span><span class="sv">$19 million</span><span class="sn">{n19} NAICS codes, average annual receipts</span></a>
<a href="/naics/construction/"><span class="sl">Small business limit, building and heavy</span><span class="sv">$45 million</span><span class="sn">{n45} NAICS codes</span></a>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="panel">
<div><h2>Find your NAICS code</h2><p class="sub" style="margin-bottom:14px">Type a trade or a code to see its SBA size standard and open federal bids.</p>
<form class="lookup" id="lk" role="search"><label for="lq" class="sr">Trade or NAICS code</label><input id="lq" type="search" autocomplete="off" placeholder="e.g. roofing, electrical or 236220"><button class="btn" type="submit">Find</button></form>
<ul class="hits" id="lh"></ul></div>
<div><h2>Bidding on federal work?</h2><p class="sub" style="margin-bottom:14px">Open construction solicitations from SAM.gov, filterable by state, code and set-aside.</p><a class="btn" href="/federal-bids/">See open bids</a></div>
</div></div></section>
<section style="padding-top:8px"><div class="wrap">
<h2>What you can check today</h2><p class="sub">Federal size standards and bids, and state license rules.</p>
<div class="grid">
<a class="card" href="/naics/construction/"><h3>SBA size standards</h3><p class="note" style="margin:0">Is your business “small” for set-aside contracts? Limits for all {len(main)} construction codes, with a quick check on each code’s page.</p><span class="go">See all codes</span></a>
<a class="card" href="/federal-bids/"><h3>Federal construction bids</h3><p class="note" style="margin:0">Solicitations, sources sought and presolicitations with a construction NAICS code, sorted by response deadline.</p><span class="go">See open bids</span></a>
<a class="card" href="/state/"><h3>State contractor licenses</h3><p class="note" style="margin:0">When a license is required, exams, bonds and fees in 30 states, from California to Wisconsin.</p><span class="go">See state guides</span></a>
</div></div></section>
<section style="padding-top:0"><div class="wrap">{proposal_notice()}</div></section>
<script>
(function(){{var C={codes_js},i=document.getElementById('lq'),h=document.getElementById('lh'),f=document.getElementById('lk');
function esc(s){{return s.replace(/[&<>]/g,function(m){{return {{'&':'&amp;','<':'&lt;','>':'&gt;'}}[m];}});}}
function go(){{var q=i.value.trim().toLowerCase();if(!q){{h.innerHTML='';return [];}}var w=q.split(/ +/);
var m=C.filter(function(c){{var t=(c[0]+' '+c[1]).toLowerCase();return w.every(function(x){{return t.indexOf(x)>-1;}});}});
h.innerHTML=m.length?m.slice(0,8).map(function(c){{return '<li><a href="/naics/'+c[0]+'/"><b>'+c[0]+'</b><span>'+esc(c[1])+'</span><span class="note" style="margin-left:auto;white-space:nowrap">'+c[2]+'</span></a></li>';}}).join(''):'<li class="note">No construction code matches. Try a broader word, such as “contractors”.</li>';return m;}}
i.addEventListener('input',go);f.addEventListener('submit',function(ev){{ev.preventDefault();var m=go();if(m.length===1)location.href='/naics/'+m[0][0]+'/';}});}})();
</script>"""
    pages["/"] = page("/", "ContractorRules: compliance data for US construction contractors",
                      "State contractor license and trade license rules, SBA size standards for construction NAICS codes and open federal bids, from official sources.", body)

    about = intro("About the data", "Where every rule on ContractorRules comes from, how it is kept current and what it can’t tell you.")
    about += f"""<section><div class="wrap"><div class="prose">
<h2>Sources</h2>
<p><b>Federal bids</b> come from the SAM.gov Contract Opportunities public API run by the U.S. General Services Administration. Twice a day we collect every notice posted the previous day and keep those with a construction NAICS code (23).</p>
<p><b>Size standards</b> come from the U.S. Small Business Administration’s Table of Small Business Size Standards, published on data.sba.gov. The current table took effect on {eff}. An automated job checks for a newer table every week.</p>
<p><b>State license guides</b> are written from each state licensing agency’s own pages and the state statutes, which are linked on every guide with the date they were last checked.</p>
<h2>How it is checked</h2>
<p>Each new file is compared with the previous one. If its layout changes or records disappear, nothing is published until a person has checked it.</p>
<h2>What it can’t tell you</h2>
<p>ContractorRules shows public government data as published. It is not legal advice and does not replace an official size determination, license verification or a contracting officer’s decision. Always confirm with the issuing agency before you bid or sign.</p>
<h2>Who runs ContractorRules</h2>
<p>ContractorRules is published by ZAL Enterprise Ltd, a company registered in England and Wales (company number 17616821) that builds data tools under the name Zync AI Labs. The site is edited by Sahir Gür. It is independent: it is not run by, paid by or affiliated with any government agency, law firm or consultancy.</p>
<p>The site exists because contractor rules are scattered across fifty state boards, SAM.gov and the SBA, and change without notice. We collect the official figures, keep every version, and show what changed, with a link back to the source on each page so you can check it yourself.</p>
<h2>How pages are written</h2>
<p>Tables and charts are generated directly from the official files, so a figure on the site is the figure in the source. The guides and the explanations around the tables are written and reviewed by the editor from the primary sources listed on each page: state statutes and licensing board pages, SAM.gov and the SBA size standards table. When a rule or figure cannot be confirmed in an official source, it is left out, not estimated.</p>
<p>The site is free to read and is paid for by advertising. Advertisers have no say in what is published. See the <a href="/editorial-policy/">editorial policy</a> for how updates and corrections work.</p>
<h2>Corrections</h2>
<p>If you spot an error, email <a href="mailto:info@contractorrules.com">info@contractorrules.com</a> with the page address and, if you can, a link to the official source. Confirmed errors are fixed, usually within the week.</p>
</div></div></section>"""
    import guides
    guides.build(pages, page, intro)
    pages["/about/"] = page("/about/", "About the data | ContractorRules", "Sources, update method and limits of ContractorRules data.", about, "about")

    privacy = intro("Privacy", "What ContractorRules collects about visitors.")
    privacy += """<section><div class="wrap"><div class="prose">
<h2>Who we are</h2>
<p>ContractorRules is operated by ZAL Enterprise Ltd, a company registered in England and Wales (company number 17616821). Registered office: 128 City Road, London, EC1V 2NX, United Kingdom. We are the controller of the personal data described on this page.</p>
<p>ContractorRules has no accounts. The size check and code lookup run entirely in your browser: what you type is not sent anywhere. Our hosting provider keeps standard server logs (such as IP address and pages requested) for security and to keep the site running.</p>
<h2>Analytics</h2>
<p>We use Google Analytics to see which pages are read and how visitors find the site. Google may set cookies and process your IP address and device information to do this. You can block it in any browser with <a href="https://tools.google.com/dlpage/gaoptout">Google’s opt-out add-on</a>.</p>
<h2>Advertising</h2>
<p>ContractorRules shows ads served by Google AdSense, which keeps the site free. Google and its partners use cookies to show ads and measure them, and may personalise ads based on your visits to this and other websites. You can turn off personalised ads in <a href="https://adssettings.google.com">Google’s Ad Settings</a>, and learn more in <a href="https://policies.google.com/technologies/ads">how Google uses cookies in advertising</a>.</p>
<p>Visitors in the United Kingdom, the European Economic Area and Switzerland are asked for consent before any advertising or analytics cookies are used.</p>
<h2>Cookies</h2>
<p>The site itself sets no cookies of its own for sign-in or tracking. The cookies you may see come from the two Google services above: Google Analytics (names beginning <code>_ga</code>) and Google advertising cookies. You can delete or block cookies in your browser settings at any time; the site keeps working without them.</p>
<h2>What we do not do</h2>
<p>We do not sell personal data, we do not build profiles of visitors, and we do not ask for your name, email address or any document to use the site. If you email us, we use your address only to reply.</p>
<h2>Where data is processed</h2>
<p>The site is hosted by Hostinger. Google processes analytics and advertising data on its own servers, which may be outside the United Kingdom and the European Economic Area, under the safeguards described in Google’s own privacy policy.</p>
<h2>Your rights</h2>
<p>Under UK and EU data protection law you can ask for a copy of the personal data we hold about you, ask us to correct or delete it, and object to or restrict its use. Because the site has no accounts, we normally hold nothing that identifies you unless you have emailed us. To make a request, write to <a href="mailto:info@contractorrules.com">info@contractorrules.com</a>. You also have the right to complain to your data protection authority; in the United Kingdom that is the Information Commissioner’s Office (ico.org.uk).</p>
<h2>Children</h2>
<p>The site is written for adults and is not directed at children.</p>
<h2>Changes to this page</h2>
<p>If the way the site handles data changes, this page is updated first. Last updated 24 December 2026.</p>
<p>Questions: <a href="mailto:info@contractorrules.com">info@contractorrules.com</a>.</p>
</div></div></section>"""
    pages["/privacy/"] = page("/privacy/", "Privacy policy | ContractorRules", "What ContractorRules collects about visitors, the cookies Google sets for analytics and ads, and your data protection rights.", privacy)

    # ---- trust pages
    contact = intro("Contact", "How to reach the people behind ContractorRules.", [("/", "ContractorRules"), ("/contact/", "Contact")])
    contact += """<section><div class="wrap prose">
<p>ContractorRules is an independent site published by ZAL Enterprise Ltd (Zync AI Labs) and edited by Sahir Gür (<a href="https://sahirgur.com/">sahirgur.com</a>). It is not affiliated with any government agency.</p>
<h2>Email</h2><p><a href="mailto:info@contractorrules.com">info@contractorrules.com</a>. We read every message and usually reply within two working days.</p>
<h2>Corrections</h2><p>If a number, rule or link on the site is wrong or out of date, please tell us the page address and what you found, with a link to the official source if you have one. We check every report against the source and fix confirmed errors, usually the same week.</p>
<h2>What we cannot help with</h2><p>We cannot give advice on individual cases, file applications or contact agencies on your behalf. For that, please speak to a qualified professional.</p>
<h2>Company details</h2>
<p>ContractorRules is operated by ZAL Enterprise Ltd, a company registered in England and Wales (company number 17616821). Registered office: 128 City Road, London, EC1V 2NX, United Kingdom.</p>
</div></section>"""
    terms = intro("Terms of use", "The rules for using ContractorRules.", [("/", "ContractorRules"), ("/terms/", "Terms of use")])
    terms += """<section><div class="wrap prose">
<p>These terms apply to everyone who uses contractorrules.com (the “site”). The site is published by ZAL Enterprise Ltd, a company registered in England and Wales (company number 17616821), registered office 128 City Road, London, EC1V 2NX, United Kingdom. By using the site you agree to these terms.</p>
<h2>What the site is</h2>
<p>ContractorRules publishes public government data and explanations of official rules. It is general information. It is not legal, immigration, tax or other professional advice, and using the site does not create a client or advisory relationship with us.</p>
<h2>Accuracy</h2>
<p>We take care to copy official data correctly and to keep it current, and every page links to its source. Even so, official sources change, sometimes without notice, and mistakes can happen. The official source always prevails over this site. Check it, or ask a qualified professional, before you make a decision that matters.</p>
<h2>Using the content</h2>
<p>You may read, link to, quote and share pages of the site for personal or professional use, with a link back to the page. The underlying government data remains subject to the terms of the agency that published it. Our own text, charts, design and code belong to ZAL Enterprise Ltd. Please do not copy the site in bulk, republish it as your own, or load it with automated tools in a way that disrupts it.</p>
<h2>Calculators and tools</h2>
<p>The calculators and checkers on the site give estimates from the published rules and the values you enter. They are aids to understanding, not decisions by any authority.</p>
<h2>Advertising and links</h2>
<p>The site shows advertising served by Google and links to official and other third-party websites. We do not control those sites or adverts and are not responsible for their content.</p>
<h2>Liability</h2>
<p>The site is provided free of charge and “as is”. To the extent the law allows, ZAL Enterprise Ltd is not liable for loss or damage arising from use of, or reliance on, the site. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>Privacy</h2>
<p>How we handle visitor data is set out in the <a href="/privacy/">privacy policy</a>.</p>
<h2>Changes and governing law</h2>
<p>We may update these terms; the date below shows the latest version. These terms are governed by the law of England and Wales. Last updated 24 December 2026.</p>
<p>Questions: <a href="mailto:info@contractorrules.com">info@contractorrules.com</a>.</p>
</div></section>"""
    pages["/terms/"] = page("/terms/", "Terms of use | ContractorRules", "The terms for using ContractorRules: what the site is, how its content may be used, accuracy and liability.", terms)
    pages["/contact/"] = page("/contact/", "Contact ContractorRules: email and corrections", "How to contact ContractorRules, report a correction or an out-of-date figure, and the company details of the publisher.", contact)
    ed = intro("Editorial policy", "How ContractorRules collects, checks and updates the information it publishes.", [("/", "ContractorRules"), ("/editorial-policy/", "Editorial policy")])
    ed += """<section><div class="wrap prose">
<h2>What we publish</h2><p>Open federal construction bids, NAICS size standards and state-by-state contractor licensing rules, with guides for contractors.</p>
<h2>Where the information comes from</h2><p>Federal bids come from SAM.gov’s public API, size standards from the SBA, and licensing rules from each state’s licensing board, statutes and regulations. Each page names its source and links to it. When sources disagree, we follow the official one and say so.</p>
<h2>How it is kept current</h2><p>Federal bids are refreshed twice a day. State licensing guides are reviewed against the official sources and show the date they were last checked. Pages that explain rules show the date they were last reviewed.</p>
<h2>Independence</h2><p>The site is funded by advertising. Advertisers and companies mentioned on the site have no say over what we publish, nobody pays to be listed, and we do not accept payment for links or reviews.</p>
<h2>Corrections</h2><p>We fix confirmed errors as soon as we can and do not hide them. To report one, see the <a href="/contact/">contact page</a>.</p>
<h2>Not professional advice</h2><p>Everything on the site is general information to help you understand official data and rules. It is not legal, tax or professional advice for your situation.</p>
</div></section>"""
    pages["/editorial-policy/"] = page("/editorial-policy/", "Editorial policy | ContractorRules", "How ContractorRules collects, checks, updates and corrects its information.", ed)
    pages["/404.html"] = page("/404.html", "Page not found | ContractorRules", "Page not found.",
                              intro("Page not found", 'The address may have changed. Try the <a href="/">home page</a>.'))

    for path, content in pages.items():
        out = DIST / "404.html" if path == "/404.html" else DIST / path.strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(content, encoding="utf-8")
    urls = [p for p in pages if p != "/404.html"]
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                      "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (DIST / "robots.txt").write_text("User-agent: *\n" + ("Allow: /\n" if INDEX else "Disallow:\n") + f"Sitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"pages: {len(pages)}")


if __name__ == "__main__":
    build()
