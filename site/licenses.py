"""State contractor license guides. Every figure is taken from the issuing agency or the statute and
re-checked on CHECKED. Approved by the site owner on 2026-11-23."""

CHECKED = "2026-11-23"

T = lambda head, rows: ('<div class="tablewrap"><table><thead><tr>' + "".join(f"<th{' class=num' if i else ''}>{h}</th>" for i, h in enumerate(head))
                        + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td{' class=num' if i else ''}>{c}</td>" for i, c in enumerate(r)) + "</tr>" for r in rows)
                        + "</tbody></table></div>")

GUIDES = [
    {
        "code": "CA", "slug": "california", "name": "California", "agency": "Contractors State License Board (CSLB)",
        "answer": "Yes. California licenses almost all construction work through the Contractors State License Board (CSLB), for jobs of $1,000 or more and for any job that needs a permit.",
        "facts": [("Licensing agency", "CSLB"), ("License needed from", "$1,000"), ("Contractor bond", "$25,000"), ("Experience", "4 years")],
        "body": """
<h2>When you need a license</h2>
<p>You need a CSLB license when labor and materials on a job add up to $1,000 or more. The limit was $500 until January 1, 2025, when AB 2622 raised it.</p>
<p>The exemption has two conditions. It does not apply if the work needs a building permit, or if you use any employees or helpers on the job. In either case you need a license even when the price is under $1,000. Splitting a larger project into smaller contracts to stay under the limit is not allowed.</p>
<h2>How to get a license</h2>
<ol>
<li><b>Choose a classification.</b> A is general engineering, B is general building, B-2 is residential remodeling, and the C classes cover specialty trades such as C-10 electrical and C-36 plumbing.</li>
<li><b>Name a qualifying individual.</b> Every classification on a license needs one. For a company this is the responsible managing officer or employee.</li>
<li><b>Show experience.</b> The qualifier needs four years of journey-level experience (or higher) within the last ten years.</li>
<li><b>Apply and get fingerprinted.</b> File the application with the $450 fee. Every applicant goes through a Live Scan background check.</li>
<li><b>Pass the exams.</b> The Law and Business exam, the trade exam for your classification, and an open-book asbestos exam.</li>
<li><b>Post the bond and pay the license fee.</b> CSLB sends a bond and fee letter once the exams are passed.</li>
</ol>
<h2>Costs</h2>
{costs}
<p class="note">The initial license fee covers two years.</p>
<h2>Insurance</h2>
<p>Workers' compensation insurance is already required for roofing (C-39), concrete (C-8), HVAC (C-20), asbestos abatement (C-22) and tree service (D-49) contractors, even with no employees.</p>
<p>For every other classification, the rule that all contractors carry workers' compensation was moved from January 1, 2026 to January 1, 2028 by SB 1455. Until then, a contractor with no employees in those classes can still file an exemption. Many guides still give the 2026 date.</p>
<p>A limited liability company also needs liability insurance and an LLC employee/worker bond.</p>
""",
        "costs": [["Application fee", "$450"], ["Initial license fee, sole owner", "$200"], ["Initial license fee, other businesses", "$350"],
                  ["Contractor bond", "$25,000"], ["Bond of qualifying individual, when required", "$25,000"]],
        "links": [("CSLB: before applying for the exam", "https://www.cslb.ca.gov/Contractors/Applicants/Contractors_License/Exam_Application/Before_Applying_For_License.aspx"),
                  ("CSLB: issuing your license (fees and bonds)", "https://web.cslb.ca.gov/contractors/applicants/contractors_license/exam_application/Issuing_My_License.aspx"),
                  ("CSLB bulletin: minor work limit rises to $1,000", "https://www.cslb.ca.gov/Resources/IndustryBulletins/2024/AB%202622%20Implementation.FINAL.pdf"),
                  ("CSLB bulletin: SB 1455 workers' comp changes", "https://www.cslb.ca.gov/Resources/IndustryBulletins/2024/SB%201455%20changes.FINAL.pdf")],
    },
    {
        "code": "TX", "slug": "texas", "name": "Texas", "agency": "No state general contractor license",
        "answer": "Texas has no statewide general contractor license, exam or bond. The state licenses specific trades — electrical, HVAC, plumbing — and cities handle registration and permits.",
        "facts": [("State GC license", "None"), ("Electrical and HVAC", "TDLR"), ("Plumbing", "TSBPE"), ("HVAC Class A insurance", "$300,000")],
        "body": """
<h2>Trades the state licenses</h2>
<p>These trades need a state license no matter how small the job:</p>
<ul>
<li><b>Electrical</b>, licensed by the Texas Department of Licensing and Regulation (TDLR): apprentice, journeyman and master electricians, and electrical contractors.</li>
<li><b>Air conditioning and refrigeration</b>, also licensed by TDLR. See the HVAC section below.</li>
<li><b>Plumbing</b>, licensed by the Texas State Board of Plumbing Examiners (TSBPE): tradesman-limited, journeyman and master plumbers. Master plumbers can contract for plumbing work directly.</li>
<li>TDLR also licenses irrigators and water well drillers.</li>
</ul>
<h2>Trades with no state license</h2>
<p>General contractors, remodelers, roofers, painters and handymen do not need a state license in Texas.</p>
<h2>Handyman work in Texas</h2>
<p>There is no state handyman license. A handyman can do general repairs, carpentry, drywall, painting, flooring and similar work without a state license, but the line is the trade, not the size of the job: any electrical, plumbing or air conditioning work needs a state-licensed person, however small it is. A handyman who takes on that work must either hold the license or hire a licensed trade. Many cities also require a permit, and sometimes contractor registration, for work beyond minor repairs.</p>
<h2>How to check a Texas contractor</h2>
<ul>
<li><b>Electricians and HVAC contractors:</b> search the TDLR license database by name or license number.</li>
<li><b>Plumbers:</b> use the Texas State Board of Plumbing Examiners license lookup.</li>
<li><b>General contractors and remodelers:</b> there is no state license to check, so ask for the city registration where it applies, proof of general liability insurance, references, and which licensed electrical, plumbing and HVAC companies they will use.</li>
</ul>
<h2>How to become a general contractor in Texas</h2>
<p>Because the state issues no general contractor license, there is no state application, exam or bond to complete. What a general contractor does need is local and practical:</p>
<ol>
<li><b>Register with the city where you will work, if it asks.</b> Many cities require contractors to register with the building department before pulling permits, and each city runs its own process. Check with the permit office where the job is.</li>
<li><b>Get a sales and use tax permit</b> from the Texas Comptroller.</li>
<li><b>Carry the insurance</b> your clients and the city require.</li>
<li><b>Use state-licensed trades</b> for any electrical, plumbing or air conditioning work on the job. The general contractor does not need those licenses, but the people doing that work do.</li>
</ol>
<h2>City rules in Houston, Dallas, Austin and San Antonio</h2>
<p>The four largest cities handle general contractors in four different ways:</p>
<div class="tablewrap"><table><thead><tr><th>City</th><th>General contractor</th><th>Licensed trades</th></tr></thead><tbody>
<tr><td>Houston</td><td>No city license or registration. A building permit can be bought by the owner, an agent or a contractor.</td><td>Master electricians, electrical contractors, master plumbers and air conditioning contractors register their state license with the city before buying trade permits.</td></tr>
<tr><td>Dallas</td><td>City contractor registration before a permit is issued. The city’s form treats residential and commercial general contractors, roofing, fence, foundation, demolition and pool contractors as general contractors. A homeowner working on their own home can file a homeowner’s exemption instead.</td><td>Trade contractors register too; the city’s permitting system will not issue a permit to a contractor whose registration or insurance has lapsed.</td></tr>
<tr><td>Austin</td><td>Register once with Building and Trade Contractor Services through an Austin Build + Connect account and a letter of authorization; you get a contractor PIN. No annual renewal unless your name, address or agents change.</td><td>Trade contractors register with their state license and update the registration every year.</td></tr>
<tr><td>San Antonio</td><td>Commercial general contractors: no license or registration. Residential work needs one of the two registrations below.</td><td>All state-licensed contractors register with Development Services before any permit is issued; first registrations are made in person.</td></tr>
</tbody></table></div>
<h3>San Antonio’s two residential registrations</h3>
<div class="tablewrap"><table><thead><tr><th></th><th>Home Improvement Contractor</th><th>Residential Building Contractor</th></tr></thead><tbody>
<tr><td>Covers</td><td>Non-structural remodeling, repair, replacement, conversions</td><td>New homes, structural alterations, additions, foundation repairs, detached accessory buildings over 300 sq ft</td></tr>
<tr><td>Fee</td><td>$150 for two years</td><td>$170 for two years</td></tr>
<tr><td>Liability insurance per occurrence</td><td>$300,000</td><td>$500,000</td></tr>
<tr><td>Liability insurance, total</td><td>$600,000</td><td>$1,000,000</td></tr>
<tr><td>Products and completed operations</td><td>$300,000</td><td>$500,000</td></tr>
<tr><td>Also required</td><td>FBI background check, photo ID</td><td>FBI background check, photo ID, and a residential ICC certification (or one the building official approves) held by the registrant or an agent</td></tr>
</tbody></table></div>
<p>Every other city sets its own rules, so check with the permit office where the job is.</p>
<h2>HVAC contractor license</h2>
<p>A Class A license covers equipment of any size. A Class B license is limited to systems of up to 25 tons of cooling or 1.5 million BTU per hour of heating. To qualify you need 48 months of practical experience under a licensed contractor within the last 72 months, then pass the exam. The license must be renewed every year, and you must carry commercial general liability insurance while it is active.</p>
{costs}
""",
        "costs": [["Class A: per occurrence (property damage and bodily injury)", "$300,000"], ["Class A: aggregate", "$600,000"],
                  ["Class A: products and completed operations aggregate", "$300,000"]],
        "costs_head": ["HVAC Class A minimum insurance", "Amount"],
        "links": [("TDLR: apply for an air conditioning and refrigeration contractor license", "https://www.tdlr.texas.gov/acr/contractor-apply.htm"),
                  ("Texas State Board of Plumbing Examiners", "https://tsbpe.texas.gov/"),
                  ("16 Tex. Admin. Code § 75.40: contractor insurance requirements", "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-75-40"),
                  ("TDLR: license search", "https://www.tdlr.texas.gov/LicenseSearch/"),
                  ("Houston Permitting Center: Commercial Permitting 101 (who can purchase a permit)", "https://www.houstonpermittingcenter.org/sites/g/files/nwywnm431/files/2025-09/Commercial%20Permitting%20101_BuildExpo%202025%20%281%29.pdf"),
                  ("Houston Permitting Center: Master Plumber Registration", "https://www.houstonpermittingcenter.org/hpwcode1165"),
                  ("City of Dallas: Application for Contractor Registration (general contractor)", "https://dallas.gov/departments/sustainabledevelopment/buildinginspection/DCH%20documents/pdf/BI_GeneralContractor_RegistrationForm_10-16-2017.pdf"),
                  ("City of Dallas: Homeowner’s Exemption from Registration as a Contractor", "https://dallas.gov/departments/sustainabledevelopment/buildinginspection/DCH%20documents/HOMEOWNERS%20EXEMPTION%20FROM%20REG-Acc.pdf"),
                  ("City of Austin: Contractor Registration", "https://www.austintexas.gov/development-services/contractor-registration"),
                  ("City of San Antonio: Building and Home Improvement contractor registration", "https://www.sa.gov/Directory/Departments/DSD/Contractor/Building-Home-Improvement")],
        "checked": "2026-12-21",
    },
    {
        "code": "FL", "slug": "florida", "name": "Florida", "agency": "Construction Industry Licensing Board (CILB)",
        "answer": "Yes. Florida licenses contractors through the Construction Industry Licensing Board (CILB), part of the Department of Business and Professional Regulation (DBPR). Only small jobs under $2,500 are exempt.",
        "facts": [("Licensing agency", "CILB / DBPR"), ("Small-job exemption", "under $2,500"), ("Experience", "4 years"), ("Credit score", "660+")],
        "body": """
<h2>When you need a license</h2>
<p>Most construction work in Florida needs a license. The exemption in section 489.103(9) of the Florida Statutes covers only work that is casual, minor or inconsequential and where the total contract price for labor, materials and everything else is under $2,500. Older guides often say $1,000.</p>
<h2>Certified or registered</h2>
<ul>
<li><b>Certified</b> contractors pass the state exam and meet the experience and financial requirements. A certified license is valid anywhere in Florida and renews on August 31 of even-numbered years.</li>
<li><b>Registered</b> contractors hold a local county or city license. A registered license is valid only in that area and renews on August 31 of odd-numbered years.</li>
</ul>
<h2>How to get a certified license</h2>
<ol>
<li><b>Experience.</b> Four years in the license category, including at least one year as a supervisor. Up to three years of college credit or military service can count toward the four years, but not toward the supervisory year. General and building contractors must show experience in four of six listed work areas.</li>
<li><b>Exam.</b> Pass the Florida contractor exam: the trade portion and the business and finance portion. People already certified in another category skip business and finance.</li>
<li><b>Credit.</b> Submit a credit report with a FICO score of 660 or higher. With a lower score you must complete a board-approved 14-hour financial responsibility course. There is no minimum net worth.</li>
<li><b>Insurance.</b> Show the liability coverage below, plus workers' compensation or an exemption, before the license goes active.</li>
</ol>
<h2>Insurance</h2>
{costs}
<h2>Florida contractor license types</h2>
<p>Section 489.105(3) of the Florida Statutes splits the state’s contractor categories into two divisions:</p>
<div class="tablewrap"><table><thead><tr><th>Division</th><th>License</th><th>What it covers</th></tr></thead><tbody>
<tr><td>I</td><td>General contractor</td><td>Any work that needs a license under the chapter, with no limit on building type or height</td></tr>
<tr><td>I</td><td><a href="/state/florida/certified-building-contractor/">Building contractor</a></td><td>Commercial and residential buildings up to three stories, and non-structural remodeling or repair of any building</td></tr>
<tr><td>I</td><td>Residential contractor</td><td>One-, two- and three-family homes of up to two habitable stories</td></tr>
<tr><td>II</td><td>Sheet metal</td><td>Sheet metal work, including air-handling systems and ductwork</td></tr>
<tr><td>II</td><td>Roofing</td><td>Roofing, including waterproofing, roof coatings and skylights</td></tr>
<tr><td>II</td><td>Class A, B and C air conditioning</td><td>A: any size system. B: up to 25 tons of cooling and 500,000 Btu of heating per system. C: servicing only, and no new Class C licenses since 1988</td></tr>
<tr><td>II</td><td>Mechanical</td><td>Heating, cooling, boilers and piping, including gas and fuel lines</td></tr>
<tr><td>II</td><td>Commercial pool/spa, residential pool/spa, pool/spa servicing</td><td>Building, repairing or servicing pools and spas, in the scope of each license</td></tr>
<tr><td>II</td><td>Plumbing</td><td>Drainage, water supply, venting and gas piping inside buildings</td></tr>
<tr><td>II</td><td>Underground utility and excavation</td><td>Main sewer, water and storm lines and utility lines up to the meter</td></tr>
<tr><td>II</td><td>Solar</td><td>Solar water heating, pool heating and photovoltaic systems</td></tr>
<tr><td>II</td><td>Pollutant storage systems</td><td>Installing and repairing pollutant storage tanks</td></tr>
<tr><td>II</td><td>Specialty contractor</td><td>One phase of construction in a category the board sets by rule, such as gypsum drywall (below)</td></tr>
</tbody></table></div>
<p>Electrical and alarm system contractors are not in this list: they are licensed under a separate part of the same chapter (sections 489.501 to 489.538) by the Electrical Contractors’ Licensing Board.</p>
<h2>Specialty licenses, such as gypsum drywall</h2>
<p>Besides the main categories, the Construction Industry Licensing Board offers certified specialty licenses for narrower trades. The list includes specialty structure (such as aluminum enclosures and door and window installation), gypsum drywall, swimming pool specialties, marine, glass and glazing, tower, building demolition, irrigation and industrial facilities. A gypsum drywall specialty contractor installs drywall and the metal framing and accessories that go with it, including non-load-bearing metal studs. Specialty applicants follow the same application, exam and insurance process as other certified contractors.</p>
<h2>Changes to local licensing since 2021</h2>
<p>Florida has moved contractor licensing away from cities and counties in several steps:</p>
<ul>
<li><b>2021:</b> HB 735 preempted local licensing of trades outside the state’s categories, such as painting, cabinetry and ornamental iron installation.</li>
<li><b>2023:</b> HB 1383 (Chapter 2023-271) told the board to create more certified specialty categories and listed job scopes that local governments may not license, including painting, flooring, cabinetry, interior remodeling that needs no state-licensed task, driveway and tennis court installation, handyman services, and decorative stone, tile, marble, granite or terrazzo installation.</li>
<li><b>July 1, 2025:</b> local governments may only license specialty trades that substantially correspond to a specialty license offered by the state board, and may not require a local or state license to get a permit for work that does not correspond to a state license type. Holders of former local specialty licenses can apply for the matching state certified license.</li>
</ul>
<p>In practice, a painter or flooring installer no longer needs a county license in Florida, while work in a state category, from roofing to drywall, needs the right state or matching local license.</p>
""",
        "costs": [["General and building contractors", "$300,000", "$50,000"], ["All other categories", "$100,000", "$25,000"]],
        "costs_head": ["Category", "Public liability", "Property damage"],
        "links": [("DBPR: construction industry FAQs", "https://www2.myfloridalicense.com/construction-industry/faqs/"),
                  ("Florida Statutes 489.103: exemptions", "https://www.flsenate.gov/Laws/Statutes/2025/489.103"),
                  ("DBPR: construction industry hot topics (local licensing changes)", "https://www2.myfloridalicense.com/construction-industry/hot-topics/"),
                  ("Chapter 2023-271, Laws of Florida (HB 1383)", "https://laws.flrules.org/2023/271"),
                  ("Florida Statutes 489.105: definitions and contractor categories", "https://www.flsenate.gov/Laws/Statutes/2026/489.105")],
        "checked": "2026-12-21",
    },
    {
        "code": "NY", "slug": "new-york", "name": "New York", "agency": "Local: NYC DCWP and DOB, counties",
        "answer": "New York State has no general contractor license. Licensing is local, and New York City is the strictest: residential work over $200 needs a Home Improvement Contractor license.",
        "facts": [("State GC license", "None"), ("NYC license needed over", "$200"), ("NYC bond or trust fund", "$20,000 / $200"), ("NYC license fee", "$50–$250")],
        "body": """
<h2>New York City</h2>
<p>Contractors in the five boroughs may need two separate credentials from two city agencies.</p>
<h3>Home Improvement Contractor license (DCWP)</h3>
<p>The Department of Consumer and Worker Protection (DCWP) issues this license. You need it for construction, repair, remodeling or other home improvement work on residential land or buildings when the job is over $200. That includes work such as patios, porches, sidewalks, swimming pools and terraces.</p>
<p>To apply you need:</p>
<ul>
<li>A passing score on the Home Improvement exam (two attempts are included in the license fee)</li>
<li>Either enrollment in the DCWP Trust Fund ($200) or a $20,000 surety bond</li>
<li>Fingerprints for the owners and officers</li>
<li>An insurance certificate naming DCWP as certificate holder, and proof of workers' compensation coverage or an exemption</li>
<li>EPA lead-safe (RRP) or lead abatement certification, or a signed affirmation that you will not need it</li>
<li>A New York State sales tax ID</li>
</ul>
{costs}
<h3>General Contractor registration (DOB)</h3>
<p>The Department of Buildings (DOB) registers general contractors who pull permits. You must register to build a new one-, two- or three-family home. Alterations to one- to four-family homes and individual apartments need both the DCWP license and DOB registration.</p>
<h2>Outside New York City</h2>
<p>Nassau, Suffolk, Westchester, Rockland and Putnam counties, and some cities, run their own home improvement licensing. Requirements and fees differ, so check with the county consumer affairs office where the job is.</p>
<h2>State-level requirements</h2>
<p>The New York State Department of Labor licenses asbestos, crane and some other specialty work, and contractors on public works projects must register with it.</p>
""",
        "costs": [["License fee, depending on the filing date", "$50–$250"], ["Trust Fund enrollment, or", "$200"], ["Surety bond instead of the Trust Fund", "$20,000"],
                  ["Two more exam attempts, after two failed ones", "$50"]],
        "checked": "2026-12-13",
        "costs_head": ["NYC Home Improvement Contractor costs", "Amount"],
        "links": [("NYC DCWP: Home Improvement Contractor license checklist", "https://www.nyc.gov/site/dca/businesses/license-checklist-home-improvement-contractor.page"),
                  ("NYC Business: Home Improvement Contractor license", "https://nyc-business.nyc.gov/nycbusiness/description/home-improvement-contractor-license"),
                  ("NYC DOB: contractors", "https://www.nyc.gov/site/buildings/industry/contractors.page")],
    },
    {
        "code": "AZ", "slug": "arizona", "name": "Arizona", "agency": "Registrar of Contractors (ROC)",
        "answer": "Yes. The Arizona Registrar of Contractors (ROC) licenses commercial, residential and dual contractors statewide. A license is needed for jobs over $1,000 and for any job that needs a permit.",
        "facts": [("Licensing agency", "ROC"), ("License needed over", "$1,000"), ("Residential GC bond", "from $9,000"), ("Recovery fund, new", "$370")],
        "body": """
<h2>When you need a license</h2>
<p>Under Arizona's handyman exemption, you can work without a license only when labor and materials total $1,000 or less and the job does not need a building permit. If a permit is required, you need a license whatever the price. Bills to raise the limit have been filed in recent sessions, but none has become law.</p>
<h2>Commercial, residential or dual</h2>
<ul>
<li><b>Commercial:</b> A (general engineering), B-1 and B-2 (general commercial) and the C specialty classes.</li>
<li><b>Residential:</b> B (general residential), B-3 to B-10 and the R specialty classes.</li>
<li><b>Dual:</b> KA, KB-1, KB-2 and the CR classes, which cover both residential and commercial work.</li>
</ul>
<h2>How to get a license</h2>
<ol>
<li><b>Name a qualifying party.</b> The qualifying party must be regularly employed by the business and have the experience for the classification.</li>
<li><b>Pass the exams.</b> The qualifying party passes the Statutes and Rules exam and the trade exam, unless they qualify for an in-state or out-of-state waiver. For B-1, B-2, KB-1 and KB-2, the NASCLA commercial building exam can replace the ROC trade exam.</li>
<li><b>Background check, ID and bond.</b> Everyone listed on the application submits a background check and ID, and the bond goes in with a bond verification form.</li>
<li><b>Apply and pay.</b> Residential and dual applicants also pay into the Residential Contractors' Recovery Fund.</li>
</ol>
<h2>Fees for a new license</h2>
{costs}
<p class="note">License fees cover two years. Residential and dual renewals carry a $270 recovery fund assessment.</p>
<h2>Bonds</h2>
<p>The bond depends on the license scope and the yearly volume you expect. A residential general contractor expecting less than $750,000 a year posts a $9,000 bond; $750,000 or more posts $15,000. Commercial bonds go up to $50,000 for more than $10 million a year. A dual license adds the residential and commercial amounts together.</p>
<p>Instead of paying the recovery fund assessment, a residential contractor can post a $200,000 bond. The fund can repay a homeowner harmed by a licensed residential contractor up to $30,000.</p>
""",
        "costs": [["General commercial (A, B-1, B-2)", "$200", "$580", "–", "$780"], ["Specialty commercial (C)", "$100", "$480", "–", "$580"],
                  ["General residential (B, B-3 to B-10)", "$180", "$320", "$370", "$870"], ["Specialty residential (R)", "$80", "$270", "$370", "$720"],
                  ["General dual (KA, KB-1, KB-2)", "$200", "$480", "$370", "$1,050"], ["Specialty dual (CR)", "$100", "$380", "$370", "$850"]],
        "costs_head": ["Classification", "Application", "License", "Recovery fund", "Total"],
        "links": [("ROC: license classifications and handyman exemption", "https://azroc.gov/license-classifications"),
                  ("ROC: license and renewal fees", "https://www.azroc.gov/licensing-fees"),
                  ("ROC: bond information", "https://azroc.gov/bond-information")],
    },
]

GUIDES += [
    {
        "code": "GA", "slug": "georgia", "name": "Georgia", "agency": "State Licensing Board for Residential and General Contractors",
        "answer": "Yes. Georgia licenses residential and general contractors through a state board under the Secretary of State, for residential work over $2,500 and for commercial general contracting.",
        "facts": [("Licensing board", "SLBRGC"), ("Residential license from", "over $2,500"), ("Commercial GC net worth", "$150,000"), ("Residential net worth", "$25,000")],
        "body": """
<h2>When you need a license</h2>
<p>Under Title 43, Chapter 41 of the Georgia Code, residential contracting where the value of the work is more than $2,500 needs a residential contractor license, and general (commercial) contracting needs a general contractor license. Specialty trade contractors such as electricians, plumbers and HVAC contractors are licensed separately and do not need this license when they stay within their trade.</p>
<h2>License types</h2>
<ul>
<li><b>Residential-Basic:</b> detached one- and two-family homes and townhouses.</li>
<li><b>Residential-Light Commercial:</b> everything in Residential-Basic plus multifamily and smaller multi-use commercial buildings.</li>
<li><b>General Contractor:</b> commercial work without a project limit, with a separate limited-tier license for smaller projects.</li>
</ul>
<h2>Requirements</h2>
{costs}
<p>Applicants pass the board's exam for the license type, show qualifying experience and apply through the Secretary of State's online system (GOALS). Residential contractors complete continuing education every year: 3 hours for Residential-Basic and 6 hours for Residential-Light Commercial. Commercial general contractors do not have a continuing education requirement.</p>
<h2>Reciprocity</h2>
<p>Georgia has reciprocity agreements with Louisiana and Mississippi for unlimited commercial general contractors and Residential-Basic contractors.</p>
""",
        "costs": [["Residential-Basic", "$25,000", "$300,000 per occurrence"], ["Residential-Light Commercial", "$25,000", "$500,000 per occurrence"],
                  ["Commercial General Contractor", "$150,000", "Set by board rules"]],
        "costs_head": ["License", "Minimum net worth", "General liability insurance"],
        "links": [("Georgia Secretary of State: residential and general contractors FAQ", "https://sos.ga.gov/page/residential-and-general-contractors-faqs"),
                  ("Licensure comparison chart (PDF)", "https://sos.ga.gov/49-reference-licensure-comparison-chart"),
                  ("Georgia Code Title 43, Chapter 41", "https://law.justia.com/codes/georgia/title-43/chapter-41/")],
    },
    {
        "code": "NC", "slug": "north-carolina", "name": "North Carolina", "agency": "Licensing Board for General Contractors (NCLBGC)",
        "answer": "Yes. North Carolina requires a general contractor license from the NCLBGC for any project costing $40,000 or more. Each license carries a limit on project size tied to the contractor's finances.",
        "facts": [("Licensing board", "NCLBGC"), ("License needed from", "$40,000"), ("Limited license, per project", "up to $750,000"), ("Unlimited license bond option", "$1,000,000")],
        "body": """
<h2>When you need a license</h2>
<p>Under G.S. 87-1, anyone who bids on, builds, superintends or manages the construction of a building, highway, public utility, grading or other improvement where the cost of the undertaking is $40,000 or more is a general contractor and must be licensed. The threshold was raised from $30,000 in 2023. Licensed electrical, plumbing, heating and fire sprinkler contractors working within their own trade are covered by separate rules.</p>
<h2>Limitations: how big a project you can take</h2>
{costs}
<p>Instead of showing working capital or net worth, an applicant can post a surety bond in the amount shown. The intermediate and unlimited working capital must be shown in an audited financial statement or an agreed-upon procedures report from a CPA.</p>
<h2>Classifications: what kind of work</h2>
<p>Separately from the limitation, each license lists one or more classifications, such as building, residential, highway or public utilities. The qualifier passes the exam for each classification.</p>
""",
        "costs": [["Limited", "Up to $750,000", "$17,000 working capital or $80,000 net worth", "$175,000"],
                  ["Intermediate", "Up to $1,500,000", "$75,000 working capital", "$500,000"],
                  ["Unlimited", "No limit", "$150,000 working capital", "$1,000,000"]],
        "costs_head": ["Limitation", "Single project value", "Financial requirement", "Or surety bond"],
        "links": [("N.C. General Statutes 87-1", "https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_87/GS_87-1.html"),
                  ("21 NCAC 12A .0204: license limitations", "https://regulations.justia.com/states/north-carolina/title-21/chapter-12/subchapter-a/section-0200/section-12a-0204"),
                  ("NC Licensing Board for General Contractors", "https://www.nclbgc.org/")],
    },
    {
        "code": "WA", "slug": "washington", "name": "Washington", "agency": "Department of Labor & Industries (L&I)",
        "answer": "Washington does not license general contractors by exam, but every construction contractor must register with the Department of Labor & Industries, post a bond and carry liability insurance.",
        "facts": [("Registering agency", "L&I"), ("General contractor bond", "$30,000"), ("Specialty contractor bond", "$15,000"), ("Liability insurance", "$250,000")],
        "body": """
<h2>Who must register</h2>
<p>All construction contractors in Washington must register with L&I. There is no general contractor exam. Contractors register either as a <b>general contractor</b>, who can do most kinds of construction work and hire subcontractors, or as a <b>specialty contractor</b> in one of 63 specialties such as roofing, painting or HVAC. A specialty contractor can only work in its specialty and cannot hire subcontractors.</p>
<h2>How to register</h2>
<ol>
<li>Register your business with the Department of Revenue and get a UBI number.</li>
<li>Buy a continuous contractor surety bond, or set up an assignment of savings, in the amount below.</li>
<li>Buy general liability insurance with L&I listed as certificate holder.</li>
<li>Submit the Application for Contractor Registration with the fee. The bond and insurance must show your exact business name.</li>
</ol>
<h2>Bond and insurance</h2>
{costs}
<p>Bond amounts rose on July 1, 2024, the first increase since 2001; contractors move to the new amount at their next renewal. L&I can require a larger bond from contractors with court judgments against them.</p>
<p>Electricians, plumbers and some other trades also need a separate trade license or certificate.</p>
""",
        "costs": [["General contractor bond", "$30,000"], ["Specialty contractor bond", "$15,000"],
                  ["General liability insurance", "$250,000 combined, or $200,000 public liability and $50,000 property damage"]],
        "costs_head": ["Requirement", "Amount"],
        "links": [("L&I: contractor registration", "https://lni.wa.gov/licensing-permits/contractors/"),
                  ("L&I news: higher contractor bonds from July 1, 2024", "https://www.lni.wa.gov/news-events/article/24-13/")],
    },
    {
        "code": "NV", "slug": "nevada", "name": "Nevada", "agency": "Nevada State Contractors Board (NSCB)",
        "answer": "Yes. Nevada licenses almost all paid construction work through the State Contractors Board. Only repair or maintenance under $1,000 that needs no permit is exempt, and every license has a monetary limit and a bond set by the Board.",
        "facts": [("Licensing board", "NSCB"), ("License needed from", "$1,000"), ("Bond range", "$1,000–$500,000"), ("Experience", "4 years")],
        "body": """
<h2>When you need a license</h2>
<p>Nevada's contractor law covers nearly all construction for pay. The main exemption, in NRS 624.031, is work to repair or maintain property worth less than $1,000 including labor and materials, and only if no building permit is required and the work is not a licensed trade. The Board does not issue a handyman license.</p>
<h2>How a Nevada license works</h2>
<ul>
<li><b>Classification:</b> A (general engineering), B (general building) or one of the C specialty classifications.</li>
<li><b>Monetary limit:</b> the largest single contract the license allows, set by the Board from the applicant's financial statement. A limit of $10,000 or more requires a financial statement prepared by a CPA.</li>
<li><b>Bond:</b> set by the Board between $1,000 and $500,000 based on the license type, monetary limit, financial responsibility and experience. It can be a surety bond or a cash deposit.</li>
</ul>
<h2>How to get a license</h2>
<ol>
<li>Show at least four years of experience in the classification.</li>
<li>Pass the management exam and any required trade exam (given by PSI).</li>
<li>Submit the financial statement for the monetary limit you request.</li>
<li>File the bond and proof of workers' compensation insurance or an exemption.</li>
</ol>
<p>Residential contractors also pay into the Residential Recovery Fund, based on their monetary limit.</p>
""",
        "costs": [],
        "links": [("NSCB: exemptions (NRS 624.031)", "https://www.nvcontractorsboard.com/licensing/exemptions/"),
                  ("NSCB: bonds", "https://nvcontractorsboard.com/bonds"),
                  ("NSCB license application (PDF)", "https://www.nvcontractorsboard.com/wp-content/uploads/2025/04/License-App.pdf")],
    },
    {
        "code": "IL", "slug": "illinois", "name": "Illinois", "agency": "Local, plus state roofing and plumbing licenses",
        "answer": "Illinois has no statewide general contractor license. The state licenses roofing contractors (IDFPR) and plumbers (IDPH); general contractors are licensed by cities and counties, most strictly in Chicago.",
        "facts": [("State GC license", "None"), ("Roofing", "IDFPR license"), ("Plumbing", "IDPH license"), ("Chicago GC classes", "A to E")],
        "body": """
<h2>State-level licenses</h2>
<ul>
<li><b>Roofing:</b> anyone doing roofing work anywhere in Illinois needs a roofing contractor license from the Illinois Department of Financial and Professional Regulation (IDFPR). The qualifying party passes the state roofing exam, and the license requires a bond and proof of insurance.</li>
<li><b>Plumbing:</b> plumbers and plumbing contractors are licensed by the Illinois Department of Public Health (IDPH).</li>
</ul>
<h2>General contractors: local rules</h2>
<p>General contractors, remodelers and most other trades are licensed, if at all, by the city or county where the work is. Requirements vary widely, so check with the local building department before you bid.</p>
<h2>Chicago</h2>
<p>The City of Chicago requires a general contractor license for most building construction, alteration, repair and demolition work in the city. Licenses come in five classes, A to E, based on the value of the projects you take on, and the required insurance rises with the class. Electrical, plumbing and other trades need their own city licenses.</p>
""",
        "costs": [],
        "links": [("IDFPR: roofing contractor", "https://idfpr.illinois.gov/profs/roof.html"),
                  ("City of Chicago: general contractor license", "https://www.chicago.gov/city/en/depts/bldgs/supp_info/TLdetails/GC.html")],
    },
]

GUIDES += [
    {
        "code": "OH", "slug": "ohio", "name": "Ohio", "agency": "Local governments, plus the Ohio Construction Industry Licensing Board (OCILB) for five trades",
        "answer": "Ohio has no statewide general contractor license. The state licenses five commercial trades through the OCILB; general contractors register with the cities and counties where they work.",
        "facts": [("State GC license", "None"), ("State trade licenses", "OCILB"), ("Trades licensed", "5"), ("GC registration", "Local")],
        "body": """
<h2>What the state licenses</h2>
<p>The Ohio Construction Industry Licensing Board, part of the Ohio Department of Commerce, licenses commercial contractors in five trades: <b>electrical, plumbing, HVAC, hydronics and refrigeration</b>. If your company does any of that work, a qualified person on staff needs the OCILB license for that trade.</p>
<h2>General contractors and remodelers</h2>
<p>For general construction and remodeling outside those trades, Ohio leaves licensing to local governments. Columbus, Cleveland, Cincinnati and many other cities require contractors to register or hold a city license before they pull permits, with their own insurance and bond rules. Check with the building department in each city or county where you plan to work.</p>
<h2>Other state requirements</h2>
<ul><li>Register your business with the Ohio Secretary of State.</li>
<li>Employers must carry workers’ compensation through the Ohio Bureau of Workers’ Compensation, Ohio’s state fund.</li></ul>
""",
        "costs": [],
        "links": [("Ohio Department of Commerce", "https://com.ohio.gov/")],
    },
    {
        "code": "PA", "slug": "pennsylvania", "name": "Pennsylvania", "agency": "Office of Attorney General (home improvement registration)",
        "answer": "Pennsylvania has no state general contractor license, but anyone doing $5,000 or more of home improvement work a year must register with the Attorney General. Cities such as Philadelphia add their own licenses.",
        "facts": [("State GC license", "None"), ("HIC registration from", "$5,000 a year"), ("Liability insurance", "$50,000 / $50,000"), ("Registration valid", "2 years")],
        "body": """
<h2>Home improvement contractor registration</h2>
<p>Under the Home Improvement Consumer Protection Act, contractors who perform home improvements on residential property in Pennsylvania must register with the Office of Attorney General and use their PA HIC number on contracts and advertising. Contractors who do less than $5,000 of home improvement work in a calendar year are exempt.</p>
{costs}
<p>There is no exam. Registrations last two years and must be renewed. A home improvement contract that does not meet the Act’s requirements can be void and unenforceable by the contractor, so the written contract matters as much as the registration.</p>
<h2>Commercial work and local licenses</h2>
<p>The state does not license general contractors for commercial work. Philadelphia, Pittsburgh and other municipalities have their own contractor licenses and permit rules, and trades such as plumbing and electrical are often licensed locally.</p>
""",
        "costs": [["Personal injury liability insurance", "at least $50,000"], ["Property damage insurance", "at least $50,000"]],
        "costs_head": ["Requirement", "Minimum"],
        "links": [("PA Attorney General: home improvement contractor registration", "https://hic.attorneygeneral.gov/"),
                  ("PA Attorney General: registration information for contractors", "https://www.attorneygeneral.gov/businesses-and-organizations/home-improvement-contractor-registration/")],
    },
    {
        "code": "MI", "slug": "michigan", "name": "Michigan", "agency": "Department of Licensing and Regulatory Affairs (LARA)",
        "answer": "Yes, for residential work. Michigan requires a Residential Builder or Maintenance & Alteration Contractor license from LARA for residential jobs of $600 or more. There is no state license for commercial general contracting.",
        "facts": [("Licensing agency", "LARA"), ("Residential license from", "$600"), ("Prelicensure course", "60 hours"), ("Exam", "PSI")],
        "body": """
<h2>Two residential licenses</h2>
<ul><li><b>Residential Builder:</b> new homes and any residential construction, remodeling or repair.</li>
<li><b>Maintenance & Alteration (M&A) Contractor:</b> limited to the specific trades listed on the license, such as roofing, siding, carpentry or basement waterproofing.</li></ul>
<h2>How to get licensed</h2>
<ol><li>Complete 60 hours of approved prelicensure education, with at least 6 hours in each required subject, such as business management and estimating, and design and building science.</li>
<li>Apply to LARA online or on paper.</li>
<li>After LARA approves the application, pass the state exam, which is given by PSI.</li></ol>
<p>Electrical, plumbing and mechanical work need separate trade licenses. Commercial general contracting has no state license, but local permits and codes still apply.</p>
""",
        "costs": [],
        "links": [("LARA: residential builders and M&A contractors", "https://www.michigan.gov/lara/bureau-list/bcc/Sections/Licensing-Section"),
                  ("LARA: prelicensure education requirements", "https://www.michigan.gov/lara/bureau-list/bcc/Sections/Licensing-Section/residential-builders/forms/prelicensure-education-requirements-for-residential-builder-and-maintenance-alteration-contractor-a")],
    },
    {
        "code": "VA", "slug": "virginia", "name": "Virginia", "agency": "Department of Professional and Occupational Regulation (DPOR), Board for Contractors",
        "answer": "Yes. Virginia requires a DPOR contractor license for construction, repair or improvement work over $1,000. The class (A, B or C) depends on the size of your contracts, and the thresholds were raised in 2025.",
        "facts": [("Licensing board", "Board for Contractors"), ("License needed from", "over $1,000"), ("Class A net worth", "$45,000"), ("Class B net worth", "$15,000")],
        "body": """
<h2>License classes</h2>
{costs}
<p>Annual revenue limits also apply to Class B and C licenses; check the current limits with DPOR before you choose a class. Contracts that exceed your class are not allowed, so pick the class for the largest jobs you expect.</p>
<h2>Requirements</h2>
<ul><li>A designated employee or qualified individual with experience in each specialty on the license.</li>
<li>A Board-approved pre-license course, and for Class A and B, passing the exams.</li>
<li>For Class A and B, proof of net worth ($45,000 and $15,000), or a $50,000 surety bond instead.</li></ul>
<p>Each license also lists specialties (for example building, electrical or plumbing) that limit the type of work. Trade workers such as electricians and plumbers need individual tradesman licenses as well.</p>
""",
        "costs": [["Class C", "Over $1,000 and under $30,000"], ["Class B", "$30,000 to under $150,000"], ["Class A", "$150,000 or more"]],
        "costs_head": ["Class", "Single contract or project"],
        "links": [("DPOR: contractor licensing step guide (PDF)", "https://www.dpor.virginia.gov/sites/default/files/boards/Contractors/Contractors_Step_Guide.pdf"),
                  ("Statement of consumer protections (DPOR form)", "https://ris.dls.virginia.gov/uploads/18VAC50/forms/Contractor%20Statement%20of%20Consumer%20Protections-20250609100802.pdf")],
    },
    {
        "code": "TN", "slug": "tennessee", "name": "Tennessee", "agency": "Board for Licensing Contractors (Department of Commerce & Insurance)",
        "answer": "Yes. Tennessee requires a contractor’s license for projects of $25,000 or more, and a Home Improvement license for residential remodeling from $3,000 to $24,999 in nine counties.",
        "facts": [("Licensing board", "Board for Licensing Contractors"), ("Contractor license from", "$25,000"), ("Home improvement license", "$3,000–$24,999"), ("HI counties", "9")],
        "body": """
<h2>Contractor’s license ($25,000 and up)</h2>
<p>Any project where the total cost is $25,000 or more needs a contractor’s license from the Board for Licensing Contractors, in every county. Licensing includes a trade exam and a business and law exam, a financial statement that sets your monetary limit, and proof of insurance. From July 1, 2026, the Board’s exams are given by Prov.</p>
<h2>Home Improvement license ($3,000 to $24,999)</h2>
<p>Residential remodeling where the total cost, labor and materials included, is from $3,000 to less than $25,000 needs a Home Improvement license in the counties that adopted the law: Bradley, Davidson, Hamilton, Haywood, Knox, Marion, Robertson, Rutherford and Shelby.</p>
{costs}
<p>The Home Improvement license does not cover electrical, gas, mechanical, HVAC or plumbing work, which have their own licenses, including limited licenses for electrical and plumbing jobs under $25,000.</p>
""",
        "costs": [["Exam", "None"], ["Application fee", "$250 for a two-year license"]],
        "costs_head": ["Home Improvement license", "Detail"],
        "links": [("Tennessee Board for Licensing Contractors", "https://www.tn.gov/commerce/regboards/contractor"),
                  ("Home Improvement license requirements", "https://www.tn.gov/commerce/regboards/hi/application-requirements-process.html")],
    },
]

GUIDES += [
    {
        "code": "NJ", "slug": "new-jersey", "name": "New Jersey", "agency": "Division of Consumer Affairs (home improvement registration)",
        "answer": "New Jersey has no state general contractor license, but every home improvement contractor business must register with the Division of Consumer Affairs and carry $500,000 of liability insurance. Towns cannot issue permits to unregistered contractors.",
        "facts": [("State GC license", "None"), ("HIC registration", "Required"), ("Liability insurance", "$500,000 per occurrence"), ("Exam", "None")],
        "body": """
<h2>Home improvement contractor registration</h2>
<p>Under the Contractors’ Business Registration Act, businesses that do home improvement work in New Jersey must register with the Division of Consumer Affairs and show their registration number (NJHIC#) at their place of business and in all advertising. Subcontractors of a contractor must register too.</p>
{costs}
<p>There is no exam. Since January 1, 2006, municipalities may not issue construction permits to a home improvement contractor who is required to register but has not.</p>
<h2>Other licenses</h2>
<p>Electrical contractors, master plumbers and HVACR contractors are licensed by their own state boards. Contractors that raise homes for flood protection also register as home elevation contractors, with extra insurance. Commercial-only general contractors generally follow local rules and public-works prequalification instead.</p>
""",
        "costs": [["Commercial general liability insurance", "at least $500,000 per occurrence"], ["Application fee", "$110 (non-refundable)"]],
        "costs_head": ["Requirement", "Amount"],
        "links": [("NJ Division of Consumer Affairs: home improvement contractors FAQ", "https://njconsumeraffairs.gov/hic/Pages/FAQ.aspx"),
                  ("NJ Business Action Center: home improvement contractor quick start (PDF)", "https://www.nj.gov/state/bac/assets/pdf/quick-start/home-improvement-contractor.pdf")],
    },
    {
        "code": "MA", "slug": "massachusetts", "name": "Massachusetts", "agency": "Office of Consumer Affairs (HIC) and Office of Public Safety and Inspections (CSL)",
        "answer": "Massachusetts has no single general contractor license. Most residential contractors need a Home Improvement Contractor (HIC) registration, a Construction Supervisor License (CSL), or both, depending on the work.",
        "facts": [("HIC registration", "OCABR"), ("Construction supervisor", "CSL (OPSI)"), ("Out-of-state licenses", "Not recognized"), ("Portal", "MA Contractor Hub")],
        "body": """
<h2>Home Improvement Contractor (HIC) registration</h2>
<p>Contractors doing home improvement work on existing owner-occupied homes of one to four units must register with the Office of Consumer Affairs and Business Regulation. Registration and renewal are done online through the MA Contractor Hub. Registered contractors must follow the law’s rules on written contracts, payments and advertising, and homeowners can claim against a guaranty fund. New construction, buildings of more than four units and investment or vacation properties are outside the HIC law.</p>
<h2>Construction Supervisor License (CSL)</h2>
<p>Structural work that needs a building permit must be overseen by a licensed construction supervisor or a registered design professional. The CSL is a competency license with experience and exam requirements, issued by the Office of Public Safety and Inspections. It comes in unrestricted, restricted and specialty types.</p>
<h2>Which one you need</h2>
<p>A roofer replacing a roof on an owner-occupied house, for example, needs both. A contractor building a new home needs a CSL but not an HIC registration. The state publishes a table of which work requires an HIC registration, a CSL or a permit. Massachusetts does not recognize contractor licenses from other states.</p>
""",
        "costs": [],
        "links": [("Mass.gov: Home Improvement Contractor registration", "https://mass.gov/info-details/home-improvement-contractor-registration-and-renewal"),
                  ("Mass.gov: when is a Construction Supervisor License required?", "https://www.mass.gov/info-details/when-is-a-construction-supervisor-license-required")],
    },
    {
        "code": "MD", "slug": "maryland", "name": "Maryland", "agency": "Maryland Home Improvement Commission (MHIC)",
        "answer": "Yes, for home improvement work. Maryland requires a license from the Maryland Home Improvement Commission, with an exam, $50,000 of liability insurance and a payment into the Guaranty Fund.",
        "facts": [("Licensing body", "MHIC"), ("Liability insurance", "$50,000"), ("Guaranty Fund (new license)", "$100"), ("Exam", "PSI")],
        "body": """
<h2>Who needs an MHIC license</h2>
<p>Anyone who performs or agrees to perform a home improvement for a homeowner in Maryland needs a contractor license from the Maryland Home Improvement Commission. Salespeople who sell home improvements for a licensed contractor need their own salesperson license. Maryland dropped the separate subcontractor license in 2016.</p>
<h2>Requirements</h2>
<ul><li>Pass the MHIC contractor exam, given by PSI.</li>
<li>Show financial solvency and file proof of at least $50,000 of general liability insurance, kept in force at all times.</li>
<li>Register any trade name and, for companies, show good standing.</li></ul>
{costs}
<h2>The Guaranty Fund</h2>
<p>Licensed contractors pay into a Guaranty Fund that compensates homeowners for unworkmanlike or incomplete work. A homeowner can recover up to $20,000, and up to $100,000 can be paid for the acts of one contractor; the contractor must then repay the Fund.</p>
""",
        "costs": [["Guaranty Fund, original license", "$100 every two years"], ["Guaranty Fund, renewal", "$175 every two years"]],
        "costs_head": ["Payment", "Amount"],
        "links": [("Maryland Home Improvement Commission", "https://labor.maryland.gov/License/mhic/"),
                  ("MHIC license categories and requirements", "https://labor.maryland.gov/license/mhic/mhiclicreq.shtml")],
    },
    {
        "code": "CO", "slug": "colorado", "name": "Colorado", "agency": "Local governments, plus DORA for electrical and plumbing",
        "answer": "Colorado has no statewide general contractor license. Cities and counties license general contractors, and the state licenses only electricians and plumbers through DORA.",
        "facts": [("State GC license", "None"), ("State trade licenses", "Electrical, plumbing"), ("State agency", "DORA"), ("GC licensing", "City or county")],
        "body": """
<h2>Electrical and plumbing: state licenses</h2>
<p>The State Electrical Board and State Plumbing Board, part of the Department of Regulatory Agencies (DORA), license electricians and plumbers and register electrical and plumbing contractors. These licenses are required wherever you work in the state.</p>
<p>A state license does not replace local registration. The Pikes Peak Regional Building Department, for example, requires state-licensed electrical and plumbing contractors to register with it before working in its area, and Denver requires plumbing contractors to renew their state contractor and master plumber cards with DORA before renewing the Denver license.</p>
<h2>General contractors: local licenses</h2>
<p>Colorado has no statewide general contractor license. Cities, counties and regional building departments license general contractors, so you need a license from each jurisdiction where you pull permits. Most use three building classes plus specialty classes:</p>
<ul><li><b>Class A:</b> unlimited general building, including large commercial work.</li><li><b>Class B:</b> limited commercial building.</li><li><b>Class C:</b> residential construction.</li><li><b>Class D or specialty:</b> single trades such as roofing or mechanical (HVAC).</li></ul>
<p>Classes A, B and C usually require passing the matching ICC National Standard exam: F11 (or the newer G11) for Class A, F12 or G12 for Class B, and F13 or G13 for Class C. Mechanical licenses often require the G29 Master Mechanical exam.</p>
<h2>Examples of local fees</h2>
{local}
<p class="note">Fees as published by each jurisdiction; a dash means the class is not listed in that source. Denver licenses are renewed every one to three years, depending on the license type.</p>
<h2>Denver</h2>
<p>The first step is a supervisor certificate: you must hold one, or employ someone who does, before Denver will issue a contractor license. A Colorado electrical or plumbing license can take the place of a supervisor certificate for those trades. Denver does not accept contractor licenses or certificates from other counties or states.</p>
<h2>Reciprocity between Colorado jurisdictions</h2>
<p>Some cities accept a license from another Colorado jurisdiction in place of their own exam. Thornton, for example, lists reciprocity with Arvada, Loveland, Grand Junction, Park County, the Pikes Peak Regional Building Department (Colorado Springs), Sterling and Wheat Ridge, and Centennial accepts a current Denver or Aurora license as proof for its Class A, B and C licenses. Check each city's list before you apply; Denver accepts none.</p>
<h2>Statewide requirements for every contractor</h2>
<ul><li>Register your business with the Colorado Secretary of State.</li><li>Employers must carry workers’ compensation insurance.</li></ul>
""",
        "checked": "2026-12-08",
        "local": [["Boulder County", "$350", "$300", "$250", "Roofing $150, residential mechanical $175"],
                  ["Centennial", "$255", "$155", "$105", "–"],
                  ["Englewood", "$225", "–", "–", "–"]],
        "costs": [],
        "links": [("Denver: contractor licensing", "https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Community-Planning-and-Development/Contractor-Licensing"),
                  ("Colorado DORA: Division of Professions and Occupations", "https://dpo.colorado.gov/"),
                  ("Boulder County: contractor license (fees by class)", "https://bouldercounty.gov/property-and-land/land-use/building/building-publications/contractor-license-b60/"),
                  ("Centennial: contractor license classes and fees", "https://www.centennialco.gov/files/sharedassets/public/v/8/documents/building/contractor-license-classification-and-fee-schedule-ada.pdf"),
                  ("Thornton: contractor license packet (reciprocity, ICC exams)", "https://www.thorntonco.gov/media/file/contractor-license-packet"),
                  ("El Paso County: Pikes Peak Regional Building Department licensing", "https://bocc.elpasoco.com/volunteer-old-draft/pikes-peak-regional-building-department-licensing-committee/")],
    },
    {
        "code": "SC", "slug": "south-carolina", "name": "South Carolina", "agency": "Contractor’s Licensing Board and Residential Builders Commission (LLR)",
        "answer": "Yes. South Carolina licenses commercial general and mechanical contractors for projects over $10,000 through the Contractor’s Licensing Board, and residential builders through a separate Residential Builders Commission.",
        "facts": [("Commercial license from", "over $10,000"), ("Commercial board", "Contractor’s Licensing Board"), ("Residential", "Residential Builders Commission"), ("Agency", "LLR")],
        "body": """
<h2>Commercial: Contractor’s Licensing Board</h2>
<p>General and mechanical contracting where the total cost of construction is more than $10,000 needs a license from the South Carolina Contractor’s Licensing Board. The threshold was raised from $5,000 in 2023. Licenses are issued in classifications (for example building, roofing or swimming pools for general contractors, and electrical, plumbing or HVAC for mechanical contractors) and in groups that set the largest project you may take on, based on your financial statement.</p>
<h2>Residential: Residential Builders Commission</h2>
<p>Residential construction is regulated separately by the Residential Builders Commission, which licenses residential builders and registers or licenses residential specialty contractors such as roofers, residential electricians and plumbers. A Residential Builder license, or a general contractor license with the swimming pools classification, is also needed to build or repair residential pools over the $10,000 threshold.</p>
<p>Owners should check that a contractor’s license group covers the value of the contract; fines can apply to both the owner and the contractor.</p>
""",
        "costs": [],
        "links": [("SC Contractor’s Licensing Board FAQ", "https://llr.sc.gov/clb/faq.aspx"),
                  ("SC LLR: 2023 legislative update (PDF)", "https://www.llr.sc.gov/clb/PDFFiles/CLB2023LegislativeUpdate.pdf")],
    },
]

GUIDES += [
    {
        "code": "AL", "slug": "alabama", "name": "Alabama", "agency": "Licensing Board for General Contractors and Home Builders Licensure Board",
        "answer": "Yes. Alabama licenses residential work over $10,000 through the Home Builders Licensure Board, residential roofing over $2,500, and commercial and industrial work through a separate Licensing Board for General Contractors.",
        "facts": [("Residential license from", "over $10,000"), ("Residential roofing from", "over $2,500"), ("Roofer bond", "$10,000"), ("Boards", "2")],
        "body": """
<h2>Residential: Home Builders Licensure Board</h2>
<p>Construction, remodeling, repair or improvement of a residential structure needs a home builders license (limited or unlimited) when the cost, labor and materials included, is over $10,000. Residential roofing over $2,500 needs a home builders roofer license and a $10,000 bond.</p>
<p>Subcontractors employed by a licensed builder do not need their own residential license, and work on manufactured homes is regulated by a different commission.</p>
<h2>Commercial: Licensing Board for General Contractors</h2>
<p>Commercial, industrial and public construction above the board’s dollar threshold needs a general contractor license from the Licensing Board for General Contractors, in one or more classifications, with financial statements and insurance. The commercial threshold was raised by law in 2024, so older guides may show an outdated amount; confirm the current figure with the board.</p>
<p>Electrical, HVAC, plumbing and gas work are licensed by their own state boards.</p>
""",
        "costs": [],
        "links": [("Alabama Home Builders Licensure Board", "https://hblb.alabama.gov/"), ("Alabama Licensing Board for General Contractors", "https://genconbd.alabama.gov/")],
    },
    {
        "code": "LA", "slug": "louisiana", "name": "Louisiana", "agency": "Louisiana State Licensing Board for Contractors (LSLBC)",
        "answer": "Yes. Louisiana requires a commercial license for commercial projects of $50,000 or more, a residential license for residential work over $75,000, and a home improvement registration for work on existing homes from $7,500 to $75,000.",
        "facts": [("Commercial license from", "$50,000"), ("Residential license from", "over $75,000"), ("Home improvement registration", "$7,500–$75,000"), ("Board", "LSLBC")],
        "body": """
<h2>License types</h2>
{costs}
<p>Commercial means any project except residential structures of no more than four dwelling units. Subcontractors and specialty trades on commercial projects of $50,000 or more also need a license, and hazardous materials work needs a license for any amount.</p>
<h2>Home improvement registration</h2>
<p>Remodeling and repair of existing homes valued over $7,500 and up to $75,000 needs a home improvement registration; it does not cover swimming pools. Contractors holding a residential license, or a commercial license with the building construction classification, do not need a separate registration.</p>
""",
        "costs": [["Commercial license", "Commercial projects of $50,000 or more"], ["Residential license", "Residential construction or home improvement over $75,000"],
                  ["Home improvement registration", "Work on existing homes over $7,500 up to $75,000"], ["Mold remediation license", "Remediation projects of $7,500 or more"]],
        "costs_head": ["Credential", "When it is required"],
        "links": [("LSLBC: types of licenses", "https://lslbc.gov/types-of-licenses/")],
    },
    {
        "code": "MN", "slug": "minnesota", "name": "Minnesota", "agency": "Department of Labor and Industry (DLI)",
        "answer": "Yes, for residential work. Minnesota requires a residential building contractor or residential remodeler license from DLI for contractors working directly for owners of one- to four-unit homes, unless their residential receipts stay under $15,000 a year.",
        "facts": [("Licensing agency", "DLI"), ("Exemption", "under $15,000 a year"), ("Continuing education", "14 hours / 2 years"), ("Licensed", "the business")],
        "body": """
<h2>Two residential licenses</h2>
<ul><li><b>Residential building contractor:</b> new homes and all remodeling work.</li>
<li><b>Residential remodeler:</b> work on existing structures only; cannot build new homes or detached garages.</li></ul>
<p>Roofing-only contractors can hold a residential roofer license instead. Owners who build or improve homes for resale need a license too, as do companies installing residential solar panels.</p>
<h2>Requirements</h2>
<ul><li>The license is issued to the business, which names a qualifying person who passes the state exam.</li>
<li>The qualifying person completes 14 hours of approved continuing education every two years, including one hour on the energy code and one on business management.</li>
<li>Liability insurance, workers’ compensation compliance, an active filing with the Secretary of State, and a payment into the contractor recovery fund.</li></ul>
<h2>Small contractors</h2>
<p>Contractors whose gross annual receipts from residential work requiring a license are under $15,000 can file for a certificate of exemption instead. If receipts go over $15,000 in a year, they must surrender the certificate and get a license.</p>
""",
        "costs": [],
        "links": [("Minnesota DLI: residential contractor licensing", "https://dli.mn.gov/business/residential-contractors/residential-contractor-licensing"),
                  ("Minnesota Statutes 326B.805", "https://www.revisor.mn.gov/statutes/cite/326B.805")],
    },
    {
        "code": "OR", "slug": "oregon", "name": "Oregon", "agency": "Construction Contractors Board (CCB)",
        "answer": "Yes. Oregon requires a Construction Contractors Board license for virtually all construction work done for pay, with no dollar threshold. Licensing takes a 16-hour course, an exam, a bond and insurance.",
        "facts": [("Licensing board", "CCB"), ("Dollar threshold", "None"), ("Pre-license training", "16 hours"), ("Residential GC bond", "$25,000")],
        "body": """
<h2>How to get licensed</h2>
<ol><li>Choose a Responsible Managing Individual (RMI), an owner or manager of the business, who completes 16 hours of pre-license training and passes the Oregon exam.</li>
<li>Register the business with the Oregon Secretary of State.</li>
<li>Pick an endorsement (residential, commercial or both, general or specialty), which sets your bond and insurance.</li>
<li>File the surety bond and proof of liability insurance with the CCB as certificate holder, and apply.</li></ol>
<h2>Residential bonds and insurance</h2>
{costs}
<p>Bond amounts rose on January 1, 2024. Commercial endorsements have their own, higher bond and insurance requirements and need documented experience.</p>
""",
        "costs": [["Residential general contractor", "$25,000 bond", "$500,000 per occurrence"], ["Residential specialty contractor", "$20,000 bond", "see CCB endorsement chart"]],
        "costs_head": ["Endorsement", "Bond", "Liability insurance"],
        "links": [("Oregon CCB: get a license", "https://www.oregon.gov/ccb/Pages/ccb%20license.aspx"), ("CCB endorsement chart (PDF)", "https://www.oregon.gov/ccb/Documents/Endorsement%20Chart.pdf")],
    },
    {
        "code": "UT", "slug": "utah", "name": "Utah", "agency": "Division of Professional Licensing (DOPL)",
        "answer": "Yes. Utah licenses contractors through DOPL. General contractor classifications (B100, R100, E100 and others) need a 30-hour pre-licensure course, two years of paid experience and the Utah Contractor Business and Law exam.",
        "facts": [("Licensing agency", "DOPL"), ("Pre-licensure course", "25 + 5 hours"), ("Experience (GC)", "2 years / 4,000 hours"), ("Exam", "Business and Law")],
        "body": """
<h2>General contractor classifications</h2>
<ul><li><b>B100</b> General Contractor</li><li><b>R100</b> Residential and Small Commercial Contractor</li><li><b>E100</b> General Engineering Contractor</li>
<li><b>P200 / P201</b> General and Residential Plumbing Contractor</li><li><b>E200 / E201</b> General and Residential Electrical Contractor</li></ul>
<p>Specialty contractors (the S classifications, such as HVAC) have their own, lighter requirements.</p>
<h2>Requirements for a general contractor license</h2>
<ul><li>A 25-hour pre-licensure course plus a 5-hour business and law course from an approved provider.</li>
<li>At least two years (4,000 hours) of paid construction experience.</li>
<li>Passing the Utah Contractor Business and Law exam.</li>
<li>General liability insurance and, depending on your financial answers on the application, a license bond.</li></ul>
<p>Plumbing and electrical contractors must also be or employ licensed master plumbers or electricians.</p>
""",
        "costs": [],
        "links": [("Utah DOPL: general contractor license", "https://commerce.utah.gov/dopl/contracting/apply-for-a-license/general-contractor/"),
                  ("Utah DOPL: contracting FAQ", "https://commerce.utah.gov/dopl/contracting/frequently-asked-questions/")],
    },
]

GUIDES += [
    {
        "code": "KY", "slug": "kentucky", "name": "Kentucky", "agency": "Local governments, plus the Department of Housing, Buildings and Construction for trades",
        "answer": "Kentucky has no statewide general contractor license; cities and counties such as Louisville and Lexington license general contractors. The state licenses electrical, plumbing and HVAC contractors through the Department of Housing, Buildings and Construction.",
        "facts": [("State GC license", "None"), ("State trade licenses", "Electrical, plumbing, HVAC"), ("State agency", "DHBC"), ("GC licensing", "Local")],
        "body": """
<h2>State trade licenses</h2>
<p>The Kentucky Department of Housing, Buildings and Construction (HBC) licenses electrical, plumbing and HVAC contractors, and those licenses are required wherever the work is done in the state. Each trade has its own experience and exam requirements. A local general contractor license does not authorize trade work, and a state trade license does not cover general contracting.</p>
<p>HVAC shows how the state system works. A master HVAC contractor, who may contract for work and pull permits, pays $250 a year and must carry $500,000 of general liability and $300,000 of property damage insurance. A journeyman, who works under a master, pays $50 a year. Both need two years of experience and a 70% exam score. The <a href="/state/kentucky/hvac-license/">Kentucky HVAC license guide</a> covers the exam, renewal and permits.</p>
<h2>General contractors: local licenses</h2>
<p>General contracting is licensed by local governments. Louisville Metro, Lexington and other cities and counties set their own registration, insurance and permit rules, so check with the building department where you will work. General contractors usually subcontract electrical, plumbing and HVAC work to state-licensed contractors.</p>
""",
        "costs": [],
        "links": [("Kentucky Department of Housing, Buildings and Construction", "https://dhbc.ky.gov/")],
    },
    {
        "code": "OK", "slug": "oklahoma", "name": "Oklahoma", "agency": "Construction Industries Board (trades and roofing), local governments",
        "answer": "Oklahoma does not require a state license for general contracting. The Construction Industries Board licenses the building trades and requires roofing contractors to register.",
        "facts": [("State GC license", "None"), ("Roofing", "CIB registration"), ("Roofer insurance", "$500,000"), ("Commercial roofing", "$1,000,000 + endorsement")],
        "body": """
<h2>General contractors</h2>
<p>The Construction Industries Board states that general contractors are not currently required to have a state license in Oklahoma. Cities such as Oklahoma City and Tulsa have their own registration and permit rules.</p>
<h2>Roofing contractors</h2>
<p>Under the Roofing Contractor Registration Act, roofing contractors must register with the Construction Industries Board. Commercial roofing also needs a commercial roofer endorsement.</p>
{costs}
<h2>Trades</h2>
<p>The Board also licenses plumbing, electrical and mechanical work, so a general contractor who does that work itself needs the matching state license.</p>
""",
        "costs": [["Roofing contractor registration", "at least $500,000 general liability"], ["Registration with commercial endorsement", "at least $1,000,000 general liability"]],
        "costs_head": ["Credential", "Insurance"],
        "links": [("Oklahoma Construction Industries Board", "https://oklahoma.gov/cib.html"),
                  ("CIB: roofing contractor requirements", "https://oklahoma.gov/cib/your-industry/roofing/active-roofing-contractor-requirements.html")],
    },
    {
        "code": "WI", "slug": "wisconsin", "name": "Wisconsin", "agency": "Department of Safety and Professional Services (DSPS)",
        "answer": "Wisconsin has no general contractor license, but to get a building permit for a one- or two-family home a contractor needs a Dwelling Contractor certification and must hold, or employ, a certified Dwelling Contractor Qualifier.",
        "facts": [("Agency", "DSPS"), ("Business credential", "Dwelling Contractor"), ("Qualifier course", "12 hours"), ("Continuing education", "12 hours / 2 years")],
        "body": """
<h2>Two credentials for home building</h2>
<ul><li><b>Dwelling Contractor certification</b> is held by the business and requires proof of liability insurance or a bond.</li>
<li><b>Dwelling Contractor Qualifier</b> is held by an individual: the owner or an employee of the business. It requires a 12-hour approved course in dwelling construction completed within one year before applying.</li></ul>
<p>No one may obtain a building permit for a one- or two-family dwelling without these credentials, except an owner working on a home they live in.</p>
<h2>Continuing education</h2>
<p>Qualifiers must complete at least 12 hours of approved continuing education every two years, including at least 4 hours on construction laws and codes, contracts, liability and risk management.</p>
<p>Commercial work and the licensed trades (electrical, plumbing, HVAC) have separate requirements.</p>
""",
        "costs": [],
        "links": [("DSPS: Dwelling Contractor Qualifier", "https://dsps.wi.gov/Pages/Professions/DwellingContractorQualifier/Default.aspx"),
                  ("Wisconsin Admin. Code SPS 305.315", "https://docs.legis.wisconsin.gov/code/admin_code/sps/safety_and_buildings_and_environment/301_319/305/III/315")],
    },
    {
        "code": "MO", "slug": "missouri", "name": "Missouri", "agency": "Local governments",
        "answer": "Missouri has no statewide general contractor license. Cities and counties license contractors; Kansas City and St. Louis run the largest programs.",
        "facts": [("State GC license", "None"), ("Licensing", "City or county"), ("Kansas City", "City license"), ("Electrical", "Optional state license")],
        "body": """
<h2>Local licensing</h2>
<p>Contractor licensing in Missouri is set by local governments. In Kansas City, the City Planning and Development Department’s Permits Division licenses contractors, who must hold the right license before pulling permits, and the city business license must be current before a contractor license is renewed. The City of St. Louis and St. Louis County, Springfield, Columbia and other jurisdictions have their own rules.</p>
<h2>Trades</h2>
<p>Plumbing and HVAC are licensed locally. Electrical contractors are licensed locally, and the state also offers an optional statewide electrical contractor license.</p>
<p>Check with the building department in every city or county where you will work, since a license in one does not carry over to another.</p>
""",
        "costs": [],
        "links": [("Kansas City: contractor licensing", "https://bizcare.kcmo.gov/contractor-licensing")],
    },
    {
        "code": "IN", "slug": "indiana", "name": "Indiana", "agency": "Local governments, plus the Professional Licensing Agency for plumbing",
        "answer": "Indiana has no statewide general contractor license. The state licenses only plumbers and plumbing contractors; general, electrical and HVAC contractors are licensed by cities and counties.",
        "facts": [("State GC license", "None"), ("State trade license", "Plumbing only"), ("State agency", "IPLA Plumbing Commission"), ("GC licensing", "Local")],
        "body": """
<h2>Plumbing: the state license</h2>
<p>The Indiana Plumbing Commission, part of the Professional Licensing Agency, licenses plumbing apprentices, journeyman plumbers and plumbing contractors. A business needs a licensed plumbing contractor to hold a corporate plumbing contractor license.</p>
<h2>Everything else: local licenses</h2>
<p>General contracting, electrical and HVAC work are licensed by local governments. Indianapolis, for example, licenses general contractors and several trades through its Department of Business and Neighborhood Services, and other cities and counties such as Fort Wayne (Allen County) and Evansville (Vanderburgh County) have their own programs. Register your business with the Indiana Secretary of State first.</p>
""",
        "costs": [],
        "links": [("Indiana PLA: plumbing licensing", "https://www.in.gov/pla/professions/plumbing-home/plumbing-licensing-information/")],
    },
]

for g in GUIDES:
    g["body"] = g["body"].replace("{costs}", T(g.get("costs_head", ["Item", "Amount"]), g["costs"]) if g["costs"] else "")
    if g.get("local"):
        g["body"] = g["body"].replace("{local}", T(["Jurisdiction", "Class A", "Class B", "Class C", "Other classes"], g["local"]))
