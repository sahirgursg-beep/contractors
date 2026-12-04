"""Explainer guides: /guides/ and /guides/<slug>/."""
from html import escape as e

REVIEWED = "2026-12-02"

GUIDES = [
    {
        "slug": "how-to-bid-federal-construction-contracts",
        "title": "How to find and bid on federal construction contracts",
        "short": "Bidding on federal work",
        "desc": "SAM.gov registration, NAICS codes and size standards, set-asides, Miller Act bonds and Davis-Bacon wages: what a contractor needs before bidding on federal construction.",
        "tool": ("/federal-bids/", "See open federal construction bids"),
        "body": """
<p>Federal agencies buy billions of dollars of construction every year, from roof repairs at a post office to new buildings at military bases. Most of it is advertised publicly on SAM.gov, and small businesses get a large share through set-asides. The paperwork is front-loaded: get it done once and every bid after that is easier.</p>
<h2>1. Register in SAM.gov</h2>
<p>To be awarded a federal contract, your business must be registered in the System for Award Management (SAM.gov). Registration gives you a Unique Entity ID (UEI) and asks for your legal business details, banking information, NAICS codes and representations and certifications. Registration is free and must be renewed every year; be wary of companies that charge to “register” you.</p>
<h2>2. Choose your NAICS codes and check your size</h2>
<p>Construction work falls under NAICS sector 23: 236 for building construction, 237 for heavy and civil engineering, and 238 for specialty trades. Each code has a small business size standard set by the SBA, usually measured by average annual receipts. If your receipts are under the standard for the code on a solicitation, you count as small for that contract.</p>
<h2>3. Understand set-asides</h2>
<p>Many solicitations are reserved for small businesses or for programs such as 8(a), HUBZone, service-disabled veteran-owned (SDVOSB) and women-owned (WOSB). The solicitation states the set-aside; you need the matching status or certification before you bid.</p>
<h2>4. Bonds</h2>
<p>Under the Miller Act, federal construction contracts over $150,000 require performance and payment bonds, normally each for 100% of the contract price, and a bid guarantee (bid bond) when bonds are required. For contracts over $35,000 up to $150,000 the contracting officer requires alternative payment protection, such as a payment bond or an irrevocable letter of credit. Talk to a surety early: your bonding capacity limits the size of the jobs you can win.</p>
<h2>5. Davis-Bacon wages</h2>
<p>Federal construction contracts over $2,000 are covered by the Davis-Bacon Act: you must pay laborers and mechanics at least the prevailing wages and fringe benefits in the wage determination attached to the solicitation, and submit certified payrolls weekly. Price your bid with those rates, not your usual pay scale.</p>
<h2>6. Read the notice type</h2>
<ul><li><b>Sources sought / RFI:</b> market research. Responding is how you tell the agency small businesses can do the work, which can lead to a set-aside.</li>
<li><b>Presolicitation:</b> advance notice that a solicitation is coming.</li>
<li><b>Solicitation:</b> the actual invitation for bids (IFB) or request for proposals (RFP), with a response deadline.</li></ul>
<h2>7. Still need a state license</h2>
<p>A federal contract does not replace state and local licensing. Many states require a contractor license for work on federal property in the state, and subcontractors in licensed trades still need their licenses.</p>
""",
        "sources": [("SAM.gov", "https://sam.gov/"), ("FAR 28.102-1: performance and payment bonds", "https://www.acquisition.gov/far/28.102-1"),
                    ("SBA: size standards", "https://www.sba.gov/federal-contracting/contracting-guide/size-standards"),
                    ("U.S. Department of Labor: Davis-Bacon and Related Acts", "https://www.dol.gov/agencies/whd/government-contracts/construction")],
    },
    {
        "slug": "contractor-license-vs-registration-vs-permit",
        "title": "Contractor license, registration and permit: what each one means",
        "short": "License vs registration vs permit",
        "desc": "The difference between a state contractor license, a contractor registration, a trade license and a building permit, and how to tell which ones your project needs.",
        "tool": ("/state/", "Check your state’s rules"),
        "body": """
<p>Contractors and homeowners often use “licensed” loosely. In practice there are four different things, issued by different offices, and a job can need several of them at once.</p>
<h2>Contractor license</h2>
<p>A license means a state board has checked your qualifications. Depending on the state, that can include an exam, years of experience, financial statements or net worth, a bond and insurance. California, Florida, Arizona, Nevada and North Carolina are examples of states with licensing boards for general contractors. Licenses often carry limits on the type of work (a classification) or the size of a single project.</p>
<h2>Contractor registration</h2>
<p>Registration means you have told a state agency who you are and met basic requirements, usually insurance and sometimes a bond, but there is no exam. Washington’s L&I registration and Pennsylvania’s home improvement contractor registration with the Attorney General are registrations, not licenses. They exist mainly to protect consumers and to give them a way to complain.</p>
<h2>Trade license</h2>
<p>Electricians, plumbers and HVAC technicians are licensed separately in almost every state, often both as individuals (journeyman, master) and as businesses. A general contractor license usually does not let you do licensed trade work yourself; you hire licensed subcontractors for it.</p>
<h2>Local license and building permit</h2>
<p>Many cities and counties require their own contractor license or registration, especially in states without a statewide general contractor license, such as Illinois and Ohio. Separately, most structural, electrical, plumbing and mechanical work needs a building permit for each project, and the inspector checks the work against the code.</p>
<h2>How to work out what a job needs</h2>
<ol><li>Check the state rule for the type and value of the work. Thresholds range from a few hundred dollars to tens of thousands.</li>
<li>Check whether any trade work is involved and who is licensed for it.</li>
<li>Ask the local building department about city or county registration and permits.</li>
<li>For homeowners: look the contractor up on the state board’s license search and ask for the permit number before work starts.</li></ol>
""",
        "sources": [("ContractorRules state guides (with official board links)", "/state/")],
    },
    {
        "slug": "sam-gov-registration-for-contractors",
        "title": "SAM.gov registration for contractors: UEI, timing, renewal and scams",
        "short": "SAM.gov registration",
        "desc": "What a contractor needs to register in SAM.gov, how long it takes to become active, why it must be renewed every year, and how to avoid paying for something that is free.",
        "tool": ("/federal-bids/", "See open federal construction bids"),
        "body": """
<p>Before a federal agency can award you a contract, your business needs an active registration in the System for Award Management, SAM.gov. It is the government’s single record of who you are, where you get paid and what you certify about your business.</p>
<h2>UEI only, or full registration</h2>
<p>SAM.gov offers two levels. You can get just a <b>Unique Entity ID (UEI)</b>, a 12-character identifier, which is enough for some subcontracting and reporting. To bid on and receive federal contracts yourself you need a <b>full entity registration</b>, which also gives you a UEI. Both are free, and the UEI does not expire.</p>
<h2>What to have ready</h2>
<ul><li>Your legal business name and physical address exactly as the IRS has them, and your taxpayer ID (EIN or SSN).</li>
<li>Bank account and routing details for electronic payment.</li>
<li>The NAICS codes that describe your work. Construction is sector 23; see <a href="/naics/construction/">construction NAICS codes and size standards</a>.</li>
<li>Points of contact for the business, and answers to the representations and certifications (size, ownership, compliance questions).</li></ul>
<h2>How long it takes</h2>
<p>Filling in the registration takes under an hour if your details are ready. SAM.gov says activation can take up to 10 business days after you submit, and it can take longer if your name or taxpayer ID does not match IRS records or a CAGE code check needs documents. Start well before you plan to bid.</p>
<h2>Renew every year</h2>
<p>A registration stays active for one year. You must renew it every 365 days, and SAM.gov recommends starting about 60 days before it expires. If it lapses, the registration becomes inactive: you keep your UEI, but you cannot receive an award until it is active again. Update it any time your bank, address or ownership changes.</p>
<h2>It is free: watch for paid “registration” offers</h2>
<p>Registering, renewing and getting a UEI cost nothing on SAM.gov. Private companies sell registration help and some send official-looking renewal notices. You do not have to pay anyone. Free help is available from the Federal Service Desk and from APEX Accelerators, the government-funded contracting assistance centers.</p>
<h2>After you are active</h2>
<ul><li>Search open opportunities on SAM.gov or in our <a href="/federal-bids/">list of open federal construction bids</a>, filtered by state and NAICS code.</li>
<li>Check your size against the SBA size standard for each code before claiming small-business status on a set-aside.</li>
<li>Read <a href="/guides/how-to-bid-federal-construction-contracts/">how to find and bid on federal construction contracts</a> for bonds, Davis-Bacon wages and notice types.</li></ul>
""",
        "sources": [("SAM.gov: Entity registration", "https://sam.gov/content/entity-registration"),
                    ("SAM.gov: Get started with registration and the Unique Entity ID", "https://sam.gov/entity-registration"),
                    ("APEX Accelerators", "https://www.apexaccelerators.us/")],
    },
    {
        "slug": "federal-construction-bonds-miller-act",
        "title": "Bid, performance and payment bonds on federal construction (Miller Act)",
        "short": "Federal construction bonds",
        "desc": "When federal construction contracts need bonds, how much each bond must cover, the payment protections for $35,000 to $150,000 jobs, and how subcontractors use payment bonds.",
        "tool": ("/federal-bids/", "See open federal construction bids"),
        "body": """
<p>Federal property cannot be liened, so the law protects the government and the people who supply labor and materials through bonds instead. The rules come from the Miller Act (40 U.S.C. chapter 31, subchapter III) and Part 28 of the Federal Acquisition Regulation (FAR).</p>
<h2>Thresholds at a glance</h2>
<div class="tablewrap"><table><thead><tr><th>Contract value</th><th>What is required</th></tr></thead><tbody>
<tr><td>$35,000 or less</td><td>No Miller Act bonds or payment protection required by the FAR.</td></tr>
<tr><td>Over $35,000 up to $150,000</td><td>Payment protection: the contracting officer picks two or more options for you to choose from (see below).</td></tr>
<tr><td>Over $150,000</td><td>A performance bond and a payment bond, plus a bid guarantee with your bid.</td></tr>
</tbody></table></div>
<h2>Performance and payment bonds over $150,000</h2>
<ul><li><b>Performance bond:</b> guarantees the work is finished. Unless the contracting officer sets a lower amount, it must equal 100% of the original contract price, plus 100% of any increase.</li>
<li><b>Payment bond:</b> guarantees that subcontractors and suppliers are paid. It must normally equal 100% of the contract price and can never be less than the performance bond.</li></ul>
<p>You must deliver the bonds before you receive the notice to proceed or start work.</p>
<h2>Bid guarantees</h2>
<p>When performance and payment bonds are required, a bid guarantee (usually a bid bond) is required too. It must be at least 20% of your bid price, up to $3 million. In sealed bidding, a missing or inadequate bid guarantee normally means the bid is rejected, so check the amount and the surety before you submit.</p>
<h2>Jobs between $35,000 and $150,000</h2>
<p>For these contracts the contracting officer selects two or more payment protections, and you furnish one of them:</p>
<ul><li>a payment bond;</li><li>an irrevocable letter of credit;</li><li>a tripartite escrow agreement;</li><li>certificates of deposit from a federally insured institution; or</li><li>a deposit of other acceptable securities such as U.S. bonds or notes.</li></ul>
<h2>Who can write the bond</h2>
<p>Corporate sureties on federal bonds must appear on the Treasury Department’s list of approved sureties (Circular 570), and each bond must be within that surety’s listed underwriting limit. Individual sureties and other security are allowed only under the FAR’s conditions. Ask your surety agent to confirm before you bid.</p>
<h2>For subcontractors and suppliers</h2>
<p>If you work under a prime contractor on a bonded federal job and are not paid, you can claim against the prime’s payment bond instead of filing a lien. Strict deadlines apply, including a notice to the prime contractor within 90 days of your last work for second-tier claimants. Get the bond details from the contracting office early, keep records of your last day of work, and speak to a construction attorney about the deadlines that apply to you.</p>
""",
        "sources": [("FAR 28.101-2: bid guarantee amount", "https://www.acquisition.gov/far/28.101-2"),
                    ("FAR 28.102-1: performance and payment bonds and alternative payment protections", "https://www.acquisition.gov/far/28.102-1"),
                    ("FAR 28.102-2: amount required", "https://www.acquisition.gov/far/28.102-2"),
                    ("Treasury: Surety bonds, Circular 570", "https://www.fiscal.treasury.gov/surety-bonds/")],
    },
]


def build(pages, page, intro):
    idx = "/guides/"
    crumbs = [("/", "ContractorRules"), (idx, "Guides")]
    lis = "".join(f'<li><a href="{idx}{g["slug"]}/"><b>{e(g["title"])}</b></a><br>{e(g["desc"])}</li>' for g in GUIDES)
    body = intro("Contractor guides", "Plain-English explainers on federal bidding and contractor licensing.", crumbs)
    body += f'<section><div class="wrap prose"><ul>{lis}</ul></div></section>'
    pages[idx] = page(idx, "Contractor guides: federal bidding and licensing explained | ContractorRules",
                      "Plain-English guides to bidding on federal construction contracts and to contractor licenses, registrations and permits.", body, "guides")
    for g in GUIDES:
        u = f"{idx}{g['slug']}/"
        src = "".join(f'<li><a href="{s}"{"" if s.startswith("/") else " rel=noopener"}>{e(t)}</a></li>' for t, s in g["sources"])
        more = "".join(f'<li><a href="{idx}{x["slug"]}/">{e(x["title"])}</a></li>' for x in GUIDES if x is not g)
        body = intro(g["title"], e(g["desc"]), crumbs + [(u, g["short"])])
        body += f"""<section><div class="wrap prose">{g["body"]}
<p><a class="btn" href="{g["tool"][0]}">{e(g["tool"][1])}</a></p>
<h2>Sources</h2><ul>{src}</ul>
<p class="note">Written and reviewed by <a href="https://sahirgur.com/" rel="author">Sahir Gür</a>, editor (<a href="/editorial-policy/">editorial policy</a>). Last reviewed {REVIEWED}. General information, not legal advice.</p>
<h2>More guides</h2><ul>{more}</ul></div></section>"""
        pages[u] = page(u, f"{g['title']} | ContractorRules", g["desc"], body, "guides")
    return GUIDES
