"""Guides: one page per question parents ask a search engine or an assistant.

Keep figures to what the agency publishes ($22 to $32 an hour in San Antonio,
$25 to $35 in Austin) and to stable federal and Texas payroll rules. The
placement fee is never stated.
"""
from layout import a, bullets

PUBLISHED = "2026-12-07"
TAX_NOTE = "This is general information, not tax advice. IRS Publication 926, the Household Employer's Tax Guide, has the current rules and thresholds, and a household payroll service can handle the filings for you."

GUIDES = [
    {
        "slug": "nanny-cost-san-antonio",
        "city": "sa",
        "title": "What a Nanny Costs in San Antonio: Pay, Taxes and Agency Fee",
        "desc": "What a nanny costs in San Antonio, Texas: $22 to $32 an hour for experienced full-time nannies, plus employer taxes, benefits and a one-time agency fee.",
        "h1": "What a nanny costs in San Antonio",
        "card": "Hourly pay, employer taxes, benefits and the agency fee, added up.",
        "lead": "Three things make up the cost: her pay, your employer taxes, and a one-time agency fee if you use one. Here is each of them.",
        "summary": "Experienced full-time nannies in San Antonio, Texas earn $22 to $32 an hour, which is $880 to $1,280 for a 40-hour week. On top of pay, a family owes employer payroll taxes, usually close to 10% of gross wages, and should budget for paid time off. A nanny agency adds a one-time placement fee. Texas has no state income tax.",
        "sections": [
            ("Pay", "Hourly pay: $22 to $32", [
                "For experienced full-time nannies in San Antonio we currently see $22 to $32 an hour. At 40 hours a week that is $880 to $1,280 a week, or roughly $45,800 to $66,600 a year.",
                "Where a nanny lands in that range depends on:" + bullets([
                    "Years of professional experience with families",
                    "Languages, especially fluent Spanish",
                    "Special-needs or newborn experience",
                    "Driving, and whether she uses her own car",
                    "Comfort with overnights and travel",
                    "The number and ages of the children",
                ]),
                "Nannies are paid hourly, and federal law requires overtime at one and a half times the hourly rate for hours over 40 in a week for live-out nannies. If you need 45 or 50 hours, build the overtime into your budget from the start.",
            ]),
            ("Taxes", "Employer taxes: plan for about 10%", [
                "A nanny is your employee, not an independent contractor, so you are a household employer. You pay the employer share of Social Security and Medicare, which is 7.65% of her gross wages, plus federal and Texas unemployment taxes on the first few thousand dollars of pay each year.",
                "Together these usually come to a little under 10% on top of gross wages. Texas has no state income tax, which keeps the paperwork simpler than in most states.",
                TAX_NOTE,
            ]),
            ("Benefits", "Time off and other costs", [
                "Most professional nannies expect paid holidays, paid vacation and some paid sick days. These do not add to the weekly cost, but they do mean arranging and paying for backup care when she is away.",
                "If she drives your children in her own car, families normally reimburse mileage. Some families also contribute to health insurance. None of this is required by law, but a fair package is how you keep a good nanny.",
            ]),
            ("Agency fee", "The agency fee, if you use one", [
                f"An agency adds a one-time cost. Ours is a single flat placement fee, paid once when your nanny accepts, with no subscription and no share of her wages. We quote it on the first call; see {a('/how-our-fee-works/', 'how our fee works')}.",
                f"What the fee buys is the search, the {a('/vetting/', 'five-step vetting')}, help with the offer and payroll, and a {a('/guarantee/', 'six-month fit guarantee')}.",
            ]),
        ],
        "faqs": [
            ("What is the average nanny pay in San Antonio?", "For experienced full-time nannies in San Antonio, Caring Nannies sees $22 to $32 an hour, depending on experience, languages, special-needs experience, driving and overnight comfort."),
            ("Do I have to pay taxes for a nanny in Texas?", "Yes. A nanny is a household employee, so you owe the employer share of Social Security and Medicare and federal and state unemployment taxes once her wages pass the annual IRS threshold. Texas has no state income tax."),
            ("Is a part-time nanny paid less per hour?", "Not usually. Part-time nannies are generally paid a similar hourly rate to full-time nannies. The weekly cost is lower because the hours are fewer."),
        ],
        "related": [("/san-antonio/full-time-nanny/", "Full-time nanny in San Antonio", "How a full-time search works and what to expect."),
                    ("/how-our-fee-works/", "How our fee works", "One flat fee, paid once, with payment plans available."),
                    ("/guides/nanny-agency-vs-care-com/", "Nanny agency or Care.com", "What an agency fee buys, and when you may not need one.")],
    },
    {
        "slug": "nanny-agency-vs-care-com",
        "city": None,
        "title": "Nanny Agency or Care.com: What the Fee Buys",
        "desc": "Should you use a nanny agency or an online marketplace like Care.com? What each one does, what the agency fee buys, and how to decide for your family.",
        "h1": "Nanny agency or Care.com: what the fee buys",
        "card": "What an agency does that a marketplace leaves to you, and when each makes sense.",
        "lead": "Both can lead you to a good nanny. The difference is who does the searching, the screening and the follow-up.",
        "summary": "An online marketplace such as Care.com gives parents a large pool of caregiver profiles to search, message and screen themselves, usually for a subscription. A nanny agency does the search and screening for the family and charges a placement fee. An agency is worth the fee when a family's time is short, the role is long-term, and a replacement guarantee matters.",
        "sections": [
            ("Marketplaces", "How an online marketplace works", [
                "On a marketplace you post a job or browse profiles, message the people who look promising, and run the process yourself. You decide whom to interview, you call the references, and you judge whether what you are told holds up.",
                "The advantages are real: a large pool, a low upfront cost, and speed if you only need a sitter for Saturday. The work of sorting a hundred profiles down to one person you would leave your children with is yours.",
            ]),
            ("Agencies", "How a nanny agency works", [
                "An agency does that sorting before you meet anyone. At Caring Nannies, roughly one applicant in fourteen is offered a place on our roster. Each one has passed a federal background check and driving record, two reference calls that we make ourselves, a social-media review and a 90-minute in-person interview.",
                "You have one conversation with us about your family, and you receive a shortlist of two to four people chosen for your household. Most matches are made within about 14 days.",
            ]),
            ("The fee", "What the agency fee buys", [
                "The fee pays for work you would otherwise do yourself, and for some things you cannot easily do alone:" + bullets([
                    "The search: we already know the candidates, often for years",
                    "The screening: checks and reference calls done to one consistent standard",
                    "The match: a shortlist built around your schedule, children and household",
                    "The setup: salary benchmarking, an offer letter, payroll and a trial week",
                    "The aftercare: check-ins at 30 and 90 days, and help with hard conversations",
                    "The guarantee: a free re-match if the fit is not right in the first six months",
                ]),
                f"Our fee is a single flat fee, paid once when your nanny accepts. See {a('/how-our-fee-works/', 'how our fee works')}.",
            ]),
            ("Deciding", "Which is right for you", [
                "A marketplace is a reasonable choice if you need occasional or short-term help, you have time to interview widely, and you are comfortable checking references and records yourself.",
                "An agency makes sense if you are hiring someone long-term to be alone with your children, your time is limited, or you have tried searching on your own and found it harder than expected. Some of our families came to us after doing exactly that.",
                "Whichever route you take, do not skip the reference calls. Speak to at least two past family employers, by phone, and ask whether they would hire her again.",
            ]),
        ],
        "faqs": [
            ("Is a nanny agency worth it?", "It is worth it when the role is long-term and your time is limited. The fee buys the search, consistent screening, a hand-picked shortlist, help with the offer and payroll, and a guarantee if the placement does not work out."),
            ("Do nanny agencies charge a monthly fee?", "It depends on the agency. Caring Nannies charges one flat placement fee, paid once when the nanny accepts, with no subscription and no share of her wages."),
            ("Does the agency employ the nanny?", "With a referral agency such as Caring Nannies, no. The family employs the nanny directly, and the agency finds, vets and introduces her and stays involved afterwards."),
        ],
        "related": [("/vetting/", "How we vet nannies", "The five steps every caregiver passes."),
                    ("/guarantee/", "Six-month fit guarantee", "What happens if the placement is not right."),
                    ("/how-our-fee-works/", "How our fee works", "One flat fee, paid once.")],
    },
    {
        "slug": "nanny-pay-austin",
        "city": "atx",
        "title": "Nanny Pay in Austin: Hourly Rates and What Moves Them",
        "desc": "Nanny pay in Austin, Texas: experienced full-time nannies earn $25 to $35 an hour. What moves the rate, overtime rules, and what employers pay on top.",
        "h1": "Nanny pay in Austin",
        "card": "The $25 to $35 an hour range, what moves a nanny within it, and the costs on top.",
        "lead": "What experienced nannies earn in Austin, why two nannies can be ten dollars an hour apart, and how to make an offer that holds.",
        "summary": "Experienced full-time nannies in Austin, Texas earn $25 to $35 an hour, which is $1,000 to $1,400 for a 40-hour week or roughly $52,000 to $72,800 a year. Experience, languages, special-needs or newborn skills, driving and overnight availability decide where a nanny falls in that range. Families also pay employer payroll taxes of close to 10% on top of gross wages.",
        "sections": [
            ("The range", "$25 to $35 an hour", [
                "For experienced, full-time nannies in Austin we currently see $25 to $35 an hour. That is a few dollars an hour above San Antonio, where the range is $22 to $32, which reflects Austin's higher cost of living.",
                "At 40 hours a week, the Austin range works out to $1,000 to $1,400 a week.",
            ]),
            ("Experience", "What moves a nanny up the range", [
                "The range is wide because the roles are different. These are the things that move the rate:" + bullets([
                    "<strong class=\"text-navy\">Experience.</strong> Years spent as a professional nanny with families count for more than occasional babysitting.",
                    "<strong class=\"text-navy\">Number and ages of children.</strong> Infants, twins and three or more children all raise the rate.",
                    "<strong class=\"text-navy\">Languages.</strong> Fluent Spanish or another second language is in demand.",
                    "<strong class=\"text-navy\">Specialist skills.</strong> Newborn care and special-needs experience sit at the top of the range.",
                    "<strong class=\"text-navy\">Driving.</strong> School runs and activities, particularly in her own car.",
                    "<strong class=\"text-navy\">Flexibility.</strong> Overnights, travel with the family and early starts.",
                ]),
                "A nanny early in her professional career, caring for one school-age child, will sit toward the lower end. A career nanny with newborn experience who will manage three children and travel with you will sit at the top.",
            ]),
            ("Overtime and taxes", "What you pay on top", [
                "Nannies are hourly employees. For live-out nannies, federal law requires overtime at one and a half times the hourly rate for hours over 40 in a week.",
                "As a household employer you also pay the employer share of Social Security and Medicare, 7.65% of gross wages, plus federal and Texas unemployment taxes. In total, expect a little under 10% on top of her gross pay. Texas has no state income tax.",
                TAX_NOTE,
            ]),
            ("Making the offer", "How to make an offer that holds", [
                "Paying too little means you lose her within the year. Paying well above the market can cause its own problems when circumstances change. We benchmark every offer to the current Austin market and to your household.",
                f"Put it in writing: the hourly rate, guaranteed hours, overtime, paid time off, holidays, mileage and what happens when you travel. We help every family we work with draft that offer letter. For a full-time search in Austin, see {a('/austin/full-time-nanny/', 'full-time nanny placement in Austin')}.",
            ]),
        ],
        "faqs": [
            ("What is the average nanny pay in Austin?", "For experienced full-time nannies in Austin, Caring Nannies sees $25 to $35 an hour, depending on experience, languages, special-needs experience, driving and overnight comfort."),
            ("Do nannies get overtime in Texas?", "Yes. Under federal law, live-out nannies are paid one and a half times their hourly rate for hours over 40 in a week."),
            ("Should I pay my nanny a salary or hourly?", "Hourly. Nannies are non-exempt employees, so pay is calculated by the hour. Many families guarantee a set number of hours each week so the nanny's income is predictable."),
        ],
        "related": [("/austin/", "Austin nanny agency", "Caring Nannies in Austin, led by Samantha Fuhrmann."),
                    ("/austin/full-time-nanny/", "Full-time nanny in Austin", "How an Austin search runs."),
                    ("/how-our-fee-works/", "How our fee works", "One flat fee, separate from her pay.")],
    },
    {
        "slug": "nanny-placement-guarantee",
        "city": None,
        "title": "What a Six-Month Nanny Placement Guarantee Covers",
        "desc": "What a nanny agency guarantee covers, how long guarantees last, and the questions to ask before you sign. Caring Nannies guarantees placements for six months.",
        "h1": "What a six-month placement guarantee covers",
        "card": "How agency guarantees work and the five questions to ask before you sign.",
        "lead": "A placement guarantee is the agency's promise about what happens if the nanny does not work out. The details vary more than most parents expect.",
        "summary": "A nanny placement guarantee is an agency's commitment to find a replacement if a placement ends early. Guarantees differ in length, in the reasons they cover and in whether the replacement search is free. Caring Nannies guarantees long-term placements for six months (180 days): if the nanny is not the right fit for any reason, the agency re-matches the family at no additional fee.",
        "sections": [
            ("The basics", "What a placement guarantee is", [
                "When you pay an agency a placement fee, you are paying for a successful hire. The guarantee sets out what the agency owes you if the hire does not last: how long you are covered, in what circumstances, and what you get.",
                "It matters because even a careful match can fail. A nanny's own circumstances change, a family's schedule changes, or the fit that looked right in an interview does not hold up in the daily routine.",
            ]),
            ("Compare", "Five questions to ask any agency", [
                bullets([
                    "<strong class=\"text-navy\">How long does it last?</strong> Ask for the number of days and when the period begins.",
                    "<strong class=\"text-navy\">Which reasons are covered?</strong> Some guarantees apply only if the nanny resigns or is dismissed for cause. Others cover any reason.",
                    "<strong class=\"text-navy\">Is the replacement free?</strong> Find out whether the new search is included, discounted or charged again.",
                    "<strong class=\"text-navy\">How many replacements?</strong> Ask whether the guarantee covers one re-match or more.",
                    "<strong class=\"text-navy\">What is the process?</strong> Who you call, how fast a new shortlist arrives, and what cover is available in the meantime.",
                ]).strip(),
                "Get the answers in writing before you pay the fee.",
            ]),
            ("Ours", "What our six-month guarantee covers", [
                "Caring Nannies guarantees long-term placements for six months. If your nanny is not right at any point in the first six months, for any reason, we re-match you. There is no fee for the re-match and no need to justify the decision.",
                f"It applies to long-term nanny placements in both San Antonio and Austin. The full terms are on our {a('/guarantee/', 'six-month fit guarantee')} page.",
                "We check in at 30 and 90 days so that small problems surface early. A guarantee is a safety net, and the aim is not to need it.",
            ]),
            ("Using it", "Making a guarantee less likely to be needed", [
                "Most early endings come from mismatched expectations, not bad nannies. A written offer that covers hours, duties, pay, time off and house rules prevents most of them.",
                "Raise small issues early, and use your agency. Part of what you paid for is someone to call when a conversation feels awkward.",
            ]),
        ],
        "faqs": [
            ("How long is a typical nanny agency guarantee?", "It varies by agency, so always ask for the number of days and the conditions. Caring Nannies guarantees long-term placements for six months, or 180 days."),
            ("Does a guarantee mean I get my money back?", "Usually a guarantee provides a replacement search, not a refund. Ask each agency which it offers. Caring Nannies re-matches you at no additional fee."),
            ("What if I am the one who wants to end the placement?", "Under some guarantees that is not covered. Under ours it is: any reason counts, including that the fit simply is not right for your family."),
        ],
        "related": [("/guarantee/", "Our six-month fit guarantee", "The guarantee in full."),
                    ("/vetting/", "How we vet nannies", "Why careful vetting makes a long guarantee possible."),
                    ("/guides/nanny-agency-vs-care-com/", "Nanny agency or Care.com", "What the agency fee buys.")],
    },
    {
        "slug": "bilingual-nannies-san-antonio",
        "city": "sa",
        "title": "Bilingual and Spanish-Speaking Nannies in San Antonio",
        "desc": "Finding a bilingual, Spanish-speaking nanny in San Antonio. About 40% of the Caring Nannies roster speaks fluent Spanish. How to hire for language.",
        "h1": "Bilingual nannies in San Antonio",
        "card": "How to hire a Spanish-speaking nanny, and how to set language goals that work.",
        "lead": "Many San Antonio families want their children to grow up with Spanish. A bilingual nanny is one of the most natural ways to do it.",
        "summary": "About 40% of the active Caring Nannies roster in San Antonio, Texas speaks Spanish fluently, so families who want a bilingual, Spanish-speaking nanny can usually be matched on the normal timeline of about 14 days. Nannies who speak Mandarin, French or American Sign Language can also be found, on a longer timeline. Fluent second-language skills place a nanny toward the higher end of the $22 to $32 an hour range.",
        "sections": [
            ("Availability", "Spanish-speaking nannies are not hard to find here", [
                "San Antonio is a bilingual city, and our roster reflects it. Roughly four in ten of our active nannies speak Spanish fluently.",
                "That means asking for a Spanish-speaking nanny does not usually slow a search down. You still receive a shortlist of two to four candidates, each through the same five-step vetting.",
                "Other languages take longer. We can source nannies who speak Mandarin or French, or who sign ASL, but you should allow more time.",
            ]),
            ("Goals", "Decide what you want the language for", [
                "Families ask for a bilingual nanny for different reasons, and the reason changes whom we look for:" + bullets([
                    "<strong class=\"text-navy\">Immersion.</strong> You want your children to become fluent. Look for a native or near-native speaker who will speak only Spanish with them.",
                    "<strong class=\"text-navy\">Heritage.</strong> Spanish is your family's language and you want it kept alive at home. Cultural fit matters as much as fluency.",
                    "<strong class=\"text-navy\">Exposure.</strong> You would like songs, books and everyday phrases. Conversational Spanish is enough.",
                    "<strong class=\"text-navy\">Communication.</strong> A grandparent or other relative at home speaks Spanish, and the nanny needs to as well.",
                ]),
                "Tell us which of these is closest and how much English you need her to speak with you. Both matter for the match.",
            ]),
            ("In practice", "Making it work at home", [
                "Consistency does most of the work. The approach many families use is simple: the nanny speaks only Spanish with the children, and the parents speak whichever language they normally would.",
                "Write the expectation into the offer so it is clear from the first day. If you want Spanish books, songs or reading practice built into the week, say so. A good nanny will have ideas of her own.",
            ]),
            ("Pay", "Does a bilingual nanny cost more?", [
                f"Language is one of the factors that moves pay within the San Antonio range of $22 to $32 an hour for experienced full-time nannies. A nanny who is expected to teach, not only to speak, is offering more and is generally paid accordingly. Our guide to {a('/guides/nanny-cost-san-antonio/', 'what a nanny costs in San Antonio')} covers the full picture.",
            ]),
        ],
        "faqs": [
            ("Can you find a Spanish-speaking nanny in San Antonio?", "Yes. About 40% of the active Caring Nannies roster speaks Spanish fluently, so a Spanish-speaking nanny can usually be matched within the normal timeline of about 14 days."),
            ("Do you have nannies who speak other languages?", "We can source Mandarin, French and American Sign Language on a longer timeline. Tell us what matters on the first call."),
            ("Are bilingual nannies vetted differently?", "No. Every nanny passes the same five steps: a federal background check and driving record, two reference calls, a social-media review, an in-person interview and ongoing check-ins."),
        ],
        "related": [("/san-antonio/full-time-nanny/", "Full-time nanny in San Antonio", "How a full-time search works."),
                    ("/vetting/", "How we vet nannies", "The five steps every caregiver passes."),
                    ("/guides/nanny-cost-san-antonio/", "What a nanny costs in San Antonio", "Pay, taxes and the agency fee.")],
    },
    {
        "slug": "childcare-moving-to-san-antonio",
        "city": "sa",
        "title": "Finding Childcare Before a Move to San Antonio",
        "desc": "Relocating to San Antonio with children? How to arrange a nanny before you arrive, when to start, and what to know about pay and neighborhoods.",
        "h1": "Finding childcare before a move to San Antonio",
        "card": "When to start, how a search works from another city, and what to expect on pay.",
        "lead": "Moving with children is hard enough without starting a new job and a childcare search in the same week. You can have care arranged before the boxes arrive.",
        "summary": "Families relocating to San Antonio, Texas can start a nanny search before they move. Caring Nannies, a San Antonio nanny agency founded in 1989, begins with a 30-minute phone call and typically makes a match within about 14 days, so starting three to four weeks before care is needed is usually enough. Experienced full-time nannies in San Antonio earn $22 to $32 an hour.",
        "sections": [
            ("Timing", "Start three to four weeks before you need care", [
                "Most of our full-time matches are made within about two weeks of the first call. Add time for interviews and for your nanny to give notice elsewhere, and three to four weeks ahead of your start date is a comfortable margin.",
                "If your timeline is shorter than that, call anyway. Sitter and night nanny requests are usually arranged within days, and a sitter can bridge the gap while a long-term search runs.",
            ]),
            ("From a distance", "How a search works when you are not here yet", [
                "The first step is a 30-minute phone call, which you can do from anywhere. We ask about your children, your schedule, the neighborhood you are moving to and the kind of person who fits your household.",
                "We then build a shortlist of two to four vetted candidates and send you a written brief on each. Interviews can be timed for a house-hunting trip or your first days in the city.",
                "Because you do not know San Antonio yet, local knowledge is part of what we add: which commutes are realistic, what a fair offer looks like here, and who on our roster lives near your new address.",
            ]),
            ("The city", "Neighborhoods and schools we know well", [
                "We place nannies across San Antonio, including Alamo Heights, Olmos Park, Terrell Hills, Monte Vista, King William, Stone Oak, Shavano Park, Hill Country Village, The Dominion, and out to Boerne and Schertz.",
                "For school-age children, our after-school nannies do pickup at TMI, Saint Mary's Hall, Keystone and across Alamo Heights ISD, among others.",
            ]),
            ("Budget", "What childcare costs here", [
                f"Experienced full-time nannies in San Antonio earn $22 to $32 an hour. If you are arriving from a more expensive city, that may be lower than you are used to. Our guide to {a('/guides/nanny-cost-san-antonio/', 'what a nanny costs in San Antonio')} covers pay, employer taxes and the agency fee.",
                "Texas has no state income tax, and nannies are household employees, so you will need payroll set up. We help with that when your nanny starts.",
            ]),
            ("First weeks", "Cover for the first weeks", [
                f"The weeks around a move are when you most need an extra pair of hands. Our {a('/san-antonio/babysitters/', 'babysitter membership')} gives you vetted sitters for moving day, the first days at a new job and the evenings you spend unpacking.",
                f"If your employer is helping with the move, ask whether they offer childcare support. We work with {a('/employers/', 'employers in San Antonio and Austin')} on exactly this.",
            ]),
        ],
        "faqs": [
            ("Can I hire a nanny before I move to San Antonio?", "Yes. The search starts with a 30-minute phone call from wherever you are. Interviews can be timed for a visit or for your first days in the city."),
            ("How far ahead should I start?", "Three to four weeks before you need care is comfortable for a full-time nanny. Most matches are made within about 14 days of the first call."),
            ("What if I need help immediately after arriving?", "Vetted babysitters can usually be arranged within days and can cover the gap while a long-term nanny search runs."),
        ],
        "related": [("/", "San Antonio nanny agency", "Caring Nannies in San Antonio, since 1989."),
                    ("/san-antonio/full-time-nanny/", "Full-time nanny in San Antonio", "How a full-time search works."),
                    ("/employers/", "For employers", "Childcare support for relocating employees.")],
    },
]
