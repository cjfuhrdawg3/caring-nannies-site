"""Agency pages: fee, vetting, guarantee, about, reviews, employers, nanny jobs.

Each function returns the keyword arguments for layout.page().
The placement fee figure is never published, by decision.
"""
from layout import (SITE, ORG_ID, CITIES, a, bullets, facts, faq, links, prose, section, steps, summary)

SA_BIZ = {"@id": CITIES["sa"]["biz_id"]}
ATX_BIZ = {"@id": CITIES["atx"]["biz_id"]}
BOTH = [SA_BIZ, ATX_BIZ]
AREAS = [{"@type": "City", "name": "San Antonio"}, {"@type": "City", "name": "Austin"}]

VETTING_STEPS = [
    ("Federal background check and driving record", "A multi-state criminal search, the sex-offender registry, federal court records and a motor-vehicle history. We re-run it every year for active nannies."),
    ("Two reference calls, made by us", "We do not read reference letters. We call, and we ask the questions you would ask. Both references must be past family employers, not friends and not co-workers."),
    ("Social-media review", "We look at what is public. We are not policing private lives; we are looking at judgement."),
    ("In-person interview", "A 90-minute sit-down with two members of our team. CPR and Pediatric First Aid are verified at this stage, and we pay for the course if a certification has lapsed."),
    ("Ongoing relationship", "After a placement we check in at 30 days and 90 days, then quarterly. We hear about small issues before they become reasons to leave."),
]


def fee():
    qa = [
        ("How much is the placement fee?", "It varies by service, hours and household, so we do not publish a single figure. We tell you the exact fee on the first call, before you commit to anything. Call (210) 880-2280 in San Antonio or (737) 260-7838 in Austin."),
        ("When do I pay?", "Once, when your nanny accepts your offer. There is no fee to talk to us, to see a shortlist or to interview candidates."),
        ("Do you offer payment plans?", "Yes. Custom payment plans are available. Ask about them on the first call and we will set one up that fits your household."),
        ("Do you take a cut of my nanny's pay?", "No. You employ your nanny directly and pay her directly. We never charge a subscription and never take a per-hour share of her wages."),
        ("What if the placement does not work out?", "Long-term placements carry a six-month fit guarantee. If your nanny is not right at any point in the first six months, for any reason, we re-match you at no charge."),
        ("How is a flat fee different from a percentage fee?", "Many placement agencies set their fee as a percentage of the nanny's first-year salary, so the fee rises as the pay you offer rises. Ours is a flat fee agreed up front. It does not change if you decide to pay your nanny more."),
    ]
    faq_html, faq_ld = faq(qa, "Questions about the fee")
    body = summary("Caring Nannies charges one flat placement fee, paid once, when your nanny accepts your offer. There is no subscription and no cut of her wages, and custom payment plans are available. The fee covers the five-step vetting, a hand-picked shortlist, help with the offer and payroll, check-ins after she starts, and a six-month fit guarantee. We quote the exact figure on the first call, with no obligation.")
    body += prose("The model", "One fee, paid once.", [
        "You pay a single placement fee when your nanny accepts. Until then, talking to us, receiving a shortlist and interviewing candidates costs you nothing.",
        "After that, her pay is between the two of you. You are her employer. We do not bill you monthly and we do not take a share of her hourly rate.",
        "The fee depends on the service, the hours and the household, which is why it is not listed here. We give you the exact number on the first call so you can decide with everything in front of you. <strong class=\"text-navy\">Custom payment plans are available</strong> if you would rather spread the fee out.",
    ])
    body += facts("What it covers", "What the fee pays for", [
        ("Vetting", "Five steps", "Background and driving checks, two reference calls made by us, a social-media review and a 90-minute interview."),
        ("The match", "A shortlist of 2 to 4", "Hand-picked from our active roster, with a written brief on each candidate and interviews scheduled around you."),
        ("The start", "Offer and payroll help", "Salary benchmarking, the offer letter, payroll setup and a trial week."),
        ("Aftercare", "Six-month guarantee", "Check-ins at 30 and 90 days, backup sitter access for active clients, and a free re-match if the fit is not right."),
    ], bg="bg-cream")
    body += prose("Flat fee or percentage", "How a flat fee compares with a percentage of salary.", [
        "Placement agencies generally price in one of two ways. Some charge a percentage of the nanny's first-year gross salary. Others, like us, charge a flat fee.",
        "With a percentage fee, the agency's price moves with the pay you offer. A family that offers a higher hourly rate, or more hours, pays a larger fee for the same search.",
        "With a flat fee, you know the cost before the search begins, and it stays the same whatever you and your nanny agree on pay. That keeps our advice on salary simple: we benchmark what is fair for the role and the city, and nothing about our fee changes with the answer.",
        "Whichever agency you speak to, ask three things: when the fee is due, what happens if the placement ends early, and whether anything is charged monthly or hourly afterwards.",
    ])
    body += prose("What you pay your nanny", "Her pay is separate, and it goes to her.", [
        "For experienced full-time nannies we currently see <strong class=\"text-navy\">$22 to $32 an hour in San Antonio</strong> and <strong class=\"text-navy\">$25 to $35 an hour in Austin</strong>. Years of experience, languages, special-needs experience, driving and overnight comfort all move the number.",
        f"As a household employer you also pay employer taxes on her wages. We help with payroll setup when she starts. For a full breakdown, read our guide to {a('/guides/nanny-cost-san-antonio/', 'what a nanny costs in San Antonio')} or {a('/guides/nanny-pay-austin/', 'nanny pay in Austin')}.",
        "The babysitter membership works differently from a placement: it is a monthly membership, and you pay each sitter's hourly rate directly.",
    ], bg="bg-cream")
    body += faq_html
    return dict(
        path="/how-our-fee-works/",
        title="How Our Nanny Agency Fee Works | Caring Nannies",
        desc="One flat placement fee, paid once when your nanny accepts. No subscription, no cut of her wages, payment plans available. What it covers and how it compares.",
        h1="How our fee works",
        eyebrow="Nanny agency fees, explained",
        lead="One flat fee, paid once, when your nanny accepts. No subscription, no percentage of her salary, and payment plans if you want one.",
        body=body, crumbs=[("How our fee works", None)],
        schema=[faq_ld],
    )


def vetting():
    qa = [
        ("What background checks do your nannies pass?", "A multi-state criminal search, the sex-offender registry, federal court records and a motor-vehicle history. The check is re-run every year for nannies who are active with us."),
        ("Do you really call references yourselves?", "Yes. We call two past family employers for every candidate and ask the questions a parent would ask. Friends and co-workers do not count as references."),
        ("How many applicants make it onto your roster?", "Roughly one in fourteen. Most are screened out at the reference calls or the in-person interview."),
        ("Are your nannies CPR certified?", "CPR and Pediatric First Aid certification is verified at the in-person interview. If it has lapsed, we pay for the nanny to renew it."),
        ("Is vetting the same in Austin and San Antonio?", "Yes. Every caregiver introduced in Austin goes through the same five steps that Millie built in San Antonio."),
    ]
    faq_html, faq_ld = faq(qa, "Questions about vetting")
    body = summary("Every caregiver Caring Nannies introduces has passed five steps: a federal background check with driving record, two reference calls made by the agency, a social-media review, a 90-minute in-person interview with CPR and Pediatric First Aid verified, and ongoing check-ins after placement. Roughly 1 in 14 applicants is offered a place on the roster. The same process applies in San Antonio and in Austin.")
    body += steps("The five steps", "How we vet every nanny", VETTING_STEPS,
                  intro="Of every fourteen caregivers who apply to Caring Nannies, one is offered a place on our roster. This is the part of the work many agencies hand off to a checkbox.")
    body += prose("Why it is built this way", "Records tell you who to rule out. People tell you who to hire.", [
        "A background check is necessary, and it is the least informative step. It tells you who should never be considered. It does not tell you who is patient at 5 PM on a Thursday.",
        "That is what the reference calls and the interview are for. Millie has called references herself since 1989, and the questions have not changed much: would you hire her again, what did she do when something went wrong, and why did she leave.",
        "Two thirds of our active roster came to us through a nanny we had already placed. So before a candidate sits down with us, we have usually worked with someone who knows her in real life.",
    ], bg="bg-cream")
    body += prose("After the placement", "Vetting does not stop on the first day.", [
        "We check in with the family and the nanny at 30 days and 90 days, then quarterly. Background checks are re-run annually for active nannies.",
        f"If something is not right, long-term placements are covered by our {a('/guarantee/', 'six-month fit guarantee')}: we re-match you at no charge.",
    ])
    body += faq_html
    how_to = {
        "@type": "Service",
        "name": "Nanny vetting and screening",
        "serviceType": "Caregiver background screening",
        "provider": BOTH, "areaServed": AREAS,
        "description": "Five-step vetting for every nanny: federal background check and driving record, two reference calls, social-media review, in-person interview with CPR verification, and ongoing check-ins.",
        "url": SITE + "/vetting/",
    }
    return dict(
        path="/vetting/",
        title="How We Vet Nannies: Five-Step Screening | Caring Nannies",
        desc="Our five-step nanny vetting: federal background check and driving record, two reference calls, social-media review, in-person interview and ongoing check-ins.",
        h1="How we vet nannies",
        eyebrow="Nanny background checks and screening",
        lead="Five steps stand between an application and your front door. Roughly one applicant in fourteen makes it through.",
        body=body, crumbs=[("How we vet nannies", None)],
        schema=[how_to, faq_ld],
    )


def guarantee():
    qa = [
        ("How long is the guarantee?", "Six months, which is 180 days."),
        ("What reasons are covered?", "Any reason. If the fit is not right, for you or for her, we re-match you. You do not have to prove anything or have an awkward conversation first."),
        ("Is there a charge for the re-match?", "No. A re-match within the guarantee period carries no additional placement fee."),
        ("Which placements does it apply to?", "Long-term nanny placements, such as full-time, part-time and after-school roles. For shorter arrangements, such as a night nanny booking or sitter visits, ask us how a change is handled."),
        ("How do I use it?", "Call or text us: (210) 880-2280 in San Antonio or (737) 260-7838 in Austin. We will ask what is not working and begin a new shortlist."),
    ]
    faq_html, faq_ld = faq(qa, "Questions about the guarantee")
    body = summary("Caring Nannies backs every long-term nanny placement with a six-month fit guarantee. If your nanny is not right at any point in the first six months (180 days), for any reason, the agency re-matches you at no additional fee. The guarantee is the same in San Antonio and in Austin.")
    body += prose("What it covers", "Six months. Any reason. No fee.", [
        "If your nanny is not right at any point in the first six months, we find you another. It does not matter whether she resigned, your needs changed, or it simply never clicked.",
        "There is no fee for the re-match and no requirement to justify the decision. You call us, we listen, and we start a new shortlist from our vetted roster.",
        "We do not know another agency that offers this for a full six months.",
    ])
    body += steps("How it works", "What happens if you call", [
        ("You tell us", "A call or a text is enough. We ask what is and is not working, because the answer shapes the next match."),
        ("We help with the transition", "If it would help, we coach you through the conversation with your current nanny and talk through cover while the search runs."),
        ("We re-match", "You receive a new shortlist of hand-picked candidates, each one through the same five-step vetting, and interview as before."),
    ], bg="bg-cream")
    body += prose("Why we can offer it", "A long guarantee is only possible when the first match is careful.", [
        f"Most of the work happens before you meet anyone. Roughly one applicant in fourteen passes our {a('/vetting/', 'five-step vetting')}, and we shortlist two to four candidates for your household specifically, not everyone who is available.",
        "We also stay close after the start date, with check-ins at 30 and 90 days and quarterly after that. Small problems that are raised early rarely become reasons to part ways.",
        "San Antonio is a city that talks. If a placement of ours was not right, you would hear about it at school pickup and we would hear about it at home. The guarantee is how we make sure neither of us has to.",
    ])
    body += prose("What to ask any agency", "Not every guarantee is the same.", [
        "Guarantees vary widely between agencies, so compare them on the details:" + bullets([
            "How long does it last, in days?",
            "Does it cover any reason, or only certain ones?",
            "Is the replacement search free, or discounted?",
            "Does the clock restart with the new nanny?",
            "Who do you call, and how quickly do they start?",
        ]),
        f"Our guide to {a('/guides/nanny-placement-guarantee/', 'what a six-month placement guarantee covers')} goes through each of these.",
    ], bg="bg-cream")
    body += faq_html
    return dict(
        path="/guarantee/",
        title="Six-Month Nanny Placement Guarantee | Caring Nannies",
        desc="Every long-term placement is backed for six months. If your nanny is not the right fit, for any reason, we re-match you at no charge. San Antonio and Austin.",
        h1="Our six-month fit guarantee",
        eyebrow="Nanny placement guarantee",
        lead="If your nanny is not right at any point in the first six months, for any reason, we re-match you. No fee, and no awkward conversation required.",
        body=body, crumbs=[("Six-month guarantee", None)],
        schema=[faq_ld],
    )


def about():
    body = summary("Caring Nannies is a family-run nanny agency founded by Millie in San Antonio, Texas in 1989. It places full-time, part-time, night and after-school nannies, babysitters and senior companions with families in San Antonio and Austin. Samantha Fuhrmann, Millie's daughter-in-law, leads the Austin office, which opened in 2026.")
    body += section('''
      <div class="grid lg:grid-cols-12 gap-10 lg:gap-16 items-start">
        <div class="lg:col-span-4">
          <div class="aspect-[4/5] relative overflow-hidden">
            <img src="/images/millie.jpg" alt="Millie, founder of Caring Nannies in San Antonio" class="w-full h-full object-cover" loading="lazy" width="1125" height="1406">
          </div>
          <p class="text-[10px] tracking-micro uppercase text-navy/60 font-medium mt-4">Millie · Founder · San Antonio</p>
        </div>
        <div class="lg:col-span-8 space-y-5 text-navy/75 text-[16px] leading-relaxed">
          <p class="text-[10px] font-medium tracking-micro uppercase text-brass ornament">The founder</p>
          <h2 class="font-serif text-3xl lg:text-[40px] font-[450] text-navy leading-[1.1] tracking-tight" style="text-wrap: balance;">Millie started Caring Nannies in her living room in 1989.</h2>
          <p>Thirty-seven years later, she still calls references herself.</p>
          <p>The agency began before there was an app for any of this, and it has now served three generations of South Texas families.</p>
          <p>Her approach has not changed. When an exhausted mother calls with a toddler on her hip and a newborn, Millie does not hand her a database. She asks about the in-laws, the commute, whether the dog has opinions, and what the children will eat without negotiating. That is the difference between a list and a match.</p>
          <p>We have made thousands of matches since 1989, in a city that talks. Our work is built around making sure what gets said is good.</p>
        </div>
      </div>''')
    body += prose("The team", "A small team, on purpose.", [
        "<strong class=\"text-navy\">Millie, Founder.</strong> Leads the San Antonio agency she founded in 1989 and still takes first calls with families.",
        "<strong class=\"text-navy\">Anne, San Antonio.</strong> Works alongside Millie with San Antonio families. Your first call in San Antonio is almost always with Millie or Anne.",
        "<strong class=\"text-navy\">Samantha Fuhrmann, Austin.</strong> Samantha married into the business: her husband is Millie's son. She came up through Austin's tech world, is raising two young children of her own, and took over our Austin work in 2026. She leads every Austin search personally.",
        "We are not in a hurry to be the biggest agency in Texas. We would rather know everyone on our roster by first name.",
    ], bg="bg-cream")
    body += facts("The agency in numbers", "Caring Nannies at a glance", [
        ("Founded", "1989", "In San Antonio, Texas. Family-run for 37 years."),
        ("Cities", "San Antonio and Austin", "Austin opened in 2026, led by Samantha Fuhrmann."),
        ("Vetting", "1 in 14", "Roughly one applicant in fourteen is offered a place on our roster."),
        ("Guarantee", "Six months", "A free re-match on long-term placements if the fit is not right."),
    ])
    body += prose("How we work", "A referral agency, not a staffing company.", [
        "Families employ their nanny directly. Our job is to find her, vet her, introduce her, and stay involved after she starts. We charge one placement fee and take nothing from her wages.",
        "Two thirds of our active roster came to us through a nanny we had already placed. Our nannies refer their friends, and their friends refer theirs. That is something an algorithm cannot manufacture.",
        f"Read more about {a('/vetting/', 'how we vet nannies')}, {a('/how-our-fee-works/', 'how our fee works')} and our {a('/guarantee/', 'six-month fit guarantee')}.",
    ], bg="bg-cream")
    body += links("Where we work", "Two cities, one standard", [
        ("/", "San Antonio nanny agency", "Our home since 1989. Call (210) 880-2280."),
        ("/austin/", "Austin nanny agency", "Led by Samantha Fuhrmann. Call (737) 260-7838."),
        ("/reviews/", "Reviews", "What San Antonio families say about working with us."),
    ], bg="bg-paper")
    about_ld = {
        "@type": "AboutPage",
        "url": SITE + "/about/",
        "name": "About Caring Nannies",
        "about": {"@id": ORG_ID},
        "mainEntity": {
            "@type": "Organization", "@id": ORG_ID, "name": "Caring Nannies, LLC", "alternateName": "Caring Nannies",
            "url": SITE + "/", "foundingDate": "1989", "foundingLocation": {"@type": "City", "name": "San Antonio, Texas"},
            "founder": {"@type": "Person", "name": "Millie", "jobTitle": "Founder"},
            "employee": [{"@type": "Person", "name": "Samantha Fuhrmann", "jobTitle": "Austin lead"}],
            "areaServed": AREAS,
        },
    }
    return dict(
        path="/about/",
        title="About Caring Nannies | Family-Run Nanny Agency Since 1989",
        desc="Caring Nannies was founded by Millie in San Antonio in 1989 and is still family-run. Meet the team behind the San Antonio and Austin, Texas offices.",
        h1="About Caring Nannies",
        eyebrow="A family agency since 1989",
        lead="Founded in a San Antonio living room in 1989, still run by the same family, and now serving Austin too.",
        body=body, crumbs=[("About", None)],
        schema=[about_ld],
    )


SA_REVIEWS_URL = "https://www.google.com/search?q=Caring+Nannies+San+Antonio+TX+reviews"
ATX_REVIEWS_URL = "https://www.google.com/search?q=Caring+Nannies+Austin+TX+reviews"

TESTIMONIALS = [
    ("We hired Marisol in March. By June, my husband stopped sending the \"is everything ok at home\" texts at 3pm. That's the metric.", "Caroline R.", "Two girls (3, 1) · Olmos Park, San Antonio · Full-time placement"),
    ("I'd used two app-based services before. Both showed me people I had to vet myself. Millie sent me three women, and the second one is still with us four years later.", "Whitney K.", "Three boys (8, 6, 2) · Alamo Heights, San Antonio · Full-time placement"),
    ("We did the night nanny for the first ten weeks of our second. I wasn't a person without it. I have texted three friends already.", "Sarah M.", "Newborn + toddler · Stone Oak, San Antonio · Night nanny, 10 weeks"),
    ("My mother-in-law's caregiver came from Caring Nannies. The way they vetted her was the same way they would have vetted someone for my children. That mattered.", "Anna V.", "Senior care · Terrell Hills, San Antonio · Companion, 18 months"),
    ("The babysitter membership is the single best money I spend each month. There are six women I trust with my kids now, I had zero before.", "Lindsey P.", "Boy + girl (5, 3) · Monte Vista, San Antonio · Sitter membership"),
    ("What I didn't expect was how much they helped after the placement. Tax setup, the awkward \"she wants a raise\" conversation, summer travel logistics. They've earned the fee twice.", "Tessa B.", "Twins (2) · The Dominion, San Antonio · Full-time, year three"),
]


def reviews():
    btn = "inline-block bg-navy text-paper px-7 py-4 text-[11px] font-semibold tracking-micro uppercase hover:bg-ink transition-colors"
    btn2 = "inline-block border border-navy/30 text-navy px-7 py-4 text-[11px] font-semibold tracking-micro uppercase hover:bg-navy/5 transition-colors"
    figs = "\n".join(f'''        <figure>
          <p class="text-brass font-serif text-4xl leading-none mb-4">&ldquo;</p>
          <blockquote class="font-serif text-xl lg:text-[22px] text-navy leading-snug mb-6 font-[450]" style="text-wrap: pretty;">{q}</blockquote>
          <figcaption class="border-t border-navy/15 pt-4">
            <p class="text-[11px] tracking-micro uppercase text-navy font-semibold">{who}</p>
            <p class="text-[12px] text-navy/55 mt-1">{ctx}</p>
          </figcaption>
        </figure>''' for q, who, ctx in TESTIMONIALS)
    body = summary("Caring Nannies has placed nannies with San Antonio families since 1989 and with Austin families since 2026. Independent reviews of both offices are on Google, where anyone can read them or add their own. The comments below are from San Antonio families the agency has worked with.")
    body += section(f'''
      <div class="grid lg:grid-cols-2 gap-px bg-navy/15 border border-navy/15">
        <div class="bg-paper p-8 lg:p-12">
          <p class="text-[10px] tracking-micro uppercase text-navy/50 mb-3">Caring Nannies, San Antonio</p>
          <h2 class="font-serif text-3xl text-navy font-[500] mb-4">San Antonio reviews on Google</h2>
          <p class="text-navy/75 text-[15px] leading-relaxed mb-8">Read what San Antonio families have written about us on our Google Business Profile, or leave a review of your own.</p>
          <a href="{SA_REVIEWS_URL}" target="_blank" rel="noopener" class="{btn}">Read San Antonio reviews →</a>
        </div>
        <div class="bg-paper p-8 lg:p-12">
          <p class="text-[10px] tracking-micro uppercase text-navy/50 mb-3">Caring Nannies, Austin</p>
          <h2 class="font-serif text-3xl text-navy font-[500] mb-4">Austin reviews on Google</h2>
          <p class="text-navy/75 text-[15px] leading-relaxed mb-8">Austin is our newest city. If Samantha has helped your family, a Google review helps other Austin parents find us.</p>
          <a href="{ATX_REVIEWS_URL}" target="_blank" rel="noopener" class="{btn2}">See Austin on Google →</a>
        </div>
      </div>''')
    body += section(f'''
      <p class="text-[10px] font-medium tracking-micro uppercase text-brass mb-5 ornament">Testimonials</p>
      <h2 class="font-serif text-3xl lg:text-[40px] font-[450] text-navy leading-[1.1] tracking-tight mb-4" style="text-wrap: balance;">What San Antonio families say</h2>
      <p class="text-navy/70 text-[15px] leading-relaxed max-w-2xl mb-14">These are from the San Antonio households we have served. Austin families will join them here as our Austin placements grow.</p>
      <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-x-10 gap-y-14">
{figs}
      </div>''', bg="bg-cream")
    body += prose("Already a client?", "Your review helps the next family.", [
        "Most families find a nanny agency by asking a friend. A Google review is the same thing at scale: it tells a parent you have never met what it was like to work with us.",
        "It takes two minutes. Mention the kind of care you needed and the neighborhood you are in, because those are the details other parents look for.",
        f"If something did not go well, we would like to hear that too. Call Millie on (210) 880-2280 or Samantha on (737) 260-7838, and remember that long-term placements are covered by our {a('/guarantee/', 'six-month fit guarantee')}.",
    ])
    return dict(
        path="/reviews/",
        title="Caring Nannies Reviews | San Antonio & Austin Nanny Agency",
        desc="Reviews and testimonials for Caring Nannies, the San Antonio and Austin, Texas nanny agency founded in 1989. Read our Google reviews or leave your own.",
        h1="Caring Nannies reviews",
        eyebrow="Reviews · San Antonio and Austin",
        lead="What families say about working with us, and where to read independent reviews of both offices.",
        body=body, crumbs=[("Reviews", None)],
        schema=[],
    )


def employers():
    qa = [
        ("What does a childcare benefit through Caring Nannies look like?", "It depends on the employer. Some companies want a point of contact their employees can call for nanny placement or backup care; others want help for relocating hires. We design the arrangement with your HR team. Call us to talk it through."),
        ("Which locations do you cover?", "San Antonio and Austin, Texas, and the communities around each city."),
        ("Do employees deal with you directly?", "Yes. Each employee works with one of our coordinators directly, exactly as any other family would."),
        ("Can you help employees who are relocating?", "Yes. We can start a search before a family arrives, so care is in place when the new job begins."),
    ]
    faq_html, faq_ld = faq(qa, "Questions from HR teams")
    body = summary("Caring Nannies works with employers in San Antonio and Austin, Texas that want to help their people find reliable childcare. The agency provides vetted nanny placement, backup babysitters and support for relocating employees, with one point of contact for HR. To discuss a partnership, call (210) 880-2280 or send the form on this page.")
    body += prose("The problem", "Childcare is the reason good people leave, arrive late, or never accept the offer.", [
        "A parent whose childcare falls through cannot work that day. A candidate who cannot find care in a new city may not take the job. Most employers see the effect and have nothing practical to offer.",
        "We have been solving that problem for South Texas families since 1989. Working with an employer means the same service reaches your people earlier, with less searching on their part.",
    ])
    body += facts("What we can provide", "Ways we work with employers", [
        ("Placement", "Vetted nannies", "Full-time, part-time, after-school and night nannies, each through our five-step vetting."),
        ("Backup care", "Babysitter access", "Vetted sitters for the days regular care falls through."),
        ("Relocation", "Care before arrival", "Searches that begin before a new hire moves, so care is ready on day one."),
        ("For HR", "One point of contact", "A named coordinator, and a simple way to refer employees."),
    ], bg="bg-cream")
    body += prose("How a partnership starts", "A conversation first.", [
        "Every workforce is different, so we do not publish a standard package. We start with a call with your HR or benefits lead to understand who your employees are, where they live, and what would help most.",
        "From there we agree how employees reach us and what the company wants to offer them. Employees then work with us directly, the same way any family does.",
        f"Every caregiver we introduce has passed our {a('/vetting/', 'five-step vetting')}, and long-term placements carry our {a('/guarantee/', 'six-month fit guarantee')}.",
    ])
    body += prose("Why Caring Nannies", "Thirty-seven years in San Antonio, and now Austin.", [
        "We are a family-run agency, founded by Millie in 1989. Families who work at many of the region's largest employers have found their nannies through us.",
        "Because we are small, your employees deal with people, not a ticket queue. A coordinator responds within four hours on weekdays, and we are reachable every day from 7 AM to 9 PM.",
    ], bg="bg-cream")
    body += faq_html
    svc = {
        "@type": "Service", "name": "Employer childcare benefit partnerships",
        "serviceType": "Employer-sponsored nanny placement and backup childcare",
        "provider": BOTH, "areaServed": AREAS, "url": SITE + "/employers/",
        "audience": {"@type": "BusinessAudience", "name": "Employers and HR teams in San Antonio and Austin, Texas"},
    }
    return dict(
        path="/employers/",
        title="Childcare Benefits for Employers | Caring Nannies, Texas",
        desc="Help your employees find reliable childcare. Vetted nanny placement, backup sitters and relocation support for employers in San Antonio and Austin, Texas.",
        h1="Childcare support for your employees",
        eyebrow="For employers and HR teams",
        lead="Nanny placement, backup care and relocation support for employers in San Antonio and Austin, from a family agency founded in 1989.",
        body=body, crumbs=[("For employers", None)],
        schema=[svc, faq_ld],
    )


def jobs():
    apply_url = "https://app.caringnannies.com/portal/nanny"
    btn = "inline-block bg-navy text-paper px-8 py-4 text-[11px] font-semibold tracking-micro uppercase hover:bg-ink transition-colors"
    qa = [
        ("Does it cost anything to apply?", "No. Nannies never pay us a fee. Families pay the placement fee, and we take nothing from your wages."),
        ("How much do nannies earn?", "For experienced full-time nannies we currently see $22 to $32 an hour in San Antonio and $25 to $35 an hour in Austin. Your rate depends on your experience, languages, driving, special-needs experience and comfort with overnights."),
        ("Who is my employer?", "The family. We are a referral agency, so the family employs you directly. We help both sides with the offer letter and payroll setup so you are paid properly."),
        ("What do I need to apply?", "Childcare experience with past family employers who can speak for you, a clean background check and driving record, and a willingness to meet us in person. CPR and Pediatric First Aid are verified at the interview; if yours has lapsed, we pay for the course."),
        ("How long does the process take?", "It depends on how quickly we can reach your references and schedule your interview. Once you are on our roster, we contact you whenever a role fits."),
        ("Do you place nannies in both San Antonio and Austin?", "Yes. Tell us where you live and how far you are willing to drive when you apply."),
    ]
    faq_html, faq_ld = faq(qa, "Questions from nannies")
    body = summary("Caring Nannies is hiring experienced nannies, night nannies, after-school nannies, babysitters and senior companions in San Antonio and Austin, Texas. Applying is free. Experienced full-time nannies earn $22 to $32 an hour in San Antonio and $25 to $35 an hour in Austin, employed directly by the family. Apply online.")
    body += section(f'''
      <div class="grid lg:grid-cols-12 gap-8 lg:gap-16 items-center">
        <div class="lg:col-span-8">
          <p class="text-[10px] font-medium tracking-micro uppercase text-brass mb-5 ornament">Apply</p>
          <h2 class="font-serif text-3xl lg:text-[40px] font-[450] text-navy leading-[1.1] tracking-tight mb-4" style="text-wrap: balance;">Join our roster.</h2>
          <p class="text-navy/75 text-[16px] leading-relaxed">The application is online, and we will be in touch about next steps. Prefer to talk first? Call (210) 880-2280 in San Antonio or (737) 260-7838 in Austin.</p>
        </div>
        <div class="lg:col-span-4 lg:text-right">
          <a href="{apply_url}" class="{btn}">Start your application →</a>
        </div>
      </div>''')
    body += facts("Open roles", "The kinds of work we place", [
        ("Full-time nanny", "25 to 50 hours a week", "One family, a steady schedule, and a long-term role."),
        ("Part-time nanny", "10 to 24 hours a week", "A regular weekly pattern with one family."),
        ("Night nanny", "Overnight newborn care", "For newborn specialists. Newborn Care Specialist credentials are a plus."),
        ("After-school nanny", "3 PM to 7 PM", "Pickup, homework and activities. A clean driving record is required."),
        ("Babysitter", "On call", "Evenings, events and backup care for our member families."),
        ("Senior companion", "In-home", "Company and light help for older adults. Not medical care."),
    ], bg="bg-cream")
    body += prose("Why nannies work with us", "We know our nannies by first name.", [
        "Caring Nannies has been placing caregivers since 1989. Two thirds of our active roster came to us through a nanny we had already placed, which tells you how our nannies feel about working with us.",
        "We match carefully. Before you meet a family we have had a real conversation with them about the role, the hours and the pay, so you are not walking into surprises.",
        "We stay involved after you start. We check in at 30 and 90 days, and if a hard conversation comes up, about hours, duties or a raise, we help both sides have it.",
        "We help families pay you properly: a written offer, fair pay benchmarked to the local market, and payroll set up from day one.",
    ])
    body += steps("The process", "What to expect when you apply", [
        ("Apply online", "Tell us about your experience, your availability and the kind of role you want."),
        ("Background check and driving record", "A multi-state criminal search, sex-offender registry, federal court records and motor-vehicle history."),
        ("References", "We call two past family employers ourselves."),
        ("Social-media review", "We look at what is public."),
        ("Interview", "A 90-minute conversation with two members of our team. We verify CPR and Pediatric First Aid, and pay for the course if yours has lapsed."),
    ], intro="Our vetting is thorough, and roughly one applicant in fourteen joins the roster. Families trust us because of it, and it is why the roles we offer are good ones.", bg="bg-cream")
    body += section(f'''
      <div class="text-center max-w-2xl mx-auto">
        <h2 class="font-serif text-3xl lg:text-[40px] font-[450] text-navy leading-[1.1] tracking-tight mb-6" style="text-wrap: balance;">Ready when you are.</h2>
        <a href="{apply_url}" class="{btn}">Apply to join our roster →</a>
      </div>''')
    body += faq_html
    return dict(
        path="/nanny-jobs/",
        title="Nanny Jobs in San Antonio & Austin, TX | Caring Nannies",
        desc="Nanny jobs in San Antonio and Austin, Texas. Full-time, part-time, night and after-school roles with vetted families. $22 to $35 an hour. Free to apply.",
        h1="Nanny jobs in San Antonio and Austin",
        eyebrow="For caregivers",
        lead="Good families, fair pay and an agency that stays in your corner. Apply to join the Caring Nannies roster.",
        body=body, crumbs=[("Nanny jobs", None)],
        schema=[faq_ld],
    )
