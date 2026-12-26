"""Explainer guides: /guides/ and /guides/<slug>/."""
from html import escape as e
from licenses import T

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
<p>If you work under a prime contractor on a bonded federal job and are not paid, you can claim against the prime’s payment bond instead of filing a lien. Strict deadlines apply, including a notice to the prime contractor within 90 days of your last work for second-tier claimants. Get the bond details from the contracting office early, keep records of your last day of work, and speak to a construction attorney about the deadlines that apply to you. The full procedure is in <a href="/guides/miller-act-claim-deadlines/">Miller Act claims: the 90-day notice and the one-year deadline</a>.</p>
""",
        "sources": [("FAR 28.101-2: bid guarantee amount", "https://www.acquisition.gov/far/28.101-2"),
                    ("FAR 28.102-1: performance and payment bonds and alternative payment protections", "https://www.acquisition.gov/far/28.102-1"),
                    ("FAR 28.102-2: amount required", "https://www.acquisition.gov/far/28.102-2"),
                    ("Treasury: Surety bonds, Circular 570", "https://www.fiscal.treasury.gov/surety-bonds/")],
    },
    {
        "slug": "contractor-license-reciprocity-by-state",
        "title": "Contractor license reciprocity: which states waive the trade exam",
        "short": "License reciprocity by state",
        "reviewed": "2026-12-21",
        "desc": "Which state contractor boards waive their trade exam for contractors licensed in another state, which accept the NASCLA commercial exam, and what you still have to do in the new state.",
        "tool": ("/state/", "Check the rules in the state you are moving into"),
        "body": """
<p>No state lets you work on another state’s contractor license. What contractors call “reciprocity” is almost always narrower: the new state’s board agrees to waive its <b>trade exam</b> because you already passed an equivalent one at home. You still apply for a license there, and you still meet everything else the state asks for.</p>
<h2>What reciprocity does and does not waive</h2>
<ul><li><b>Waived:</b> the trade (technical) exam, for classifications the two boards have matched.</li>
<li><b>Not waived:</b> the state’s business and law exam (California, Louisiana, Tennessee, South Carolina and Arizona all keep it), the license application and fees, the license bond, insurance, financial requirements and any local registration.</li>
<li><b>Usually required:</b> a license verification form or letter completed by your home board, an active license in good standing, and no recent discipline. A license you got by grandfathering or by an earlier waiver often does not count.</li></ul>
<h2>Trade exam waivers by state</h2>
<div class="tablewrap"><table><thead><tr><th>State board</th><th>Waives its trade exam for licenses from</th><th>Conditions and notes</th></tr></thead><tbody>
<tr><td>California (CSLB)</td><td>Arizona, Louisiana, Mississippi, Nevada, North Carolina, in matched classifications</td><td>Law and business exam still required; CSLB can still require the trade exam. Since April 25, 2025, an out-of-state general builder who passed the NASCLA Commercial General Building exam and held a license in good standing for 5 years or more can get the B trade exam waived.</td></tr>
<tr><td>Louisiana (LSLBC)</td><td>Boards in Alabama, Arkansas, California, Florida, Georgia, Kentucky (electrical), Mississippi, Nevada, North Carolina, Ohio (some trades), South Carolina, Tennessee, Texas (electrical), Utah; coverage differs by board</td><td>Only the trade exam is waived. No discipline by the home board in the last 3 years; California and Florida licenses need 5 years without sanctions, Nevada 4 years.</td></tr>
<tr><td>Georgia (Residential and General Contractors)</td><td>Louisiana and Mississippi for unlimited commercial general contractors and residential basic contractors</td><td>The board has paused reciprocity applications from North Carolina and Tennessee. Residential applicants need an active license held for the past 3 years, obtained by exam, with no board penalty in that time.</td></tr>
<tr><td>Tennessee (Board for Licensing Contractors)</td><td>Agencies in Alabama (except plumbing), Arkansas (general), Georgia (commercial), Louisiana, Mississippi, North Carolina and other participating states</td><td>Trade exam only; the Tennessee Business and Law exam is not waived. Your home board completes Tennessee’s license verification form.</td></tr>
<tr><td>South Carolina (Contractor’s Licensing Board)</td><td>Alabama, Georgia, Louisiana, Mississippi, North Carolina, Ohio, Tennessee, Texas and Utah, for listed exams only</td><td>Business Management and Law exam required for everyone. Grandfathered or waived licenses do not qualify. The board’s published list is dated February 2019; confirm before applying.</td></tr>
<tr><td>North Carolina (NCLBGC)</td><td>States with comparable licensing that offer the same to North Carolina (G.S. 87-15.1)</td><td>The other state’s board completes North Carolina’s examination waiver form. The board also accepts the NASCLA exam for building and residential classifications.</td></tr>
<tr><td>Arizona (ROC)</td><td>Any state, for a classification the Registrar considers equivalent</td><td>No list of partner states: the waiver is decided on the application. The Statutes and Rules course and exam is not waived.</td></tr>
<tr><td>Nevada (NSCB)</td><td>States the board has found substantially equivalent (licensure by endorsement)</td><td>The board may waive the trade exam and the experience certification.</td></tr>
</tbody></table></div>
<h2>The NASCLA commercial exam: one exam, many states</h2>
<p>The National Association of State Contractors Licensing Agencies (NASCLA) runs an accredited Commercial Building exam that 20 agencies accept in place of their own trade exam, including Alabama, Arizona (B-1 and B-2, exam taken within the past 2 years), Arkansas, California (see above), Florida (state business, finance and building code portions still required), Georgia, Louisiana, Mississippi, Nevada, New Mexico, North Carolina, Oregon, South Carolina, Tennessee, Utah, Virginia and West Virginia. If you expect to work in several of these states, taking the NASCLA exam once can be simpler than chasing bilateral agreements.</p>
<h2>States with no state general contractor license</h2>
<p>Texas, Illinois, Ohio, Colorado and several other states do not license general contractors statewide, so there is nothing to reciprocate: you check city or county rules and any state trade licenses instead. Our <a href="/state/">state guides</a> list who licenses what in each state.</p>
<h2>Washington: registration instead of a license</h2>
<p>Washington does not license general contractors by exam, so there is no exam to waive. Every construction contractor registers with the Department of Labor and Industries (L&amp;I) instead, whatever state they come from. A registration needs a Washington business license, general liability insurance and a continuous contractor surety bond: $30,000 for a general contractor and $15,000 for a specialty contractor, the amounts in force for registrations and renewals since July 1, 2024. A specialty contractor works in one of L&amp;I’s 63 specialties and cannot hire subcontractors; a contractor who subcontracts needs the general registration. Electrical and plumbing work have their own L&amp;I licensing and certification rules.</p>
<h2>How to apply</h2>
<ol><li>Find the target board’s reciprocity or exam waiver form and the classification that matches yours.</li>
<li>Ask your home board to complete the verification part. Many charge a fee; Louisiana’s is $85 per request.</li>
<li>Schedule the target state’s business and law exam.</li>
<li>Submit the license application with the verification, bond, insurance and financial documents the state requires.</li></ol>
""",
        "sources": [("CSLB: Reciprocity requirements", "https://www.cslb.ca.gov/Contractors/Applicants/Reciprocity/Reciprocity_Requirements.aspx"),
                    ("CSLB Industry Bulletin 25-02: NASCLA reciprocity (April 25, 2025)", "https://www.cslb.ca.gov/Resources/IndustryBulletins/2025/Reciprocity%20Bulletin.FINAL.pdf"),
                    ("LSLBC: Reciprocity agreements with other state boards", "https://lslbc.gov/reciprocity/"),
                    ("LSLBC: Verify your license (verification for other state boards)", "https://lslbc.gov/verify-your-license/"),
                    ("Georgia Secretary of State: Residential and General Contractors FAQ", "https://sos.ga.gov/page/residential-and-general-contractors-faqs"),
                    ("Georgia: General contractor reciprocity application", "https://sos.ga.gov/sites/default/files/forms/49%20App%20-Reciprocity%20-Commercial%20General%20Contractor,%20Individual.pdf"),
                    ("Tennessee Board for Licensing Contractors: How to become a licensed contractor", "https://tn.gov/commerce/regboards/contractor/how-to-become-a-licensed-contractor.html"),
                    ("South Carolina LLR: Reciprocity/waiver agreements", "https://llr.sc.gov/clb/PDFFILES/WAIVER%20AGREEMENTS.pdf"),
                    ("N.C. Gen. Stat. 87-15.1: Reciprocity of licensing", "https://www.ncleg.gov/EnactedLegislation/Statutes/PDF/BySection/Chapter_87/GS_87-15.1.pdf"),
                    ("Ariz. Admin. Code R4-9-106: Examinations", "https://www.law.cornell.edu/regulations/arizona/Ariz-Admin-Code-SS-R4-9-106"),
                    ("Nevada NAC 624.615: Licensure in another state", "https://www.law.cornell.edu/regulations/nevada/NAC-624-615"),
                    ("NASCLA: Participating agencies", "https://www.nascla.org/nascla-commercial-exam-participating-state-agencies"),
                    ("Washington L&I: Register as a contractor", "https://www.lni.wa.gov/RegisterAsAContractor"),
                    ("Washington L&I: higher contractor bonds from July 1, 2024", "https://www.lni.wa.gov/news-events/article/24-13/")],
    },
    {
        "slug": "roofing-license-by-state",
        "title": "Roofing license requirements by state",
        "short": "Roofing license by state",
        "desc": "Which states license roofing contractors, which fold roofing into the general contractor rules and which leave it to cities: 25 states, with thresholds, bonds and insurance.",
        "tool": ("/state/", "See contractor licenses by state"),
        "reviewed": "2026-12-18",
        "body": """
<p>There is no national roofing license in the United States. Each state decides, and the answers fall into three groups: states with a credential just for roofers, states where roofing comes under the general contractor or home improvement rules, and states that leave it to cities and counties. This guide covers the 25 states where our state guides document the rule for roofing.</p>
<h2>States with a roofing license or registration of their own</h2>
<div class="tablewrap"><table><thead><tr><th>State</th><th class=num>Credential</th><th class=num>Key requirement</th></tr></thead><tbody><tr><td><a href="/state/illinois/license/">Illinois</a></td><td class=num>Roofing contractor license from the Department of Financial and Professional Regulation (IDFPR), for roofing work anywhere in the state</td><td class=num>State roofing exam for the qualifying party, a bond and proof of insurance</td></tr><tr><td><a href="/state/california/license/">California</a></td><td class=num>C-39 Roofing classification from the Contractors State License Board, for jobs of $1,000 or more and any job that needs a permit</td><td class=num>Workers’ compensation insurance is required for C-39 even with no employees</td></tr><tr><td><a href="/state/florida/license/">Florida</a></td><td class=num>Roofing is a state license category under the Construction Industry Licensing Board; the work needs the state license or a matching local one</td><td class=num>Only small jobs under $2,500 are exempt</td></tr><tr><td><a href="/state/alabama/license/">Alabama</a></td><td class=num>Home builders roofer license for residential roofing over $2,500</td><td class=num>$10,000 bond</td></tr><tr><td><a href="/state/minnesota/license/">Minnesota</a></td><td class=num>Residential roofer license from the Department of Labor and Industry, for roofing-only contractors</td><td class=num>Used instead of the residential building contractor or remodeler license</td></tr><tr><td><a href="/state/oklahoma/license/">Oklahoma</a></td><td class=num>Registration with the Construction Industries Board under the Roofing Contractor Registration Act</td><td class=num>General liability of at least $500,000; commercial roofing needs an endorsement and at least $1,000,000</td></tr></tbody></table></div>
<h2>States where roofing falls under the general rules</h2>
<p>In these states a roofer needs the same license or registration as other contractors doing that kind of work. The threshold is the point at which the requirement starts.</p>
<div class="tablewrap"><table><thead><tr><th>State</th><th class=num>What a roofer needs</th><th class=num>When it applies</th></tr></thead><tbody><tr><td><a href="/state/arizona/license/">Arizona</a></td><td class=num>Registrar of Contractors license</td><td class=num>Jobs over $1,000, and any job that needs a permit</td></tr><tr><td><a href="/state/nevada/license/">Nevada</a></td><td class=num>State Contractors Board license</td><td class=num>Almost all paid work; only repair or maintenance under $1,000 that needs no permit is exempt</td></tr><tr><td><a href="/state/oregon/license/">Oregon</a></td><td class=num>Construction Contractors Board license</td><td class=num>No dollar threshold</td></tr><tr><td><a href="/state/virginia/license/">Virginia</a></td><td class=num>DPOR contractor license, class A, B or C</td><td class=num>Work over $1,000</td></tr><tr><td><a href="/state/washington/license/">Washington</a></td><td class=num>Registration with Labor &amp; Industries as a specialty contractor; roofing is one of 63 specialties</td><td class=num>All construction contractors: bond and liability insurance, no exam</td></tr><tr><td><a href="/state/michigan/license/">Michigan</a></td><td class=num>Maintenance &amp; Alteration Contractor license that lists roofing, or a Residential Builder license</td><td class=num>Residential jobs of $600 or more</td></tr><tr><td><a href="/state/massachusetts/license/">Massachusetts</a></td><td class=num>Home Improvement Contractor registration and a Construction Supervisor License</td><td class=num>A roofer replacing a roof on an owner-occupied house needs both</td></tr><tr><td><a href="/state/maryland/license/">Maryland</a></td><td class=num>Home Improvement Commission license</td><td class=num>Home improvement work; exam, $50,000 of liability insurance and a Guaranty Fund payment</td></tr><tr><td><a href="/state/new-jersey/license/">New Jersey</a></td><td class=num>Home improvement contractor registration with the Division of Consumer Affairs</td><td class=num>Every home improvement business; $500,000 of liability insurance</td></tr><tr><td><a href="/state/pennsylvania/license/">Pennsylvania</a></td><td class=num>Home improvement contractor registration with the Attorney General</td><td class=num>$5,000 or more of home improvement work a year</td></tr><tr><td><a href="/state/tennessee/license/">Tennessee</a></td><td class=num>Home Improvement license in nine counties, or a contractor’s license</td><td class=num>$3,000 to $24,999 for the Home Improvement license; $25,000 and up for the contractor’s license</td></tr><tr><td><a href="/state/south-carolina/license/">South Carolina</a></td><td class=num>Commercial: general contractor license with the roofing classification. Residential: Residential Builders Commission, which registers or licenses specialty contractors such as roofers</td><td class=num>Commercial projects over $10,000</td></tr></tbody></table></div>
<h2>States with no state roofing license</h2>
<p>No state license does not mean no rules. Cities and counties in these states often license or register roofers, and many require a permit to replace a roof.</p>
<div class="tablewrap"><table><thead><tr><th>State</th><th class=num>State rule</th><th class=num>Who to ask instead</th></tr></thead><tbody><tr><td><a href="/state/texas/license/">Texas</a></td><td class=num>No state license for roofers</td><td class=num>Cities handle registration and permits</td></tr><tr><td><a href="/state/colorado/license/">Colorado</a></td><td class=num>No state license</td><td class=num>Cities and counties license roofing as its own class or specialty; Boulder County, for example, lists a roofing license at $150</td></tr><tr><td><a href="/state/new-york/license/">New York</a></td><td class=num>No state license</td><td class=num>Local licensing; in New York City, residential work over $200 needs a Home Improvement Contractor license</td></tr><tr><td><a href="/state/ohio/license/">Ohio</a></td><td class=num>No state roofing license</td><td class=num>The state licenses five commercial trades; other contractors register with cities and counties</td></tr><tr><td><a href="/state/kentucky/license/">Kentucky</a></td><td class=num>No state roofing license</td><td class=num>The state licenses electrical, plumbing and HVAC; cities and counties such as Louisville and Lexington license other contractors</td></tr><tr><td><a href="/state/indiana/license/">Indiana</a></td><td class=num>No state roofing license</td><td class=num>The state licenses only plumbers; cities and counties license other contractors</td></tr><tr><td><a href="/state/missouri/license/">Missouri</a></td><td class=num>No state license</td><td class=num>Cities and counties license contractors; Kansas City and St. Louis run the largest programs</td></tr></tbody></table></div>
<h2>What to check before you take a roofing job</h2>
<ol><li><b>The state rule</b>, from the tables above, and the dollar threshold that triggers it.</li>
<li><b>The city or county.</b> Local registration and permit rules apply even where the state requires nothing.</li>
<li><b>Residential or commercial.</b> Several states split the two: Alabama and Minnesota have residential roofer credentials, Oklahoma adds an endorsement for commercial work, and South Carolina uses different boards.</li>
<li><b>Insurance and bond.</b> Roofing is treated as higher risk than most trades. California requires workers’ compensation for roofers even with no employees, and Oklahoma sets minimum liability limits by type of work.</li></ol>
<h2>Working in more than one state</h2>
<p>A roofing license from one state is not valid in another. Some boards waive the trade exam for contractors licensed elsewhere; see <a href="/guides/contractor-license-reciprocity-by-state/">contractor license reciprocity by state</a>.</p>
<p class="note">Each row summarizes the linked state guide, which lists the agency sources and the date they were last checked. States not in the tables are covered in <a href="/state/">contractor licenses by state</a>.</p>
""",
        "sources": [("ContractorRules: contractor licenses by state (agency sources on each state page)", "/state/"),
                    ("Illinois license guide", "/state/illinois/license/"), ("California license guide", "/state/california/license/"),
                    ("Florida license guide", "/state/florida/license/"), ("Alabama license guide", "/state/alabama/license/"),
                    ("Minnesota license guide", "/state/minnesota/license/"), ("Oklahoma license guide", "/state/oklahoma/license/")],
    },
    {
        "slug": "handyman-license-by-state",
        "title": "Handyman license by state: how big a job can you do without one?",
        "short": "Handyman license by state",
        "desc": "Do handymen need a license? Dollar limits for small jobs in 11 states, the states where a handyman must register at any price, and those that leave it to cities.",
        "tool": ("/state/", "See contractor licenses by state"),
        "reviewed": "2026-12-26",
        "body": """
<p>Most states have no license called a “handyman license”. What decides whether you need one is the size of the job, whether it needs a building permit, and whether it touches a licensed trade. This guide sorts the states in our license guides into three groups, using the figures from each state’s licensing agency or law.</p>
<h2>States with a small-job limit</h2>
<p>Here a handyman can work without a contractor license up to a dollar amount. In most of them the amount includes materials, even when the customer buys nothing separately.</p>
<div class="tablewrap"><table><thead><tr><th>State</th><th>Without a license you can take</th><th>Conditions</th></tr></thead><tbody><tr><td><a href="/state/california/license/">California</a></td><td>Jobs under $1,000</td><td>No building permit needed and no employees or helpers on the job</td></tr><tr><td><a href="/state/arizona/license/">Arizona</a></td><td>Jobs of $1,000 or less, labor and materials</td><td>No building permit needed</td></tr><tr><td><a href="/state/nevada/license/">Nevada</a></td><td>Repair or maintenance under $1,000</td><td>No building permit needed, and not a licensed trade. The Board has no handyman license</td></tr><tr><td><a href="/state/florida/license/">Florida</a></td><td>Jobs under $2,500</td><td>Casual, minor or inconsequential work only</td></tr><tr><td><a href="/state/virginia/license/">Virginia</a></td><td>Jobs of $1,000 or less</td><td>Class C covers contracts over $1,000 and under $30,000</td></tr><tr><td><a href="/state/michigan/residential-builder-license/">Michigan</a></td><td>Residential jobs under $600</td><td>The whole job counts, and it may not be split</td></tr><tr><td><a href="/state/georgia/license/">Georgia</a></td><td>Residential work up to $2,500</td><td>Electrical, plumbing and HVAC work is licensed separately</td></tr><tr><td><a href="/state/alabama/license/">Alabama</a></td><td>Residential work up to $10,000</td><td>Residential roofing needs a license over $2,500</td></tr><tr><td><a href="/state/north-carolina/license/">North Carolina</a></td><td>Projects under $40,000</td><td>This is the general contractor threshold; electrical, plumbing and heating have their own rules</td></tr><tr><td><a href="/state/tennessee/home-improvement-license/">Tennessee</a></td><td>Remodeling under $3,000</td><td>From $3,000 to $24,999 a Home Improvement license is needed in nine counties; from $25,000 a contractor’s license everywhere</td></tr><tr><td><a href="/state/louisiana/license/">Louisiana</a></td><td>Home improvement up to $7,500</td><td>Over $7,500 and up to $75,000 needs a home improvement registration</td></tr></tbody></table></div>
<h2>States where a handyman must register or be licensed</h2>
<p>These states or cities have no small-job limit, or one so low that it covers almost no paid work.</p>
<div class="tablewrap"><table><thead><tr><th>State</th><th>What a handyman needs</th><th>Small-business exemption</th></tr></thead><tbody><tr><td><a href="/state/oregon/license/">Oregon</a></td><td>Construction Contractors Board license</td><td>No dollar threshold</td></tr><tr><td><a href="/state/washington/license/">Washington</a></td><td>Registration with Labor &amp; Industries, a bond and liability insurance</td><td>All construction contractors must register</td></tr><tr><td><a href="/state/new-jersey/license/">New Jersey</a></td><td>Home improvement contractor registration and $500,000 of liability insurance</td><td>Subcontractors must register too</td></tr><tr><td><a href="/state/maryland/license/">Maryland</a></td><td>Maryland Home Improvement Commission license, with an exam</td><td>Applies to anyone who does home improvements for a homeowner</td></tr><tr><td><a href="/state/massachusetts/home-improvement-contractor-registration/">Massachusetts</a></td><td>Home Improvement Contractor registration for work on existing owner-occupied homes of one to four units</td><td>Structural work that needs a permit also needs a Construction Supervisor License</td></tr><tr><td><a href="/state/pennsylvania/license/">Pennsylvania</a></td><td>Registration with the Attorney General</td><td>Under $5,000 of home improvement work in a calendar year is exempt</td></tr><tr><td><a href="/state/minnesota/license/">Minnesota</a></td><td>Residential remodeler or building contractor license</td><td>A certificate of exemption is available under $15,000 of receipts a year</td></tr><tr><td><a href="/state/new-york/nyc-home-improvement-contractor-license/">New York City</a></td><td>Home Improvement Contractor license</td><td>Jobs of $200 or less; the rest of New York State sets local rules</td></tr></tbody></table></div>
<h2>States that leave it to cities and counties</h2>
<p>There is no state license for general repair work, but local registration can still apply.</p>
<div class="tablewrap"><table><thead><tr><th>State</th><th>Who sets the rules</th></tr></thead><tbody><tr><td><a href="/state/texas/handyman-license/">Texas</a></td><td>No state license for handymen. Electrical, plumbing and air conditioning work is state-licensed at any price</td></tr><tr><td><a href="/state/illinois/license/">Illinois</a></td><td>Cities and counties. The state licenses roofers and plumbers</td></tr><tr><td><a href="/state/ohio/license/">Ohio</a></td><td>Cities and counties. The state licenses five commercial trades</td></tr><tr><td><a href="/state/colorado/license/">Colorado</a></td><td>Cities and counties. The state licenses electricians and plumbers</td></tr><tr><td><a href="/state/kentucky/license/">Kentucky</a></td><td>Cities and counties. The state licenses electrical, plumbing and HVAC contractors</td></tr><tr><td><a href="/state/oklahoma/license/">Oklahoma</a></td><td>Cities. The state licenses the building trades and registers roofers</td></tr><tr><td><a href="/state/missouri/license/">Missouri</a></td><td>Cities and counties</td></tr><tr><td><a href="/state/indiana/license/">Indiana</a></td><td>Cities and counties. The state licenses only plumbers</td></tr></tbody></table></div>
<h2>Four rules that apply almost everywhere</h2>
<ol><li><b>Electrical, plumbing and HVAC work is separate.</b> Where the state licenses these trades, a small-job limit for general work does not let a handyman do them.</li>
<li><b>A building permit can end the exemption.</b> California, Arizona and Nevada all require a license when the job needs a permit, even for a few hundred dollars.</li>
<li><b>Splitting a job does not work.</b> California and Michigan say so expressly: the price of the whole job counts, not the price on each invoice.</li>
<li><b>City rules come on top.</b> A state exemption does not remove a city’s own registration, business license or permit rules.</li></ol>
<h2>Example: a $900 bathroom repair</h2>
<p>A handyman quotes $900, materials included, to replace tiles and repair drywall, with no permit needed. Working alone, they can do it without a contractor license in California, Arizona, Virginia and Florida. In Michigan the same job is over the $600 limit and needs a license that lists the trade. In Oregon it needs a license at any price. If the job also moves a water pipe, the plumbing rules apply in all of them.</p>
<h2>If you want to take bigger jobs</h2>
<p>Going over the limit once is enough to need the license, so apply before you quote the larger job. The state guides list the exam, bond, insurance and fees. If you plan to work across a state line, see <a href="/guides/contractor-license-reciprocity-by-state/">contractor license reciprocity by state</a>, and for the difference between the three kinds of paperwork, <a href="/guides/contractor-license-vs-registration-vs-permit/">license vs registration vs permit</a>.</p>
<p class="note">Each row summarizes the linked state guide, which lists the official sources and the date they were last checked. States missing from the tables either have a different structure or are not covered yet: see <a href="/state/">contractor licenses by state</a>.</p>
""",
        "sources": [("CSLB: minor work limit rises to $1,000", "https://www.cslb.ca.gov/Resources/IndustryBulletins/2024/AB%202622%20Implementation.FINAL.pdf"),
                    ("Arizona ROC: license classifications and handyman exemption", "https://azroc.gov/license-classifications"),
                    ("Nevada State Contractors Board: exemptions", "https://www.nvcontractorsboard.com/licensing/exemptions/"),
                    ("Florida Statutes 489.103: exemptions", "https://www.flsenate.gov/Laws/Statutes/2025/489.103"),
                    ("ContractorRules state guides (agency sources on each page)", "/state/")],
    },
    {
        "slug": "miller-act-claim-deadlines",
        "title": "Miller Act claims: the 90-day notice and the one-year deadline",
        "short": "Miller Act claims",
        "desc": "How an unpaid subcontractor or supplier claims on a federal payment bond: who can claim, the 90-day notice, the one-year limit, and the Little Miller Acts of four states.",
        "tool": ("/guides/federal-construction-bonds-miller-act/", "When federal contracts need bonds"),
        "reviewed": "2026-12-26",
        "body": """
<p>You cannot put a lien on federal property. If a prime contractor on a federal construction job does not pay, the Miller Act gives unpaid subcontractors and suppliers a claim on the prime’s <b>payment bond</b> instead. The claim has two deadlines, and missing either one normally ends it.</p>
<h2>The two deadlines</h2>
<div class="tablewrap"><table><thead><tr><th>Your contract is with</th><th>Written notice to the prime contractor</th><th>Earliest you can sue</th><th>Latest you can sue</th></tr></thead><tbody>
<tr><td>The prime contractor</td><td>Not required by the Act</td><td>90 days after your last labor or materials, if still unpaid</td><td>One year after your last labor or materials</td></tr>
<tr><td>A subcontractor, not the prime</td><td>Within 90 days of your last labor or materials</td><td>90 days after your last labor or materials, if still unpaid</td><td>One year after your last labor or materials</td></tr>
</tbody></table></div>
<p>The clock runs from the last day you did the work or supplied the material that the claim is for. It does not run from the invoice date or from the day the whole project finished.</p>
<h2>Example with dates</h2>
<p>A supplier delivers pipe to a subcontractor on a Navy job. The last delivery is on April 7, 2027, and the subcontractor never pays. The supplier has no contract with the prime, so written notice must be given to the prime by <b>July 6, 2027</b>, which is 90 days later. The lawsuit must be filed by <b>April 7, 2028</b>.</p>
<h2>Who can claim</h2>
<ul><li><b>First tier:</b> anyone with a direct contract with the prime contractor, whether a subcontractor or a supplier.</li>
<li><b>Second tier:</b> anyone with a direct contract with a subcontractor, if they give the 90-day notice.</li>
<li><b>Further down:</b> the Act describes only these two groups. A supplier to a second-tier company should not count on the bond.</li></ul>
<h2>What the notice must say and how to send it</h2>
<p>The notice must state the amount claimed with substantial accuracy and name the party you supplied or worked for. It must be delivered in a way that gives written, third-party proof of delivery, or in a way a U.S. marshal could serve a summons. A phone call or a text message to the site manager is not enough.</p>
<h2>How to get the bond</h2>
<p>Ask the contracting officer. Under the Federal Acquisition Regulation, on request the officer must give a subcontractor or supplier the name and address of the surety. For contracts that are not for commercial products or services, the officer must also give the penal amount of the bond and a copy of it, and may charge a reasonable fee for copying.</p>
<h2>Where the case is filed</h2>
<p>The suit is brought in the name of the United States for the use of the person suing, in the federal district court for the place where the contract was performed, whatever the amount. A waiver of the right to sue on the bond is valid only if it is in writing, signed by the person giving it up, and signed after they supplied labor or materials. A clause in the original subcontract that gives up the right in advance does not count.</p>
<h2>Little Miller Acts: state and local projects</h2>
<p>The federal act covers only federal contracts. Every state has its own rules for state, county and city jobs, often called a “Little Miller Act”. The thresholds and deadlines differ, so never apply the federal ones to a school or a city road. Four examples:</p>
<div class="tablewrap"><table><thead><tr><th>State</th><th>When a bond is required</th><th>Points to note</th></tr></thead><tbody>
<tr><td>Florida (s. 255.05)</td><td>State contracts over $100,000. Local governments may exempt contracts of $200,000 or less</td><td>A claimant with no contract with the prime serves a notice to contractor within 45 days of starting, and a notice of nonpayment no later than 90 days after finishing. Suit within one year of finishing</td></tr>
<tr><td>Texas (Gov’t Code 2253.021)</td><td>Payment bond over $25,000, or over $50,000 when the owner is a municipality. Performance bond over $100,000</td><td>The two bonds have different thresholds, so a job can have one without the other</td></tr>
<tr><td>California (Civil Code 9550)</td><td>Payment bond on public works contracts over $25,000</td><td>This section does not cover contracts with state entities, which have their own rule in the Public Contract Code</td></tr>
<tr><td>North Carolina (G.S. 44A-26 to 28)</td><td>Projects over $300,000, for each contract over $50,000. For state agencies the project threshold is $500,000</td><td>Notice within 120 days for a claimant with no contract with the contractor. Suit within one year of the last work or of final settlement, whichever is later</td></tr>
</tbody></table></div>
<h2>Protect your claim from the first day</h2>
<ol><li>Ask for a copy of the payment bond before you start, not after a payment is late.</li>
<li>Keep dated delivery tickets and daily reports, because the last date decides both deadlines.</li>
<li>Put the 90-day date in your calendar at every delivery if you work for a subcontractor.</li>
<li>Speak to a construction attorney well before the year is over. Negotiating with the prime or the surety does not by itself stop the clock.</li></ol>
""",
        "sources": [("40 U.S.C. 3133: rights of persons furnishing labor or material", "https://www.law.cornell.edu/uscode/text/40/3133"),
                    ("40 U.S.C. 3131: bonds of contractors of public buildings or works", "https://www.law.cornell.edu/uscode/text/40/3131"),
                    ("FAR 28.106-6: furnishing information", "https://www.acquisition.gov/far/28.106-6"),
                    ("Florida Statutes 255.05", "https://www.flsenate.gov/Laws/Statutes/2026/255.05"),
                    ("Texas Government Code 2253.021", "https://statutes.capitol.texas.gov/Docs/GV/htm/GV.2253.htm"),
                    ("California Civil Code 9550", "https://california.public.law/codes/civil_code_section_9550"),
                    ("North Carolina G.S. Chapter 44A, Article 3", "https://ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_44A/Article_3.html")],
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
<p class="note">Written and reviewed by <a href="https://sahirgur.com/" rel="author">Sahir Gür</a>, editor (<a href="/editorial-policy/">editorial policy</a>). Last reviewed {g.get('reviewed', REVIEWED)}. General information, not legal advice.</p>
<h2>More guides</h2><ul>{more}</ul></div></section>"""
        pages[u] = page(u, f"{g['title']} | ContractorRules", g["desc"], body, "guides")
    return GUIDES
