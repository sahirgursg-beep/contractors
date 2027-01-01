"""State + trade license pages: one licence or registration explained in depth, under /state/<state>/<slug>/.

Every figure comes from the issuing agency, its forms or the statute (see each page's links) and was
checked on the page's `checked` date. Topics are chosen from what people search for on the site.
"""
from licenses import T

CHECKED = "2026-12-13"

PAGES = [
    {
        "state": "tennessee", "slug": "home-improvement-license", "h1": "Tennessee Home Improvement license",
        "title": "Tennessee Home Improvement license: bond, fee and counties",
        "answer": "In nine Tennessee counties, residential remodeling jobs from $3,000 to $24,999 need a Home Improvement license. There is no exam: you file a $10,000 bond, proof of insurance and a $250 fee.",
        "facts": [("Job size", "$3,000–$24,999"), ("Exam", "None"), ("Bond", "$10,000"), ("Fee (2 years)", "$250")],
        "body": f"""
<h2>Where the license applies</h2>
<p>The Home Improvement law applies only in the counties that adopted it: Bradley, Davidson, Hamilton, Haywood, Knox, Marion, Robertson, Rutherford and Shelby. In those counties you need the license for remodeling work on existing homes when the total cost, labor and materials included, is more than $3,000 and less than $25,000. It is required whether or not the job needs a building permit.</p>
<p>From $25,000 up, in every county of the state, the job needs a <a href="/state/tennessee/license/">contractor’s license</a> instead.</p>
<h2>Work the license covers</h2>
<p>Repair, replacement, remodeling, alteration, conversion, modernization, improvement or addition to residential land or buildings. The Board’s examples include driveways, swimming pools, porches, garages, landscaping, fences, roofing and painting.</p>
<h2>Work it does not cover</h2>
<ul>
<li><b>Electrical and plumbing.</b> These have their own rules. The state’s Limited Licensed Electrician (LLE) or Limited Licensed Plumber (LLP) license may apply, and local governments set their own requirements.</li>
<li><b>HVAC.</b> A local government may regulate it. Where it does not, the Home Improvement license is required.</li>
<li><b>Jobs of $25,000 or more</b>, which need a contractor’s license.</li>
</ul>
<p>A homeowner working on their own property does not need the license.</p>
<h2>What you file</h2>
{T(["Requirement", "Detail"], [
    ["Exam", "None"],
    ["Application fee", "$250 for a two-year license"],
    ["Financial responsibility", "$10,000 surety bond, cash bond, property bond or irrevocable letter of credit"],
    ["General liability insurance", "At least $100,000"],
    ["Workers’ compensation", "For each employee, with Tennessee coverage"],
    ["Business registration", "Corporations and LLCs must be registered with the Tennessee Secretary of State"],
])}
<p>You must operate under exactly the name on the license, which is the name on the bond. The bond or letter of credit cannot be released for one year.</p>
<h2>Approval and renewal</h2>
<p>The Board for Licensing Contractors approves every Home Improvement license. It meets in January, March, May, July, September and November, so allow for the meeting calendar when you plan your first job.</p>
<p>The license runs for two years. The renewal fee is $200, and the Board asks for the renewal 90 days before the expiry date. A license that has been expired for more than 90 days cannot be renewed: you apply again with a new bond and insurance. Tell the Board within 30 days if the ownership or address of the business changes.</p>
<p>Tennessee has no reciprocity with other states for the Home Improvement license.</p>
""",
        "links": [("Tennessee Board for Licensing Contractors: Home Improvement", "https://www.tn.gov/commerce/regboards/hi"),
                  ("Home Improvement licensing requirements (counties and covered work)", "https://www.tn.gov/commerce/regboards/hi/home-improvement-licensing-requirements.html"),
                  ("Application requirements and process", "https://www.tn.gov/commerce/regboards/hi/application-requirements-process.html"),
                  ("License renewal", "https://www.tn.gov/commerce/regboards/hi/license-renewal.html")],
    },
    {
        "state": "massachusetts", "slug": "home-improvement-contractor-registration", "h1": "Massachusetts Home Improvement Contractor (HIC) registration",
        "title": "Massachusetts HIC registration: fees, Guaranty Fund and renewal",
        "answer": "Contractors who work on existing owner-occupied homes of one to four units in Massachusetts must register as a Home Improvement Contractor. It costs $150 plus a Guaranty Fund payment of $100 to $500, with no exam.",
        "facts": [("Registration fee", "$150"), ("Guaranty Fund", "$100–$500"), ("Renewal", "$100 / 2 years"), ("Exam", "None")],
        "body": f"""
<h2>Who has to register</h2>
<p>Any contractor, subcontractor, partnership or corporation that solicits, bids on or performs contracting work on an existing, owner-occupied residential property with one to four units. Registration is with the Office of Consumer Affairs and Business Regulation, online through the MA Contractor Hub.</p>
<p>The HIC law does not cover new construction, buildings with more than four units, or investment, vacation and second homes.</p>
<h2>What it costs</h2>
{T(["Fee", "Amount"], [
    ["Registration fee", "$150"],
    ["Guaranty Fund payment, 0 to 3 employees", "$100"],
    ["Guaranty Fund payment, 4 to 10 employees", "$200"],
    ["Guaranty Fund payment, 11 to 30 employees", "$300"],
    ["Guaranty Fund payment, more than 30 employees", "$500"],
    ["Renewal, every two years", "$100"],
])}
<p>The Guaranty Fund payment is separate from the registration fee and mandatory. If you let the registration expire you have to apply again and pay both the $150 fee and the Guaranty Fund payment, and you may not be able to pull municipal permits in the meantime. The state suggests starting a renewal 30 to 60 days before the expiry date.</p>
<h2>Rules that come with registration</h2>
<ul>
<li><b>Written contract.</b> Required for work estimated at $1,000 or more.</li>
<li><b>Deposit.</b> Before work starts you may not take more than one-third of the contract price, or the actual cost of special-order materials if that is greater.</li>
<li><b>Final payment.</b> You may not demand it until the contract is completed to both parties’ satisfaction.</li>
</ul>
<p>Operating without a registration is a violation of the Home Improvement Contractor law (M.G.L. c. 142A), and after a hearing the state can reprimand, suspend, revoke or fine.</p>
<h2>What the Guaranty Fund is</h2>
<p>A fund of last resort for homeowners. An owner who wins in arbitration or court against a registered contractor and is not paid can claim up to $25,000 of actual losses. Customers of unregistered contractors have no access to it, which is one reason owners check the registration first.</p>
<h2>HIC registration is not a Construction Supervisor License</h2>
<p>Registration involves no exam and does not show competence in a trade. Structural work that needs a permit, such as a deck or an addition, also needs a Construction Supervisor License (CSL), which has experience and exam requirements. A kitchen renovation can need both, though not necessarily held by the same person. See the <a href="/state/massachusetts/license/">Massachusetts license guide</a> for how the two fit together.</p>
""",
        "links": [("Mass.gov: Home Improvement Contractor registration and renewal", "https://www.mass.gov/info-details/home-improvement-contractor-registration-and-renewal"),
                  ("Mass.gov: do I need to register as a Home Improvement Contractor?", "https://www.mass.gov/info-details/hic-contractor-resources"),
                  ("Mass.gov: renew your HIC registration", "https://www.mass.gov/how-to/renew-your-home-improvement-contractor-registration"),
                  ("Mass.gov: MA Contractor Hub", "https://www.mass.gov/info-details/ma-contractor-hub"),
                  ("M.G.L. c. 142A, § 11 (registration and fund fees)", "https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXX/Chapter142A/Section11")],
    },
    {
        "state": "michigan", "slug": "residential-builder-license", "h1": "Michigan Residential Builder license",
        "title": "Michigan Residential Builder and M&A license: exam and fees",
        "answer": "Michigan requires a Residential Builder or Maintenance & Alteration Contractor license for residential jobs of $600 or more. You need 60 hours of prelicensure education, a $195 application and a passing score on the PSI exam.",
        "facts": [("License needed from", "$600"), ("Prelicensure course", "60 hours"), ("Application fee", "$195"), ("Renewal fee", "$150")],
        "body": f"""
<h2>Which license you need</h2>
<ul>
<li><b>Residential Builder.</b> New homes and any residential construction, remodeling or repair.</li>
<li><b>Maintenance &amp; Alteration (M&amp;A) Contractor.</b> Limited to the trades listed on the license, such as roofing, siding, carpentry or basement waterproofing.</li>
</ul>
<p>Both are issued by the Department of Licensing and Regulatory Affairs (LARA). Commercial general contracting has no state license in Michigan.</p>
<h2>Maintenance and alteration contractor license</h2>
<p>An M&amp;A license is for contractors who work in particular trades rather than building or remodeling whole homes. LARA lists 13 trades:</p>
<ul><li>Carpentry</li><li>Concrete</li><li>Excavation</li><li>Insulation work</li><li>Masonry</li><li>Siding</li><li>Roofing</li><li>Screens and storm sash</li><li>Gutters</li><li>Tile and marble</li><li>House wrecking</li><li>Swimming pools</li><li>Basement waterproofing</li></ul>
<p>The trades you qualify for are printed on the license, and you may take contracts only in those trades. A roofer or siding installer usually needs an M&amp;A license; a contractor who takes on whole remodels or new homes needs the Residential Builder license. Electrical, plumbing and mechanical work are not M&amp;A trades: they need their own state licenses. The M&amp;A license uses the same 60 hours of prelicensure education, the same application and fees and the same exam provider as the Residential Builder license, set out below.</p>
<h2>The $600 rule</h2>
<p>The law exempts a single undertaking where the total contract price for labor, material and everything else is less than $600. The exemption does not apply when the work is only part of a larger job, or when a job is split into contracts under $600 to get around the law.</p>
<h2>Is there a handyman license in Michigan?</h2>
<p>No. A handyman falls under the same rule as any other residential contractor: under $600 for the whole job, no license is needed; from $600 up, you need a Residential Builder license or an M&amp;A license that lists the trade you are doing. Electrical, plumbing and mechanical work need their own trade licenses at any price.</p>
<h2>Who else is exempt</h2>
<ul>
<li>An owner working on a structure for their own use and occupancy.</li>
<li>An owner of rental property, for maintenance and alteration of that property.</li>
<li>A person who works only under contract with a licensed builder or M&amp;A contractor, and does not sell.</li>
<li>Licensed electrical, plumbing and mechanical contractors, for the work their own license covers.</li>
</ul>
<h2>How to get licensed</h2>
<ol>
<li><b>Complete 60 hours of approved prelicensure education</b> before you apply.</li>
<li><b>Apply to LARA</b> with the $195 fee. Applicants must be of good moral character.</li>
<li><b>Pass the exam.</b> PSI gives the Residential Builder and M&amp;A Contractor exams at five testing centers in the state, and the exam fee is paid to PSI when you book.</li>
</ol>
<h3>The 60 hours</h3>
{T(["Subject", "Hours"], [
    ["Business management, estimating and job costing", "6"],
    ["Design and building science", "6"],
    ["Contracts, liability and risk management", "6"],
    ["Marketing and sales", "6"],
    ["Project management and scheduling", "6"],
    ["The Michigan Residential Code", "6"],
    ["MIOSHA construction safety standards", "6"],
    ["Other approved topics", "18"],
])}
<h2>Fees</h2>
{T(["Fee", "Amount"], [
    ["Application, Residential Builder or M&amp;A Contractor", "$195"],
    ["Application, salesperson or branch office", "$195"],
    ["Renewal", "$150"],
    ["Late renewal", "$170"],
    ["Relicensure", "$185"],
    ["Qualifying officer change; name or address change", "$10 each"],
])}
<p class="note">LARA’s application form waives the initial fee for armed forces veterans who send the documents it lists.</p>
<p>A company holds its own Residential Builder Company or M&amp;A Company license and needs a licensed individual as its qualifying officer. LARA denies a company application filed without one, and the fee is not refunded.</p>
""",
        "links": [("LARA: Bureau of Construction Codes, Licensing Section", "https://www.michigan.gov/lara/bureau-list/bcc/Sections/Licensing-Section"),
                  ("LARA: prelicensure education requirements", "https://www.michigan.gov/lara/bureau-list/bcc/Sections/Licensing-Section/residential-builders/forms/prelicensure-education-requirements-for-residential-builder-and-maintenance-alteration-contractor-a"),
                  ("LARA: residential builder license fees", "https://www.michigan.gov/en/lara/bureau-list/bcc/forms/licensing/builders/license-fees"),
                  ("MCL 339.2403 (exemptions, including the $600 rule)", "https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-339-2403"),
                  ("LARA: maintenance and alteration contractor license information", "https://www.michigan.gov/lara/bureau-list/bcc/Sections/Licensing-Section/residential-builders/lic-info/maintenance-alteration-contractor-license-information")],
        "checked": "2026-12-21",
    },
    {
        "state": "south-carolina", "slug": "mechanical-contractor-license", "h1": "South Carolina mechanical contractor license",
        "title": "South Carolina mechanical contractor license: groups and exams",
        "answer": "South Carolina requires a Mechanical Contractor license for commercial HVAC, electrical, plumbing and similar work over $10,000. The license costs $350, and its group, 1 to 5, sets the largest job you may take.",
        "facts": [("License needed over", "$10,000"), ("License fee", "$350"), ("Experience", "2 years"), ("Expires", "Oct 31, odd years")],
        "body": f"""
<h2>What counts as mechanical contracting</h2>
<p>The Contractor’s Licensing Board issues the Mechanical Contractor license in eight subclassifications: air conditioning, electrical, heating, lightning protection systems, packaged equipment, plumbing, pressure and process piping, and refrigeration. You need the license when the total cost of the regulated work is more than $10,000.</p>
<p>This is the commercial license. Residential HVAC, electrical and plumbing work is handled separately by the Residential Builders Commission; see the <a href="/state/south-carolina/license/">South Carolina license guide</a>.</p>
<h2>License groups</h2>
<p>Every license is issued in a group that limits the size of each bid and job. You qualify for a group with a financial statement that meets either the working capital or the net worth figure (not both), or with a surety bond.</p>
{T(["Group", "Limit per bid and job", "Working capital", "Net worth", "Surety bond"], [
    ["1", "$35,000", "$3,500", "$7,000", "$7,000"],
    ["2", "$100,000", "$10,000", "$15,000", "$15,000"],
    ["3", "$200,000", "$20,000", "$30,000", "$30,000"],
    ["4", "$400,000", "$40,000", "$60,000", "$60,000"],
    ["5", "Unlimited", "$200,000", "$300,000", "$300,000"],
])}
<p class="note">Figures from the Board’s application instructions (Doc 165, version of December 22, 2025). The financial statement must be compiled by a licensed CPA in line with GAAP.</p>
<h2>Exams and experience</h2>
<p>The license is held by the business, which names a Primary Qualifying Party (PQP) for each subclassification: the person responsible for directing or reviewing the work. The PQP must:</p>
<ul>
<li>Pass the <b>South Carolina Business Management and Law for Commercial Contractors</b> exam.</li>
<li>Pass the <b>technical exam</b> for the subclassification. Both exams are given by PSI, and no approval from the Board is needed to book them.</li>
<li>Show <b>at least 2 years of work experience within the past 5 years</b>, on the Board’s work experience affidavit.</li>
</ul>
<p>The Board accepts a current master certification from the Municipal Association of South Carolina (MASC) or CAGC in place of the electrical, plumbing or heating and air technical exam.</p>
<h2>How to apply</h2>
<ol>
<li>Pass the exams first. They must be passed before the application is filed.</li>
<li>File the initial application (Doc 165) with the $350 fee, which is not refundable.</li>
<li>Add the Secretary of State verification, unless you are a sole proprietor.</li>
<li>Add the financial statement or surety bond for the group you want.</li>
<li>Add the qualifying party application (Doc 168) and the PSI pass sheets or an approved exam waiver.</li>
</ol>
<h2>Licensed in another state?</h2>
<p>South Carolina waives the technical exam for trades on its Technical Exam Waiver Agreement List when you hold a license in good standing in a state that gave you its exam. A license you got by waiver or grandfathering does not count, and you still take the South Carolina business and law exam. More in <a href="/guides/contractor-license-reciprocity-by-state/">contractor license reciprocity by state</a>.</p>
<h2>Renewal</h2>
<p>Mechanical Contractor licenses expire on October 31 of odd-numbered years.</p>
""",
        "links": [("SC Contractor’s Licensing Board: licensure", "https://www.llr.sc.gov/clb/clb_licensure.aspx"),
                  ("General and Mechanical Contractor application requirements (Doc 165)", "https://www.llr.sc.gov/clb/Forms/DOC165.pdf"),
                  ("SC Contractor’s Licensing Board: general information", "https://llr.sc.gov/clb/clb_general.aspx"),
                  ("SC Contractor’s Licensing Board: frequently asked questions", "https://llr.sc.gov/clb/faq.aspx")],
    },
    {
        "state": "wisconsin", "slug": "dwelling-contractor-qualifier", "h1": "Wisconsin Dwelling Contractor Qualifier certification",
        "title": "Wisconsin Dwelling Contractor Qualifier: course and renewal",
        "answer": "A Wisconsin Dwelling Contractor Qualifier is the person whose training lets a contractor pull permits for one- and two-family homes. It takes a 12-hour approved course, with no state exam, and 12 hours of continuing education every two years.",
        "facts": [("Initial course", "12 hours"), ("State exam", "None"), ("Continuing education", "12 hours / 2 years"), ("Agency", "DSPS")],
        "body": """
<h2>What the Qualifier is for</h2>
<p>Wisconsin will not issue a building permit for a one- or two-family dwelling to a contractor unless the business holds a Dwelling Contractor certification (or the restricted version) and the business holds, or employs, a person certified as a Dwelling Contractor Qualifier. The Qualifier certification is what shows the permit office that the education requirement has been met.</p>
<p>So there are two credentials, and most small contractors need both:</p>
<ul>
<li><b>Dwelling Contractor</b>: held by the business, and tied to proof of liability insurance or a bond. It is valid for no more than one year at a time.</li>
<li><b>Dwelling Contractor Qualifier</b>: held by an individual, the owner or an employee.</li>
</ul>
<p>An owner working on a home they live in does not need either.</p>
<h2>The initial 12-hour course</h2>
<p>To apply you must have completed at least 12 hours in an approved initial qualifier course in dwelling construction, within one year before the date of the application. An older certificate does not count.</p>
<p>Courses are run by private providers, trade associations and technical colleges that the Department of Safety and Professional Services (DSPS) has approved; DSPS publishes the provider list. There is no separate state exam, but the course itself includes tests, and DSPS requires a score of 70 percent to pass them.</p>
<h2>How to apply</h2>
<ol>
<li>Finish an approved initial qualifier course.</li>
<li>Apply online through the DSPS LicensE portal and upload the proof of completion.</li>
<li>Pay the application and certification fees. DSPS lists the current amounts in its trades fee schedule.</li>
</ol>
<h2>Renewal and continuing education</h2>
<p>Renewal depends on completing at least 12 hours of approved continuing education before the certification expires, every two years. At least 4 of those hours must be on construction laws and codes, contracts, liability and risk management. Only courses approved by DSPS count.</p>
<p>DSPS publishes the renewal dates and fees for the trades credentials on its renewal dates page.</p>
<p>Commercial building work and the licensed trades (electrical, plumbing, HVAC) have their own requirements; see the <a href="/state/wisconsin/license/">Wisconsin license guide</a>.</p>
""",
        "links": [("DSPS: Dwelling Contractor Qualifier", "https://dsps.wi.gov/Pages/Professions/DwellingContractorQualifier/Default.aspx"),
                  ("DSPS: Dwelling Contractor", "https://dsps.wi.gov/Pages/Professions/DwellingContractor/Default.aspx"),
                  ("Wis. Admin. Code SPS 305.31 and 305.315", "https://docs.legis.wisconsin.gov/code/admin_code/sps/safety_and_buildings_and_environment/301_319/305/III/315"),
                  ("Wis. Stat. § 101.654", "https://docs.legis.wisconsin.gov/statutes/statutes/101/II/654")],
    },
    {
        "state": "new-york", "slug": "nyc-home-improvement-contractor-license", "h1": "NYC Home Improvement Contractor license",
        "title": "NYC Home Improvement Contractor license: fees, exam and bond",
        "answer": "Home improvement work on residential property in New York City needs a Home Improvement Contractor license from DCWP. The fee is $50 to $250 depending on when you file, plus a 30-question exam and a $200 Trust Fund enrollment or $20,000 bond.",
        "facts": [("License fee", "$50–$250"), ("Exam", "30 questions"), ("Trust Fund or bond", "$200 / $20,000"), ("Expires", "Feb 28, odd years")],
        "body": f"""
<h2>Who needs it</h2>
<p>Any person or business doing construction, repair, remodeling or other home improvement work on residential land or buildings in the five boroughs. The Department of Consumer and Worker Protection (DCWP) counts basements, driveways, fences, garages, landscaping, patios, porches, sidewalks, swimming pools and terraces. The license is required for jobs over $200.</p>
<h2>License fee</h2>
<p>Every license expires on February 28 of an odd-numbered year, so the fee depends on how much of the two-year period is left when you file.</p>
{T(["When you file", "Fee", "License lasts up to"], [
    ["March 1 to August 31, odd year", "$200", "24 months"],
    ["September 1, odd year, to the end of February, even year", "$150", "18 months"],
    ["March 1 to August 31, even year", "$100", "12 months"],
    ["September 1, even year, to February 28, odd year", "$50, or $250", "6 months, or 30 months"],
])}
<p class="note">Paying by credit card adds a nonrefundable 2% convenience fee.</p>
<h2>The Home Improvement exam</h2>
<ul>
<li><b>Who takes it.</b> One person: the sole proprietor, a general partner, or a corporate officer, principal, director, member or shareholder owning 10% or more of the stock.</li>
<li><b>Format.</b> 30 questions; you need 21 correct to pass.</li>
<li><b>Cost.</b> Two attempts are included in the license fee. After two failed attempts, $50 buys two more.</li>
<li><b>Deadline.</b> You have 60 days to pass from the day your details appear in the exam scheduling system, which is 24 hours after DCWP processes a complete application and payment.</li>
</ul>
<p>The same people are fingerprinted. DCWP publishes a study guide in several languages.</p>
<h2>Trust Fund or bond</h2>
<p>You either enroll in the DCWP Home Improvement Contractor Trust Fund for $200, or file a $20,000 surety bond naming DCWP as certificate holder, with a receipt showing it is paid in full and runs to the end of the license period. Trust Fund participants do not pay again at renewal when the Fund held more than $2 million in July of the year before.</p>
<h2>Documents to file</h2>
<ul>
<li>Basic license application.</li>
<li>New York State sales tax ID, or the confirmation number of the application.</li>
<li>Proof of the business address, and of the home address of each person listed.</li>
<li>Workers’ compensation certificate naming DCWP as certificate holder, or a state Certificate of Attestation of Exemption. ACORD forms are not accepted.</li>
<li>EPA lead certifications (RRP and Lead-Based Paint Activities), or a signed affirmation in place of one or both.</li>
<li>Contractual Compliance Agreement: your contract form checked against DCWP’s checklist and model contract.</li>
</ul>
<p>Corporations, LLCs and partnerships must be registered and active with the New York Department of State. DCWP denies applications with documents missing.</p>
<h2>Other permits you may need</h2>
<p>Sidewalk work needs a permit from the Department of Transportation, many improvements need a Department of Buildings permit, and hauling your own construction waste needs a Class One Self Hauler registration from the Business Integrity Commission. To pull permits for some work you also need DOB general contractor registration; see the <a href="/state/new-york/license/">New York license guide</a>.</p>
""",
        "links": [("DCWP: Home Improvement Contractor license application checklist", "https://www.nyc.gov/site/dca/businesses/license-checklist-home-improvement-contractor.page"),
                  ("NYC Business: Home Improvement Contractor license", "https://nyc-business.nyc.gov/nycbusiness/description/home-improvement-contractor-license"),
                  ("NYC Department of Buildings: contractors", "https://www.nyc.gov/site/buildings/industry/contractors.page")],
    },
    {
        "state": "texas", "slug": "handyman-license", "h1": "Texas handyman license",
        "title": "Texas handyman license: what you can do without one",
        "answer": "Texas has no handyman license. A handyman can do general repairs, carpentry, drywall, painting and flooring without a state license, but any electrical, plumbing or air conditioning work needs a state-licensed person, however small the job.",
        "facts": [("State handyman license", "None"), ("Dollar limit on jobs", "None"), ("Electrical and A/C", "TDLR license"), ("Plumbing", "TSBPE license")],
        "body": f"""
<h2>The rule in one line</h2>
<p>In many states a handyman is defined by the size of the job. In Texas the line is the trade. There is no state license for general contracting, remodeling, roofing, painting or handyman work, and no dollar limit on that work. Three trades are licensed by the state at any price.</p>
{T(["Work", "State license"], [
    ["General repairs, carpentry, drywall, painting, flooring", "None"],
    ["Roofing and remodeling", "None"],
    ["Electrical", "Required: Texas Department of Licensing and Regulation (TDLR)"],
    ["Air conditioning, refrigeration and heating", "Required: TDLR"],
    ["Plumbing", "Required: Texas State Board of Plumbing Examiners (TSBPE)"],
])}
<h2>Electrical work</h2>
<p>TDLR’s rule is short: anyone who performs electrical work in Texas must be licensed. Electrical work means any labor or material used in installing, maintaining or extending an electrical wiring system and the equipment attached to it. The exemptions are set out in section 1305.003 of the Occupations Code and TDLR lists them on its site; check that list before you take on anything electrical, because the definition is broad.</p>
<h2>Air conditioning and heating</h2>
<p>Contracting for air conditioning and refrigeration work needs a TDLR contractor license. Getting one is a long road for a handyman: 48 months of supervised experience in the past 72 months (or 36 months in the past 48 with a technician certification held for 12 months), an exam, a $115 application fee and commercial general liability insurance for as long as the license is active.</p>
{T(["Insurance", "Class A", "Class B"], [
    ["Per occurrence, property damage and bodily injury", "$300,000", "$100,000"],
    ["Aggregate, property damage and bodily injury", "$600,000", "$200,000"],
    ["Aggregate, products and completed operations", "$300,000", "$100,000"],
])}
<p class="note">Class B is limited to cooling systems of 25 tons and under and heating systems of 1.5 million BTU per hour and under. The license is valid for one year.</p>
<h2>Plumbing</h2>
<p>Plumbing is licensed by the TSBPE, and master plumbers can contract for plumbing work directly. A handyman who is asked to do plumbing should bring in a licensed plumber.</p>
<h2>What a Texas handyman still needs</h2>
<ul>
<li><b>City rules.</b> Many cities require contractors to register with the building department, and require permits for work beyond minor repairs. Each city runs its own process, so ask the permit office where the job is.</li>
<li><b>Sales tax permit</b> from the Texas Comptroller.</li>
<li><b>Insurance.</b> The state does not require it for unlicensed trades, but clients and cities often do.</li>
</ul>
<h2>How to check a licensed trade</h2>
<p>Electricians and air conditioning contractors can be looked up in TDLR’s license search, and plumbers on the TSBPE site. Unlicensed electrical work can be reported to the local licensing authority where there is one, or to TDLR through its online complaint process.</p>
""",
        "links": [("TDLR: electricians, frequently asked questions", "https://www.tdlr.texas.gov/electricians/elecfaq.htm"),
                  ("TDLR: apply for an air conditioning and refrigeration contractor license", "https://www.tdlr.texas.gov/acr/contractor-apply.htm"),
                  ("Texas State Board of Plumbing Examiners", "https://tsbpe.texas.gov/"),
                  ("TDLR: license search", "https://www.tdlr.texas.gov/LicenseSearch/")],
    },
    {
        "state": "indiana", "slug": "hvac-license", "h1": "Indiana HVAC license",
        "title": "Indiana HVAC license: no state license, city rules apply",
        "answer": "Indiana has no state HVAC license. Cities and counties decide: Indianapolis, for example, requires an HVAC contractor license, with an exam and approval by its Board of Heating and Cooling Examiners before you apply.",
        "facts": [("State HVAC license", "None"), ("Licensed by", "City or county"), ("Indianapolis exam", "Required"), ("Indianapolis agency", "BNS")],
        "checked": "2026-12-17",
        "body": """
<h2>Who licenses HVAC contractors in Indiana</h2>
<p>The state licenses only plumbers and plumbing contractors. For heating and cooling work there is no state license, and each city or county decides whether to license the trade and how. That means the answer depends on where the job is, and a license from one city does not cover the next one unless that city says so.</p>
<p>Before you bid in a new place, ask its building department three things: whether HVAC contractors are licensed there, whether it accepts a license from another Indiana jurisdiction, and what bond and insurance it wants on file.</p>
<h2>Indianapolis</h2>
<p>The Department of Business and Neighborhood Services (BNS) licenses HVAC contractors working in the Consolidated City of Indianapolis. The excluded cities of Lawrence, Beech Grove, Speedway and Southport are not covered by it.</p>
<h3>Work that needs the license</h3>
<p>Section 875-301 of the city code requires an HVAC contractor license to install, modernize, replace, service or repair all or any part of:</p>
<ul>
<li>a heating system or space heating equipment</li>
<li>a cooling system or space cooling equipment</li>
<li>refrigeration equipment</li>
<li>ductwork for an exhaust hood larger than four square feet in a Class 2 structure</li>
<li>ductwork for any exhaust hood in a Class 1 structure</li>
</ul>
<h3>How to get it</h3>
<ol>
<li><b>Apply to the Board of Heating and Cooling Examiners and pass the exam.</b> You need the board’s approval before you can file a license application. The board publishes a new exam application each year.</li>
<li><b>Complete the HVAC license application packet.</b> The same packet is used for new licenses and renewals, and it lists the current requirements.</li>
<li><b>Email the application, your insurance certificate and your bond</b> to contractors@indy.gov. Applications cannot be completed online; they can also be mailed to BNS.</li>
<li><b>Pay the fees.</b> BNS reviews the submittal, adds the fees to the license and emails a payment link. The license cards arrive by email after payment.</li>
</ol>
<p>The board also has a reciprocal application, for contractors who qualify on the strength of a license held elsewhere.</p>
<h3>Authorized agents</h3>
<p>Authorized agents are the people allowed to apply for permits on the company’s behalf. Each licensed company gets five at no charge; adding more puts a $63 fee on the license.</p>
<h2>Other trades in Indianapolis</h2>
<p>BNS also licenses general, electrical and wrecking contractors. Electrical and wrecking work follow the same pattern as HVAC: exam and board approval first, then the license application. Plumbing contractors hold a state license from the Indiana Plumbing Commission and register it with the city.</p>
<p>For the rest of the state, see the <a href="/state/indiana/license/">Indiana license guide</a>.</p>
""",
        "links": [("Indianapolis BNS: contractor licenses", "https://www.indy.gov/activity/contractor-licenses"),
                  ("Indiana PLA: plumbing licensing", "https://www.in.gov/pla/professions/plumbing-home/plumbing-licensing-information/")],
    },
    {
        "state": "kentucky", "slug": "hvac-license", "h1": "Kentucky HVAC license",
        "title": "Kentucky HVAC license: master, journeyman, exam and fees",
        "answer": "Kentucky licenses HVAC work statewide. A master HVAC contractor license costs $250 a year and needs two years as a journeyman, an exam and insurance; a journeyman license costs $50 a year and needs two years of HVAC work and an exam.",
        "facts": [("Master license", "$250 / year"), ("Journeyman license", "$50 / year"), ("Experience", "2 years each"), ("Passing score", "70%")],
        "checked": "2026-12-29",
        "body": f"""
<h2>Which license you need</h2>
<p>The question to ask is who answers for the job. To contract for HVAC work in Kentucky, pull the permits and take responsibility for the result, you need a <b>master HVAC contractor</b> license. To install and repair systems for someone who holds one, you need a <b>journeyman HVAC mechanic</b> license. People still learning the trade register as apprentices, which is free, and a journeyman must be on site with them.</p>
<p>These are state licenses, issued by the Division of HVAC in the Department of Housing, Buildings and Construction. That is different from general contracting, which Kentucky leaves to <a href="/state/kentucky/license/">cities and counties</a>.</p>
{T(["", "Journeyman", "Master"], [
    ["Minimum age", "18", "18"],
    ["Immigration status", "U.S. citizen or authorized to work", "U.S. citizen or authorized to work"],
    ["Experience", "2 years of HVAC work", "2 years as a journeyman under a master, as a master, or as a licensed mechanical engineer"],
    ["Exam fee (not refundable)", "$50", "$150"],
    ["License fee, 12 months", "$50", "$250"],
    ["Insurance", "Not required for the license", "$500,000 general liability and $300,000 property damage"],
    ["Can pull permits", "No", "Yes"],
])}
<h2>How the two years are counted</h2>
<p>A year is not just a date on a calendar. The regulation counts one year as at least 1,500 hours of HVAC work within 12 months in a row, so part-time work can take longer than two years to qualify.</p>
<p>The department accepts a W-2, an affidavit from the master contractor who supervised you, a copy of a license from another state, or a DD 214 for military service. If you worked in a state that does not license HVAC, you need work records it can verify. A year of approved HVAC schooling or professional training can stand in for one of the two journeyman years, but not for both.</p>
<h2>The exam</h2>
<p>The journeyman exam covers codes, standards and recommended practice for HVAC systems. The master exam adds business law and regulation. You need 70% on either one, and a passing score stays valid for three years, so you can pass first and apply later. If you fail, you pay the exam fee again but do not resend your documents.</p>
<p>The department’s exam sheet of January 2024 says both exams are open book and that there is no study guide. It lists these books:</p>
<ul>
<li><b>Journeyman:</b> National Fuel Gas Code (2009) and International Residential Code (2015).</li>
<li><b>Master:</b> National Fuel Gas Code (2009) and International Mechanical Code (2015).</li>
</ul>
<p>Confirm the editions and how to book with the Division of HVAC before you buy anything. An older bulletin from 2020 is still online with a different fee and an outside testing company.</p>
<h2>What the first year costs</h2>
<p>For a journeyman, the exam and a 12-month license come to $100. For a master, they come to $400, before the cost of insurance.</p>
<p>Your own first payment will probably differ, because licenses expire on the last day of your birth month. The first license therefore runs from 7 to 18 months and the fee follows its length. The state’s example is a master applicant with an October birthday who applies in July: the license lasts 15 months and costs $312.50.</p>
<h2>Renewal, and what being late costs</h2>
<p>Both licenses are renewed every year by the end of your birth month. The state’s continuing education rule asks for at least six hours in the 12 months before renewal. A first renewal is exempt if the license was issued less than 12 months earlier. Masters also send current proof of insurance.</p>
{T(["Situation", "Journeyman", "Master"], [
    ["Renewed on time", "$50", "$250"],
    ["Up to 60 days late, extra fee", "$25", "$125"],
    ["Later, within 3 years, extra fee per 12 months", "$50, up to $150", "$250, up to $750"],
    ["More than 3 years", "Apply again as new", "Apply again as new"],
])}
<p>The license expires as soon as the date passes, even though the state still accepts a late renewal. If you are stopping work for a while, inactive status costs $20 and a master does not have to keep insurance during it, but any HVAC work on an inactive license can cost you every HVAC license you hold.</p>
<h2>Permits</h2>
<p>A permit is needed for the first system in a new building, for an extra system in an addition, and for the first system put into an existing building. For a one- or two-family home it costs $105 for the first system and $50 for each one after that. Three inspections are included, and any more are $50 each. Commercial permits start at $125 and rise with the value of the installation.</p>
<h2>Who does not need a license</h2>
<ul>
<li>Owners working on a property they own and live in. For a new system they still need a homeowner permit, must do all the work themselves, and can get only one such permit in five years.</li>
<li>Full-time maintenance staff doing routine HVAC maintenance for their employer.</li>
<li>Anyone installing or repairing residential window air conditioners.</li>
<li>Duct cleaners who do not install or repair the system.</li>
</ul>
<p>The exemption for owners does not cover a rental house you own but do not live in.</p>
<h2>Licensed in another state</h2>
<p>Kentucky accepts reciprocity only where it has an agreement with your state, and it asks for a letter of good standing from your licensing agency. We did not find a current list of those states on the department’s site, so call the Division of HVAC on 502-573-0395 before you count on it. Without an agreement, an out-of-state license can still help to prove your experience.</p>
""",
        "links": [("815 KAR 8:010: HVAC licensing requirements, fees and renewal", "https://apps.legislature.ky.gov/law/kar/titles/815/008/010/"),
                  ("KRS 198B.658: qualifications for licensure", "https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=52407"),
                  ("KRS 198B.668: insurance requirements", "https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=46948"),
                  ("KRS 198B.674: exemptions", "https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=52147"),
                  ("815 KAR 8:070: installation permits", "https://apps.legislature.ky.gov/law/kar/titles/815/008/070/"),
                  ("815 KAR 2:010: continuing education", "https://apps.legislature.ky.gov/law/kar/titles/815/002/010/"),
                  ("Master HVAC contractor application (Form HVAC 1)", "https://dhbc.ky.gov/Documents/HVAC%201%20-%20Master%20Contractor%20License%20Application.pdf"),
                  ("HVAC exam requirements (January 2024)", "https://dhbc.ky.gov/Documents/HVAC%20IN%20PERSON%20EXAM%20REQUIREMENTS%201.11.24.pdf")],
    },
    {
        "state": "florida", "slug": "certified-building-contractor", "h1": "Florida certified building contractor license (CBC)",
        "title": "Florida certified building contractor (CBC): exam, fees, scope",
        "answer": "A Florida certified building contractor can build commercial and residential buildings of up to three stories anywhere in the state. You need four years of experience, a three-part exam ($295 in fees) and a $245 or $145 application.",
        "facts": [("Building height", "Up to 3 stories"), ("Experience", "4 years"), ("Exam", "3 parts, 70% each"), ("Exam fees", "$295")],
        "checked": "2027-01-01",
        "body": f"""
<h2>What the license lets you build</h2>
<p>The height limit is the whole point of this license. A certified building contractor may construct commercial buildings and single or multiple dwellings of up to three stories, with their accessory structures. Above three stories you can still remodel, repair or improve a building of any size, as long as the work does not touch its structural members.</p>
<p>Take a five-story office building. Refitting the offices on the fourth floor is inside the license if no structural member is affected. Cutting a new opening through a load-bearing wall on the same floor is not: that job needs a general contractor.</p>
{T(["License", "New buildings", "Limits"], [
    ["Residential contractor", "Homes for one, two or three families", "Two habitable stories above no more than one uninhabitable story"],
    ["Building contractor", "Commercial and residential", "Three stories; non-structural work on a building of any size"],
    ["General contractor", "Any type", "No height limit"],
])}
<p>“Certified” means the license is valid in every Florida city and county without a local competency test. A “registered” contractor qualified locally and can contract only in that area. The <a href="/state/florida/license/">Florida license guide</a> covers the other categories.</p>
<h2>Building or general contractor: which to apply for</h2>
<p>The two applications look alike. Both ask for four years of experience in the same list of structural work, and both have a three-part exam. Two things separate them:</p>
<ul>
<li><b>Tall buildings.</b> A general contractor applicant must show at least one year of experience on structures of four or more stories. A building contractor applicant does not have to.</li>
<li><b>Exam length.</b> The two trade parts have 50 scored questions each for building contractors and 60 each for general contractors.</li>
</ul>
<p>If all your experience is on low-rise work, the building license is the one you can document today. It is also a step up: after four years of experience in the classification, a certified building contractor can qualify for the general license by passing the general contractor exam.</p>
<h2>Experience the board accepts</h2>
<p>The usual route is four years as a worker or foreman, with at least one of them as foreman. One year means 2,000 hours. College credits can replace part of it:</p>
{T(["Education", "Experience you still need"], [
    ["Four-year construction-related degree", "1 year of proven experience"],
    ["3 years of college credits", "1 year as foreman"],
    ["2 years of college credits", "1 year as worker and 1 year as foreman"],
    ["1 year of college credits", "2 years as worker and 1 year as foreman"],
    ["None", "4 years, at least 1 of them as foreman"],
])}
<p>A certified residential contractor can also move up after three years in that classification, by passing the building contractor exam. Military service has its own options on the application form.</p>
<p>The years must be commercial construction, and they must cover at least four of these six areas:</p>
<ul>
<li>foundations or slabs larger than 20,000 square feet</li>
<li>masonry walls</li>
<li>steel erection</li>
<li>column erection</li>
<li>elevated slabs</li>
<li>formwork for structural reinforced concrete</li>
</ul>
<p>This is where home builders can get stuck. Sheds, garages and barns do not count, and neither does work done under an exemption from licensing. Out-of-state experience can count. Before you pay for the exam, list your projects with their stories, square footage and materials, because the form asks for exactly that.</p>
<h2>The exam</h2>
{T(["Part", "Scored questions", "Time", "Fee"], [
    ["Business and Finance", "120", "6.5 hours", "$80"],
    ["Contract Administration", "50", "4.5 hours", "$40"],
    ["Project Management", "50", "4.5 hours", "$40"],
    ["Registration, charged each time you register", "", "", "$135"],
])}
<p>All three parts are taken on a computer. You register with Professional Testing, Inc., wait for its approval, and then book a seat with Pearson VUE. The pass mark is 70% on each part and scores are not rounded up. You may bring books, but only unaltered published editions on the state’s approved reference list.</p>
<p>You have four years from your first scheduled exam date to pass every part, with no limit on attempts. Each new registration costs another $135, so booking a part before you are ready is the expensive mistake.</p>
<h2>What it costs to get licensed</h2>
<p>The application fee depends on the calendar, because every certified license expires on the same day, August 31 of even-numbered years:</p>
{T(["When you apply", "Application fee"], [
    ["May 1 of an even year to August 31 of an odd year", "$245"],
    ["September 1 of an odd year to April 30 of an even year", "$145"],
])}
<p>Someone who passes all three parts on one registration and applies in early 2027 pays $295 for the exam and $245 for the application, $540 in total. From September 1, 2027 to April 30, 2028 the same total is $440. Fingerprinting, the credit report, exam books and insurance come on top.</p>
<h2>What to send with the application</h2>
<ul>
<li><b>Credit report</b> from a national agency with a FICO score. At 660 or higher, with no unpaid liens or judgments, it is enough. Below 660 you add a board-approved 14-hour financial responsibility course. There is no minimum net worth.</li>
<li><b>Electronic fingerprints</b>, checked by the state police and the FBI.</li>
<li><b>Liability insurance</b> of $300,000 and property damage cover of $50,000, for an active license.</li>
<li><b>Workers’ compensation</b> cover, or an exemption.</li>
</ul>
<p>To work through a company, use the form for a contractor who is qualifying a business. It also asks for a credit report on that business. The state says licenses are usually issued within two weeks after the board meeting that approves the application.</p>
<h2>Work you still have to subcontract</h2>
<p>A building contractor runs the job but does not hold every trade. Electrical, mechanical, plumbing, roofing, sheet metal, swimming pool and air-conditioning work must go to a contractor licensed in that trade, unless you hold that license too. One exception helps on new buildings: you may install wood, asphalt or fiberglass shingles yourself on a new building you are constructing. Site work such as clearing and grading is allowed only on the lot where your building stands.</p>
<h2>Keeping the license</h2>
<p>Certified licenses renew by August 31 of each even-numbered year, with 14 hours of continuing education per cycle. For building contractors, that includes one hour on wind mitigation.</p>
<p>Contracting without a license is a first-degree misdemeanor the first time. It becomes a third-degree felony for a repeat offense, or during a state of emergency declared by the governor, which in Florida often means after a hurricane.</p>
""",
        "links": [("Florida Statutes 489.105: definitions", "https://www.flsenate.gov/Laws/Statutes/2026/489.105"),
                  ("Florida Statutes 489.111: qualifying for the exam", "https://www.flsenate.gov/Laws/Statutes/2026/489.111"),
                  ("Florida Statutes 489.113: subcontracting and scope", "https://www.flsenate.gov/Laws/Statutes/2026/489.113"),
                  ("Florida Statutes 489.127: penalties", "https://www.flsenate.gov/Laws/Statutes/2026/489.127"),
                  ("Rule 61G4-15.001: accepted experience", "https://regulations.justia.com/states/florida/61/61g4/chapter-61g4-15/section-61g4-15-001/"),
                  ("DBPR: application for certified building contractor (CILB 5-B)", "https://www2.myfloridalicense.com/pro/cilb/documents/CILB5B_Certified_Contractor_Individual_Building.pdf"),
                  ("DBPR: construction exam booklet", "https://www2.myfloridalicense.com/servop/testing/documents/const_cib.pdf"),
                  ("DBPR: exam application package and fees", "https://www2.myfloridalicense.com/servop/testing/documents/exam_applic_pack.pdf"),
                  ("DBPR: construction industry FAQs", "https://www2.myfloridalicense.com/construction-industry/faqs/")],
    },
]
