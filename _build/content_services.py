"""Service page copy, one entry per service per city.

Facts here must match the city pages: five-step vetting, about 14 days to a
match, six-month fit guarantee on long-term placements, pay ranges of $22 to
$32 an hour in San Antonio and $25 to $35 in Austin. The placement fee is
never published.
"""
from layout import a

FEE = a("/how-our-fee-works/", "how our fee works")
VET = a("/vetting/", "five-step vetting")
GUAR = a("/guarantee/", "six-month fit guarantee")

SA = {
    "full-time-nanny": {
        "title": "Full-Time Nanny San Antonio, TX | Caring Nannies",
        "desc": "Full-time nanny placement in San Antonio since 1989. Five-step vetting, a shortlist in days, a match in about 14 days and a six-month fit guarantee.",
        "h1": "Full-Time Nanny in San Antonio",
        "lead": "One steady person in your home, 25 to 50 hours a week. We have been introducing San Antonio families to theirs since 1989.",
        "summary": "Caring Nannies is a San Antonio, Texas nanny agency that places full-time nannies for roles of 25 to 50 hours a week. Every candidate passes a five-step vetting, most matches are made within about 14 days, and each long-term placement carries a six-month fit guarantee. Experienced full-time nannies in San Antonio earn $22 to $32 an hour, paid by the family. Call (210) 880-2280, every day from 7 AM to 9 PM.",
        "what": ("What a full-time nanny does", [
            "A full-time nanny is your steady. She runs the morning routine, the school run and the nap schedule, keeps track of milestones, and sends you the photo of your youngest finally trying broccoli.",
            "Children's laundry, children's meals and tidying the rooms the children use are standard. Adult laundry, deep cleaning or cooking for the whole family can be part of the role when it is written in from the start and paid for. We help you draw that line clearly so nobody is surprised later.",
            "You employ your nanny directly. Caring Nannies is a referral agency: we find, vet and introduce her, then stay involved after she starts.",
        ]),
        "facts": [
            ("Hours", "25 to 50 a week", "A set weekly schedule, usually weekdays, built around your household."),
            ("Typical pay", "$22 to $32 an hour", "Depends on experience, languages, driving and special-needs experience. We benchmark every offer."),
            ("Time to match", "About 14 days", "From the first call to an accepted offer for most full-time roles."),
            ("Guarantee", "Six months", "If the fit is not right in the first six months, we re-match you at no charge."),
        ],
        "how": ("How a full-time search works", [
            "It starts with a 30-minute call about your schedule, your children, your parenting style and the dog with opinions. Within a few days we send a shortlist of two to four candidates from our active roster, with a written brief on each.",
            f"You interview in your own home and we schedule everything around you. When you have chosen, we help with the offer letter, payroll setup and a trial week, then check in at 30 and 90 days and quarterly after that. You pay one placement fee when your nanny accepts; see {FEE}.",
        ]),
        "local": ("Where we place full-time nannies", [
            "Our full-time nannies work in homes across San Antonio: Alamo Heights, Olmos Park, Terrell Hills, Monte Vista, Stone Oak, The Dominion, Shavano Park, Hill Country Village and King William, and out to Boerne and Schertz.",
            "About 40% of our active roster speaks Spanish fluently, which matters to many San Antonio families who want a bilingual home.",
        ]),
        "faqs": [
            ("How long does it take to hire a full-time nanny in San Antonio?", "Most full-time placements are made within two weeks of our first call. Unusual roles, such as a multilingual nanny, special-needs experience or a traveling household, can take longer. We give you an honest read on timing during the consultation."),
            ("What does a full-time nanny cost in San Antonio?", "Experienced full-time nannies in San Antonio earn $22 to $32 an hour, which you pay her directly as her employer. Our part is a single placement fee, paid once when she accepts. We walk you through the fee on the first call, with no obligation."),
            ("What if our nanny is sick or on vacation?", "Full-time clients can use our backup pool of vetted sitters, often the same day. We typically cover one to three days at a time with no agency fee; you pay the sitter's hourly rate directly."),
            ("What happens if it does not work out?", "Long-term placements carry a six-month fit guarantee. If your nanny is not right at any point in the first six months, for any reason, we re-match you at no charge."),
        ],
    },
    "part-time-nanny": {
        "title": "Part-Time Nanny San Antonio, TX | Caring Nannies",
        "desc": "Part-time nanny placement in San Antonio, 10 to 24 hours a week. The same person every visit, five-step vetted, from a family agency founded in 1989.",
        "h1": "Part-Time Nanny in San Antonio",
        "lead": "Two mornings, three afternoons, the gym block on Tuesdays. The same vetted person every visit, for the schedule that does not need full-time.",
        "summary": "Caring Nannies places part-time nannies with San Antonio, Texas families for 10 to 24 hours a week. Part-time candidates pass the same five-step vetting as full-time nannies, and you see the same person every visit. The family employs the nanny directly and pays one placement fee when she accepts. Call (210) 880-2280, every day from 7 AM to 9 PM.",
        "what": ("What part-time care looks like", [
            "Part-time means a regular, recurring schedule of 10 to 24 hours a week with one nanny, not a rotation of sitters. Families use it to cover a parent's work days, the stretch between preschool pickup and dinner, or a standing block of time each week.",
            "Because it is the same person, she learns the routines, the allergies and which stuffed animal is non-negotiable at nap time. That continuity is the main thing families tell us they could not find on their own.",
        ]),
        "facts": [
            ("Hours", "10 to 24 a week", "A fixed weekly pattern. If you need more than 25 hours, see full-time."),
            ("Who you get", "One nanny", "The same person every visit, not whoever is free that day."),
            ("Vetting", "Five steps", "Background and driving record, two reference calls, social-media review, in-person interview, ongoing check-ins."),
            ("Fee", "Paid once", "A single placement fee when your nanny accepts. No subscription, no cut of her wages."),
        ],
        "how": ("How a part-time search works", [
            f"The process is the same as a full-time search: a 30-minute call, a shortlist of two to four candidates, interviews at your home, and help with the offer and payroll. Every candidate has cleared our {VET}.",
            "Part-time roles can take a little longer to fill than full-time ones, because the right nanny has to want your particular hours. Tell us where you have flexibility and where you do not, and we will tell you honestly what to expect.",
        ]),
        "local": ("Part-time nannies across San Antonio", [
            "We place part-time nannies throughout San Antonio, including Alamo Heights, Olmos Park, Terrell Hills, Monte Vista, Stone Oak and Shavano Park.",
        ]),
        "faqs": [
            ("How many hours is a part-time nanny?", "We define part-time as 10 to 24 hours a week on a recurring schedule. For occasional evenings or date nights, our babysitter membership is a better fit."),
            ("Is a part-time nanny vetted the same way as a full-time nanny?", "Yes. Every caregiver on our roster passes the same five steps: a federal background check and driving record, two reference calls made by us, a social-media review, a 90-minute in-person interview, and ongoing check-ins after placement."),
            ("Do I pay a part-time nanny through the agency?", "No. You employ your nanny directly and agree her pay with her. We help you benchmark a fair rate for San Antonio. Our fee is a single placement fee, paid once."),
        ],
    },
    "night-nanny": {
        "title": "Night Nanny San Antonio, TX | Newborn Care | Caring Nannies",
        "desc": "Night nannies and newborn care in San Antonio. Overnight care from 9 PM, gentle sleep training on request, five-step vetted. Usually arranged within days.",
        "h1": "Night Nanny in San Antonio",
        "lead": "Sleep, returned to you. A newborn specialist arrives at 9 PM and takes the night shift entirely.",
        "summary": "Caring Nannies provides night nannies for newborns in San Antonio, Texas. A vetted newborn specialist arrives around 9 PM, handles overnight feeds, changes and settling, and can guide gentle sleep training if you want it. Most families book three to five nights a week for the first 12 weeks, and night nanny requests are usually arranged within days. Call (210) 880-2280, every day from 7 AM to 9 PM.",
        "what": ("What a night nanny does", [
            "A night nanny cares for your newborn overnight so you can sleep. She handles feeds, or brings the baby to you if you are nursing, then does the burping, changing and settling. In the morning she tells you how the night went.",
            "If sleep training is the goal, she can walk you through gentle methods and help you build a routine that holds after she has gone. Newborn Care Specialist credentialing is available on request.",
            "Most mothers book three to five nights a week for the first 12 weeks. Some start before the due date so the first night home is already covered.",
        ]),
        "facts": [
            ("Hours", "Overnight from 9 PM", "The night shift, start to finish, in your home."),
            ("Typical booking", "3 to 5 nights a week", "Usually for the first 12 weeks. Shorter and longer arrangements are possible."),
            ("Time to arrange", "Usually days", "Night nanny requests move faster than a full-time search."),
            ("Rates", "By consultation", "Rates depend on the nights, the number of babies and credentials. We go through them on the first call."),
        ],
        "how": ("How to arrange a night nanny", [
            f"Call us or send the form below. We ask about your due date or your baby's age, feeding, and how many nights you have in mind, then introduce a specialist who fits. Every night nanny has passed our {VET}, including a federal background check and two reference calls we make ourselves.",
            "If you are expecting, the best time to call is the third trimester, while there is still time to meet her before the baby arrives. If the baby is already here and nobody is sleeping, call today.",
        ]),
        "local": ("Night nannies across San Antonio", [
            "Our night nannies work with families throughout San Antonio, from Alamo Heights and Terrell Hills to Stone Oak, The Dominion and Boerne. One San Antonio mother who used a night nanny for the first ten weeks of her second child told us she was not a person without it.",
        ]),
        "faqs": [
            ("What is the difference between a night nanny and a newborn care specialist?", "The terms overlap. A night nanny provides overnight newborn care. A Newborn Care Specialist has completed specific newborn training and often advises on feeding schedules and sleep conditioning as well. Tell us which you want; credentialed specialists are available on request."),
            ("How much does a night nanny cost in San Antonio?", "Rates depend on the number of nights, whether you have one baby or multiples, and the specialist's credentials. We do not publish a figure because it varies; we walk you through current rates on the first call, with no obligation."),
            ("How soon can a night nanny start?", "Night nanny requests are typically turned around in days. If you are still expecting, we can line someone up for your due date."),
            ("Can a night nanny help with sleep training?", "Yes. Our specialists can guide gentle sleep-training methods if that is your goal, and will follow your approach if you already have one."),
        ],
    },
    "after-school-nanny": {
        "title": "After-School Nanny San Antonio, TX | Caring Nannies",
        "desc": "After-school nannies in San Antonio. School pickup, homework, activities and dinner started, 3 PM to 7 PM. Vetted drivers from an agency founded in 1989.",
        "h1": "After-School Nanny in San Antonio",
        "lead": "Pickup, homework, the piano lesson, and dinner started before you walk in. Reliable coverage from 3 PM to 7 PM.",
        "summary": "Caring Nannies places after-school nannies with San Antonio, Texas families, typically from 3 PM to 7 PM on school days. An after-school nanny handles school pickup, snacks, homework and activities, and can start dinner. Every candidate's driving record is checked as part of a five-step vetting. Call (210) 880-2280, every day from 7 AM to 9 PM.",
        "what": ("What an after-school nanny does", [
            "She is in the carpool line at three o'clock so you do not have to leave work. Then it is snacks, homework, the drive to practice or a lesson, and dinner started before you are home.",
            "For school-age children the job is less about supervision and more about judgement: knowing when homework needs help and when it needs to be left alone, and getting everyone where they need to be on time.",
        ]),
        "facts": [
            ("Hours", "3 PM to 7 PM", "School days, with school holidays and early-release days agreed in advance."),
            ("Driving", "Record checked", "A motor-vehicle history is part of step one of our vetting, and it is re-run every year."),
            ("Ages", "School-age children", "From kindergarten through the years when they would rather not be picked up at all."),
            ("Fee", "Paid once", "A single placement fee when your nanny accepts."),
        ],
        "how": ("How we find the right person", [
            f"After-school roles come with a short list of hard requirements: a clean driving record, a reliable car, and real availability at three o'clock every school day. We screen for all three before you meet anyone, as part of our {VET}.",
            "Summer is the question to settle early. Some families keep their after-school nanny on longer hours over the summer; others pause. We help you write the plan into the offer so it is never a surprise conversation in May.",
        ]),
        "local": ("School pickup across San Antonio", [
            "Our after-school nannies do pickup at TMI, Saint Mary's Hall, Keystone and across Alamo Heights ISD, wherever the carpool line lives. Tell us your school and your neighborhood and we will match you with someone for whom the route makes sense.",
        ]),
        "faqs": [
            ("Do after-school nannies drive?", "Yes, in most roles. We check every candidate's motor-vehicle history as part of vetting and re-run it annually for active nannies. You and your nanny agree whose car she drives and how mileage is handled, and we help you put that in the offer letter."),
            ("What about school holidays and summer?", "Agree it up front. Some families add hours on school holidays and over the summer, and some do not need care then. We help you write the arrangement into the offer."),
            ("Can an after-school nanny help with homework?", "Yes. Homework help is a standard part of the role. If your child needs subject tutoring or has a learning difference, tell us on the call and we will look for that experience specifically."),
        ],
    },
    "babysitters": {
        "title": "Babysitters San Antonio, TX | Sitter Membership | Caring Nannies",
        "desc": "Vetted babysitters in San Antonio through a monthly membership. The same handful of trusted sitters for date nights, events and short-notice coverage.",
        "h1": "Babysitters in San Antonio",
        "lead": "A bench of vetted sitters you can call on, and the same handful of faces, so your children start to know them by name.",
        "summary": "Caring Nannies offers a babysitter membership for San Antonio, Texas families. Members get on-demand access to a pool of sitters who have passed the agency's five-step vetting, for date nights, events and short-notice coverage. The agency aims for same-day coverage when it can, and booking by Wednesday is a safe bet for the weekend. Call (210) 880-2280, every day from 7 AM to 9 PM.",
        "what": ("How the babysitter membership works", [
            "The membership gives your family access to a pool of sitters we have already vetted. When you need someone for a date night, a wedding or an afternoon that fell apart, you contact us and we arrange a sitter.",
            "We try to send the same small group of sitters to your home, so your children see familiar faces and you are not explaining the bedtime routine from scratch each time.",
            "The membership is monthly. You pay the sitter's hourly rate directly for the hours she works.",
        ]),
        "facts": [
            ("Notice", "Same day when we can", "For the weekend, booking by Wednesday is a safe bet."),
            ("Who comes", "Familiar faces", "The same handful of sitters, so your children get to know them."),
            ("Vetting", "Five steps", "Sitters pass the same vetting as our full-time nannies."),
            ("Cost", "Monthly membership", "Plus the sitter's hourly rate, paid to her directly. Ask us for current membership pricing."),
        ],
        "how": ("Why families join", [
            f"Finding one sitter you trust is hard. Finding several, so that one of them is free on the night you need, is a part-time job. The membership does that work once, using the same {VET} we use for full-time nannies.",
            "Families with a full-time nanny placed by us also have access to backup sitters when their nanny is sick or away.",
        ]),
        "local": ("Sitters across San Antonio", [
            "Our sitters cover homes across San Antonio, including Monte Vista, Alamo Heights, Olmos Park, Terrell Hills, Stone Oak and The Dominion. One Monte Vista mother told us she went from zero people she trusted with her children to six.",
        ]),
        "faqs": [
            ("How far ahead do I need to book a babysitter?", "We aim for same-day coverage when we can. For Friday or Saturday night, getting your request in by Wednesday is a safe bet."),
            ("Are your babysitters background checked?", "Yes. Sitters pass the same five-step vetting as our nannies: a federal background check and driving record, two reference calls made by us, a social-media review, an in-person interview, and ongoing check-ins. CPR and Pediatric First Aid are verified."),
            ("Will we get the same sitter each time?", "We aim to send the same small group of sitters to your home so your children know them. No one sitter is free every night, which is why a handful works better than one."),
        ],
    },
    "senior-care": {
        "title": "Senior Care San Antonio, TX | In-Home Companions | Caring Nannies",
        "desc": "In-home senior companion care in San Antonio. Companionship and light help for aging parents, from caregivers vetted to the same standard as our nannies.",
        "h1": "Senior Care in San Antonio",
        "lead": "For your parents and your in-laws. Companionship, light help and a friendly face, vetted to the same standard as the people we place with children.",
        "summary": "Caring Nannies arranges in-home senior companion care in San Antonio, Texas. Companions provide company, light help around the home and a regular friendly presence for aging parents and relatives. Every companion passes the same five-step vetting the agency uses for nannies, including a federal background check and two reference calls. Call (210) 880-2280, every day from 7 AM to 9 PM.",
        "what": ("What a senior companion does", [
            "A companion spends regular time with your parent at home: conversation, meals together, a walk, a drive to an appointment or the grocery store, and light help around the house.",
            "This is companion care, not medical or nursing care. If your family member needs medical support, we will say so and help you think through what kind of provider to look for.",
            "As with our nannies, the family engages the companion directly and we stay involved after the introduction.",
        ]),
        "facts": [
            ("Type of care", "Companion, in-home", "Company and light help. Not medical or nursing care."),
            ("Schedule", "Built around your parent", "A few visits a week or a regular daily pattern."),
            ("Vetting", "Five steps", "The same standard we apply to caregivers for children."),
            ("Rates", "By consultation", "We go through the arrangement and cost on the first call."),
        ],
        "how": ("Why families ask a nanny agency", [
            f"Many of the families who call us about a parent first came to us for a nanny. They already know how we check people: we call references ourselves, we interview in person, and we look at judgement as well as records. Our {VET} is the same for senior companions.",
            "We start with a conversation about your parent: their routine, their temperament, what they still love doing and what has become hard. A good match depends on those details more than on a résumé.",
        ]),
        "local": ("Senior companions in San Antonio", [
            "We arrange companion care for families across San Antonio, including Terrell Hills, Alamo Heights, Olmos Park and Castle Hills. One Terrell Hills family told us the way we vetted their mother-in-law's caregiver was the same way we would have vetted someone for their children, and that it mattered.",
        ]),
        "faqs": [
            ("Do you provide medical or nursing care?", "No. We arrange companion care: company, light help at home and a regular friendly presence. If your family member needs medical care, we will tell you honestly that a different kind of provider is the right fit."),
            ("How are senior companions vetted?", "The same way as our nannies: a federal background check and driving record, two reference calls made by us, a social-media review, a 90-minute in-person interview, and ongoing check-ins after placement."),
            ("Can we choose the schedule?", "Yes. Some families want a few afternoons a week and others want a regular daily pattern. We build the arrangement around your parent's routine."),
        ],
    },
}

ATX = {
    "full-time-nanny": {
        "title": "Full-Time Nanny Austin, TX | Caring Nannies",
        "desc": "Full-time nanny placement in Austin. Each search led personally by Samantha, five-step vetting, a match in about 14 days and a six-month fit guarantee.",
        "h1": "Full-Time Nanny in Austin",
        "lead": "A dedicated nanny for 25 to 50 hours a week, found and vetted for you by a family agency that has done this since 1989.",
        "summary": "Caring Nannies of Austin, Texas places full-time nannies for roles of 25 to 50 hours a week. Samantha Fuhrmann leads each Austin search personally, every candidate passes a five-step vetting, and most matches are made within about 14 days. Long-term placements carry a six-month fit guarantee. Experienced full-time nannies in Austin earn $25 to $35 an hour, paid by the family. Call (737) 260-7838, every day from 7 AM to 9 PM.",
        "what": ("What full-time care covers", [
            "Your full-time nanny owns the weekday: breakfast, drop-off, naps, the park, pickup, and the handover when you get home. She tracks the small things, like which shoes fit this month and when the next growth spurt is due.",
            "The children's laundry, meals and play spaces are part of the job. Wider household help, such as family meal prep or errands, can be included if you agree it and pay for it from the beginning. We help you write a role that is fair to both sides.",
            "The nanny is your employee, not ours. We are a referral agency, which means our work is the search, the vetting and the support after she starts.",
        ]),
        "facts": [
            ("Hours", "25 to 50 a week", "A consistent weekly schedule, shaped around your work and commute."),
            ("Typical pay", "$25 to $35 an hour", "The Austin range for experienced full-time nannies. Experience, languages and driving move the number."),
            ("Time to match", "About 14 days", "From first call to accepted offer for most roles."),
            ("Guarantee", "Six months", "A free re-match if the fit is not right in the first six months."),
        ],
        "how": ("How an Austin search runs", [
            "Samantha starts with a 30-minute call. She has two young children of her own and came up through Austin's tech world, so she knows what a 7 AM stand-up and a daycare waitlist do to a household. Within days you receive a shortlist of two to four candidates, each with a written brief.",
            f"Interviews happen at your home, on your schedule. Once you choose, we help with the offer letter, payroll and a trial week, and we check in at 30 and 90 days. There is one placement fee, due when your nanny accepts; read {FEE}.",
        ]),
        "local": ("Full-time nannies across Austin", [
            "We place full-time nannies in Tarrytown, Old Enfield, Pemberton Heights, West Lake Hills, Rollingwood and Barton Creek, and in the communities around Austin: Bee Cave, Lakeway, Round Rock, Cedar Park, Pflugerville, Dripping Springs and Georgetown.",
            "Austin commutes shape the role. If you are on MoPac or 360 twice a day, tell us, and we will look for a nanny for whom your address is an easy drive.",
        ]),
        "faqs": [
            ("How much does a full-time nanny make in Austin?", "For experienced full-time nannies in Austin we see $25 to $35 an hour, depending on years of experience, languages, special-needs experience, driving and overnight comfort. You pay your nanny directly. We benchmark every offer so you neither overpay nor lose her in six months."),
            ("How long does a full-time nanny search take in Austin?", "Most matches are made within about 14 days of the first call. A role with unusual requirements can take longer, and we will tell you that at the start."),
            ("Who runs the search?", "Samantha Fuhrmann, who leads Caring Nannies in Austin and is part of the family behind the agency. She handles your search herself."),
            ("What if the nanny is not the right fit?", "If your nanny is not right at any point in the first six months, for any reason, we re-match you at no charge. That is our six-month fit guarantee on long-term placements."),
        ],
    },
    "part-time-nanny": {
        "title": "Part-Time Nanny Austin, TX | Caring Nannies",
        "desc": "Part-time nanny placement in Austin, 10 to 24 hours a week. One consistent, five-step vetted nanny for hybrid work weeks and regular schedules.",
        "h1": "Part-Time Nanny in Austin",
        "lead": "A consistent nanny for the days you are in the office, the mornings you need to yourself, or the hours daycare does not cover.",
        "summary": "Caring Nannies of Austin, Texas places part-time nannies for 10 to 24 hours a week on a recurring schedule. Families get one consistent nanny who has passed the agency's five-step vetting, and Samantha Fuhrmann leads each Austin search. The family employs the nanny directly and pays a single placement fee when she accepts. Call (737) 260-7838, every day from 7 AM to 9 PM.",
        "what": ("Who part-time care suits", [
            "Part-time works well for hybrid schedules: a nanny on your three office days, or every morning until noon. It also suits families who want a regular block of help each week without handing over the whole week.",
            "It is always one person on a set pattern. She gets to know your children, your house and your rules, and you stop rebuilding childcare every Monday.",
        ]),
        "facts": [
            ("Hours", "10 to 24 a week", "Recurring days and times. Above 25 hours a week is a full-time role."),
            ("Consistency", "One nanny", "The same caregiver each visit."),
            ("Vetting", "Five steps", "Identical to full-time: background and driving checks, reference calls, social-media review, interview, check-ins."),
            ("Fee", "Paid once", "One placement fee on acceptance. Nothing monthly, nothing hourly to us."),
        ],
        "how": ("Finding a part-time nanny in Austin", [
            f"Samantha begins with your actual week: which days are fixed, which move, and how far ahead you know. From there she builds a shortlist of two to four nannies who want those hours. Each has cleared our {VET}.",
            "Good part-time nannies are in demand in Austin, and the best ones choose roles with predictable hours. The clearer your schedule, the stronger your shortlist.",
        ]),
        "local": ("Part-time care around Austin", [
            "We place part-time nannies across Austin and nearby communities, from Tarrytown and Rollingwood to Bee Cave, Cedar Park and Round Rock. If you are further out, call us and we will tell you honestly whether we can serve you well.",
        ]),
        "faqs": [
            ("What counts as part-time?", "A recurring schedule of 10 to 24 hours a week. For one-off evenings, ask about our babysitter membership instead."),
            ("Can a part-time nanny cover my hybrid work schedule?", "Yes, that is one of the most common requests we get in Austin. It works best when your office days are the same each week. If they move, tell us how much notice you usually have."),
            ("How is a part-time nanny paid?", "By you, directly, at a rate the two of you agree. We help you benchmark it for Austin. The agency charges a single placement fee and takes nothing from her wages."),
        ],
    },
    "night-nanny": {
        "title": "Night Nanny Austin, TX | Newborn Care | Caring Nannies",
        "desc": "Night nannies and overnight newborn care in Austin. Vetted newborn specialists, gentle sleep training on request, usually arranged within days.",
        "h1": "Night Nanny in Austin",
        "lead": "Overnight newborn care in your home, so the people who have to function tomorrow can sleep tonight.",
        "summary": "Caring Nannies of Austin, Texas arranges night nannies for families with newborns. A vetted newborn specialist arrives around 9 PM and covers feeds, changes and settling through the night, with gentle sleep training available on request. Most families book three to five nights a week for the first 12 weeks, and requests are usually arranged within days. Call (737) 260-7838, every day from 7 AM to 9 PM.",
        "what": ("What happens overnight", [
            "Your night nanny arrives in the evening, gets a quick handover, and takes it from there. She feeds the baby or brings the baby to you to nurse, then handles the burping, the changing and the hour of settling that follows. You wake up to a short report and a baby who has been cared for all night.",
            "If you want to work toward longer stretches of sleep, she can guide gentle sleep-training methods. If you want someone with formal newborn training, ask us for a credentialed Newborn Care Specialist.",
        ]),
        "facts": [
            ("Hours", "Overnight from 9 PM", "The whole night shift, in your home."),
            ("Typical booking", "3 to 5 nights a week", "Most often for the first 12 weeks."),
            ("Time to arrange", "Usually days", "Faster than a full-time search."),
            ("Rates", "By consultation", "They vary with nights, multiples and credentials. Samantha covers them on the first call."),
        ],
        "how": ("Arranging a night nanny in Austin", [
            f"Call Samantha or use the form below. She will ask about your due date or your baby's age, how feeding is going and how many nights would make a difference, then introduce a specialist. All of our night nannies have passed the agency's {VET}.",
            "Many Austin parents are far from grandparents and other family help. If that is you, it is worth arranging night care before the birth, so there is a plan for the first weeks home.",
        ]),
        "local": ("Overnight care across the Austin area", [
            "We arrange night nannies for families in central Austin, West Lake Hills and Barton Creek, and out to Lakeway, Bee Cave, Round Rock and Cedar Park.",
        ]),
        "faqs": [
            ("How much does a night nanny cost in Austin?", "It depends on how many nights you book, whether you have twins or multiples, and whether you want a credentialed Newborn Care Specialist. We do not publish a rate because it varies. Samantha will go through current rates on the first call, with no obligation."),
            ("When should I book a night nanny?", "The third trimester is ideal, so you can meet her before the baby arrives. If your baby is already home, call now; night nanny requests are usually arranged within days."),
            ("Is a night nanny the same as a newborn care specialist?", "Not exactly. Both provide overnight newborn care. A Newborn Care Specialist has completed formal newborn training and typically advises on feeding and sleep as well. Credentialed specialists are available on request."),
            ("How long do families keep a night nanny?", "Most book three to five nights a week for the first 12 weeks. Some families want only the first few weeks, and others continue longer."),
        ],
    },
    "after-school-nanny": {
        "title": "After-School Nanny Austin, TX | Caring Nannies",
        "desc": "After-school nannies in Austin. Pickup, homework, activities and dinner started, 3 PM to 7 PM, with driving records checked. Call (737) 260-7838.",
        "h1": "After-School Nanny in Austin",
        "lead": "Someone you trust in the pickup line at three, so your workday can end when it is supposed to.",
        "summary": "Caring Nannies of Austin, Texas places after-school nannies, typically from 3 PM to 7 PM on school days. The nanny handles pickup, snacks, homework and the drive to activities, and can start dinner. Driving records are checked as part of the agency's five-step vetting. Call (737) 260-7838, every day from 7 AM to 9 PM.",
        "what": ("What the afternoon looks like", [
            "Pickup, a snack, homework at the kitchen table, then swim practice or a music lesson across town. An after-school nanny keeps that sequence moving and has dinner under way when you get home.",
            "With older children the skill is judgement. She knows when to help with the math and when to let them work it out, and she can tell the difference between a bad day and a real problem you need to hear about.",
        ]),
        "facts": [
            ("Hours", "3 PM to 7 PM", "School days. Early release, holidays and summer are agreed up front."),
            ("Driving", "Record checked", "Motor-vehicle history is reviewed in vetting and re-run each year."),
            ("Ages", "School-age children", "Elementary through the early teens."),
            ("Fee", "Paid once", "One placement fee when your nanny accepts."),
        ],
        "how": ("Matching for an Austin afternoon", [
            f"Austin traffic at 3 PM is its own requirement. Samantha looks for nannies who live near your school and home, so that pickup is reliable every day and not only on good-traffic days. Every candidate has passed our {VET}.",
            "We also help you settle the practical points before she starts: whose car she drives, how mileage is handled, and what happens on school holidays and over the summer.",
        ]),
        "local": ("School pickup in Austin", [
            "Our after-school nannies do pickup at St. Andrew's, Casis, St. Gabriel's and across Eanes ISD, and at schools throughout the Austin area. Tell us your school and we will build the search around the route.",
        ]),
        "faqs": [
            ("Will an after-school nanny drive my children?", "In most roles, yes. Each candidate's driving record is checked during vetting and re-run annually while she is active with us. We help you agree the car and mileage details in the offer letter."),
            ("What happens in the summer?", "It is your choice, and it is best decided before she starts. Some families move to longer summer hours, and some pause until August. We help you write it into the offer."),
            ("Can she manage more than one school pickup?", "Often, yes, depending on the schools and the timing. Give us the pickup times and addresses and we will tell you honestly whether one person can do it."),
        ],
    },
    "babysitters": {
        "title": "Babysitters Austin, TX | Sitter Membership | Caring Nannies",
        "desc": "Vetted babysitters in Austin through a monthly membership. A small, familiar group of trusted sitters for date nights, events and last-minute needs.",
        "h1": "Babysitters in Austin",
        "lead": "A small group of sitters you actually know, vetted the way we vet full-time nannies, ready when you need an evening.",
        "summary": "Caring Nannies of Austin, Texas offers a babysitter membership that gives families on-demand access to sitters who have passed the agency's five-step vetting. It covers date nights, events and short-notice needs. The agency aims for same-day coverage when it can, and booking by Wednesday is a safe bet for the weekend. Call (737) 260-7838, every day from 7 AM to 9 PM.",
        "what": ("How membership works", [
            "You join, and you have a vetted bench of sitters to call on. Tell us the date and the hours and we arrange someone.",
            "We send the same few sitters to your home where we can. Children settle faster with someone they recognize, and you can leave without a twenty-minute briefing.",
            "Membership is billed monthly. The sitter's hourly rate is paid to her directly.",
        ]),
        "facts": [
            ("Notice", "Same day when we can", "Book by Wednesday to be safe for the weekend."),
            ("Who comes", "A familiar few", "A small group of sitters your children get to know."),
            ("Vetting", "Five steps", "The same process as our full-time nannies."),
            ("Cost", "Monthly membership", "Plus the sitter's hourly rate, paid directly. Ask Samantha for current pricing."),
        ],
        "how": ("Why a membership", [
            f"Plenty of Austin families moved here without a network of relatives and old friends to call on. The membership is a substitute for that network: people who have been through our {VET} and whom your children already know.",
            "If we have placed a full-time nanny with you, the same pool provides backup when she is sick or on vacation.",
        ]),
        "local": ("Sitters around Austin", [
            "We arrange sitters for families across Austin, including Tarrytown, Old Enfield, Pemberton Heights, Rollingwood and West Lake Hills. Austin is our newest city, so call us with your address and we will tell you honestly what sitter coverage looks like for you.",
        ]),
        "faqs": [
            ("How do I book a sitter?", "Call or text (737) 260-7838 with the date and hours. We aim for same-day coverage when we can, and for a weekend evening, Wednesday is a safe deadline."),
            ("Are the sitters vetted?", "Yes, through the same five steps as our nannies: a federal background check and driving record, two reference calls made by us, a social-media review, an in-person interview and ongoing check-ins. CPR and Pediatric First Aid are verified."),
            ("Do you cover my part of Austin?", "Call us with your address. Austin is our newest city, and we would rather tell you the truth about sitter availability in your area than overpromise."),
        ],
    },
    "senior-care": {
        "title": "Senior Care Austin, TX | In-Home Companions | Caring Nannies",
        "desc": "In-home senior companion care in Austin. Company and light help for aging parents from caregivers who pass the same five-step vetting as our nannies.",
        "h1": "Senior Care in Austin",
        "lead": "A trusted companion for a parent at home, from the same agency and the same vetting families rely on for their children.",
        "summary": "Caring Nannies of Austin, Texas arranges in-home senior companion care. Companions offer company, light help around the home and a regular presence for aging parents and relatives. Each one passes the agency's five-step vetting, including a federal background check and two reference calls. Call (737) 260-7838, every day from 7 AM to 9 PM.",
        "what": ("What companion care includes", [
            "Time and attention, on a regular schedule: someone to talk with, share lunch, go for a walk, drive to an appointment or help with small tasks around the house.",
            "It does not include medical or nursing care. If that is what your parent needs, we will tell you plainly and point you toward the right kind of provider.",
        ]),
        "facts": [
            ("Type of care", "Companion, in-home", "Company and light help, not medical care."),
            ("Schedule", "Set with your family", "From a couple of visits a week to a daily routine."),
            ("Vetting", "Five steps", "No different from the caregivers we place with children."),
            ("Rates", "By consultation", "Samantha will go through cost and arrangement on the first call."),
        ],
        "how": ("Starting the conversation", [
            f"Samantha begins by learning about your parent as a person: their habits, their interests, and how they feel about having help at all. Every companion we introduce has passed our {VET}.",
            "If the first introduction is not the right fit, we look again.",
        ]),
        "local": ("Companion care in the Austin area", [
            "We arrange senior companions for families across Austin and the surrounding communities, including West Lake Hills, Lakeway, Georgetown and Round Rock.",
        ]),
        "faqs": [
            ("Is this medical home care?", "No. It is companion care: company, light help and a consistent friendly presence. For medical or nursing needs, a licensed home health provider is the right choice, and we will say so."),
            ("How do you vet senior companions?", "With the same five steps we use for nannies: a federal background check and driving record, two reference calls we make ourselves, a social-media review, an in-person interview, and regular check-ins after the introduction."),
            ("My parent is reluctant to have help. Can you still help?", "Often, yes. That reluctance is common, and the right personality match makes a large difference. Tell Samantha about it on the call and she will factor it into who she introduces."),
        ],
    },
}

EYEBROW = {
    "full-time-nanny": "Full-time nanny placement",
    "part-time-nanny": "Part-time nanny placement",
    "night-nanny": "Night nanny · Newborn care",
    "after-school-nanny": "After-school care",
    "babysitters": "Babysitter membership",
    "senior-care": "Senior companion care",
}
