"""Text computed from the data: what a size standard means next to the other codes, and what federal
construction work looks like under one NAICS code or in one state. No figure here is typed by hand."""
import html
from collections import Counter
from datetime import date, datetime

e = html.escape
SMALL = ("small business", "8(a)", "hubzone", "service-disabled", "veteran", "women", "disadvantaged")


def money(x):
    return f"${x:g} million"


def join(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def plural(n, one, many=None):
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def is_small(aside):
    return any(k in aside.lower() for k in SMALL)


def size_text(r, main, group_name):
    """How one code's receipts limit compares with the codes around it."""
    code, lim = r["naics"], r["receipts_musd"]
    if lim is None:
        return ""
    link = lambda x: f'<a href="/naics/{x["naics"]}/">{x["naics"]}</a> ({e(x["title"])})'
    rated = [x for x in main if x["receipts_musd"] is not None and x["naics"] != code]
    same = [x for x in rated if x["receipts_musd"] == lim]
    hi, lo = [x for x in rated if x["receipts_musd"] > lim], [x for x in rated if x["receipts_musd"] < lim]
    p1 = (f"The limit applies to an average, not to one year. Over five fiscal years, {money(lim)} a year means total receipts of up to {money(lim * 5)}, "
          f"so a single large contract does not end small status by itself. Spread over twelve months, the limit is about ${lim * 1e6 / 12:,.0f} of receipts a month.")
    count = lambda xs: f"{len(xs) or 'none'} {'has' if len(xs) == 1 else 'have'}"
    p2 = f"Of the other {len(rated)} construction codes, {count(same)} the same {money(lim)} limit, {count(hi)} a higher one and {count(lo)} a lower one."
    four = [x for x in rated if x["naics"][:4] == code[:4]]
    grp = [x for x in rated if x["naics"][:3] == code[:3]]
    odd = [x for x in grp if x["receipts_musd"] != lim]
    if four:
        diff = [x for x in four if x["receipts_musd"] != lim]
        p2 += f" Its closest {'neighbor' if len(four) == 1 else 'neighbors'}, in industry group {code[:4]}, {'is' if len(four) == 1 else 'are'} {join([link(x) for x in four])}. " + (
            f"{'It has' if len(four) == 1 else 'All of them have'} the same limit, so choosing between them does not change whether a business is small." if not diff else
            f"{join([x['naics'] + ' has a limit of ' + money(x['receipts_musd']) for x in diff])}, so the code on the solicitation can decide whether a business is small.")
    elif grp and not odd:
        p2 += f" Every other code in subsector {code[:3]} ({e(group_name.lower())}) has the same limit."
    if hi and lim < 45:
        top = max(x["receipts_musd"] for x in rated)
        p2 += (f" A business averaging {money(lim + 1)} is no longer small under {code}, but is still small under a building or heavy construction code with a {money(top)} limit. "
               "Size is judged separately for each contract, by the code the contracting officer chose.")
    p3 = ("A business that has not completed five fiscal years uses its receipts since it started, divided by the weeks it has been in business and multiplied by 52. "
          "Receipts mean total income plus cost of goods sold, generally as reported on federal tax returns.")
    return f"<h2>How {money(lim)} compares with other construction codes</h2><p>{p1}</p><p>{p2}</p><p>{p3}</p>"


def _days(n, today):
    dl = (n.get("responseDeadLine") or "")[:10]
    try:
        return (datetime.strptime(dl, "%Y-%m-%d").date() - today).days
    except ValueError:
        return None


def _deadlines(bids):
    days = [d for d in (_days(n, date.today()) for n in bids) if d is not None and d >= 0]
    soon = sum(d <= 14 for d in days)
    return f" {plural(soon, 'notice closes', 'notices close')} within 14 days." if soon else (" None closes within the next 14 days." if days else "")


def _aside_text(bids, setaside):
    asides = Counter(setaside(n) for n in bids)
    small = sum(v for k, v in asides.items() if is_small(k))
    top = [f"{e(k)} ({v})" for k, v in asides.most_common() if is_small(k)][:3]
    if not small:
        return "None of them is set aside for small businesses at the moment."
    return f"{small} of them ({small * 100 // len(bids)}%) {'is' if small == 1 else 'are'} set aside for small businesses. " + ("The most common set-asides are " if len(top) > 1 else "The set-aside is ") + join(top) + "."


def code_market(code, bids, names, setaside, updated):
    """Open federal work under one NAICS code: how much, for whom, where."""
    mine = [n for n in bids if n.get("naicsCode") == code]
    if len(mine) < 3:
        return ""
    share = len(mine) * 100 / len(bids)
    st = Counter(n.get("state") for n in mine if n.get("state") in names)
    out = (f"<p>As of {updated}, {len(mine)} of the {len(bids):,} open federal construction notices on SAM.gov ({share:.0f}%) use NAICS {code}. " if share >= 1 else
           f"<p>As of {updated}, {len(mine)} of the {len(bids):,} open federal construction notices on SAM.gov (under 1%) use NAICS {code}. ")
    out += _aside_text(mine, setaside) + _deadlines(mine) + "</p>"
    if st:
        out += f"<p>{sum(st.values())} of these notices name a state or territory as the place of performance: {join([f'{names[s]} ({n})' for s, n in st.most_common(3)])}{' come first' if len(st) > 3 else ''}. The rest leave it out of the notice data, so check the description on SAM.gov.</p>" if sum(st.values()) < len(mine) else f"<p>The most common places of performance are {join([f'{names[s]} ({n})' for s, n in st.most_common(3)])}.</p>"
    return f"<h2>Federal demand for this code</h2>{out}"


def state_market(code, name, bids, titles, pages_for, setaside, updated):
    """Open federal construction work in one state."""
    mine = [n for n in bids if n.get("state") == code]
    if len(mine) < 3:
        return ""
    top = Counter(n.get("naicsCode") for n in mine if n.get("naicsCode") in pages_for).most_common(5)
    per = Counter(n.get("state") for n in bids if n.get("state"))
    rank = 1 + sum(v > len(mine) for v in per.values())
    trs = "".join(f'<tr><td class="code"><a href="/naics/{c}/">{c}</a></td><td>{e(titles[c])}</td><td class="num">{n}</td></tr>' for c, n in top)
    cities = Counter((n.get("city") or "").title() for n in mine if any(c.isalpha() for c in n.get("city") or "")).most_common(3)
    place = f" The places that appear most often are {join([f'{e(c)} ({n})' for c, n in cities])}." if len(cities) == 3 and cities[0][1] > 1 else ""
    return (f"<h2>Federal construction work in {e(name)}</h2>"
            f"<p>As of {updated}, SAM.gov lists {len(mine)} open federal construction notices that name {e(name)} as the place of performance"
            f"{', the most of any state' if rank == 1 else f', number {rank} among states and territories' if rank <= 10 else ''}. {_aside_text(mine, setaside)}{_deadlines(mine)}{place}</p>"
            f'<div class="tablewrap"><table><thead><tr><th>NAICS</th><th>Type of work</th><th class="num">Open notices</th></tr></thead><tbody>{trs}</tbody></table></div>'
            f"<p>To bid, a business registers in SAM.gov and must meet the size standard of the code on the notice if the contract is set aside. "
            f"Whether you also need a {e(name)} license for work on federal property depends on the job and the solicitation, so read its requirements first.</p>")
