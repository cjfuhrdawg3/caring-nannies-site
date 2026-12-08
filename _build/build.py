#!/usr/bin/env python3
"""Generate the service, agency and guide pages, plus sitemap.xml.

Run from anywhere:  python3 _build/build.py
Then rebuild the CSS: npx tailwindcss -i src/input.css -o css/tailwind.min.css --minify

index.html and austin/index.html are hand-edited and are not touched here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content_guides
import content_pages
import content_services
from layout import (SITE, CITIES, SERVICES, facts, faq, footer, links, page, prose, section, summary)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-07"
written = []


def write(path, html_text):
    target = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as f:
        f.write(html_text)
    written.append(path)


def service_pages():
    for city, data in (("sa", content_services.SA), ("atx", content_services.ATX)):
        c = CITIES[city]
        for slug, name, form_value in SERVICES:
            d = data[slug]
            path = f'{c["svc_base"]}{slug}/'
            faq_html, faq_ld = faq(d["faqs"], f'{name} questions, answered')
            others = [(f'{c["svc_base"]}{s}/', f'{n} in {c["name"]}', content_services.EYEBROW[s])
                      for s, n, _ in SERVICES if s != slug]
            body = summary(d["summary"])
            body += prose("The service", d["what"][0], d["what"][1])
            body += facts("At a glance", f'{name} in {c["name"]}: the essentials', d["facts"], bg="bg-cream")
            body += prose("The process", d["how"][0], d["how"][1])
            body += prose(c["name"], d["local"][0], d["local"][1], bg="bg-cream")
            body += faq_html
            body += links("More from Caring Nannies", f'Other services in {c["name"]}', others[:5] + [
                ("/how-our-fee-works/", "How our fee works", "One flat fee, paid once."),
            ])
            svc_ld = {
                "@type": "Service",
                "@id": SITE + path + "#service",
                "name": f'{name} in {c["name"]}, TX',
                "serviceType": name,
                "description": d["desc"],
                "url": SITE + path,
                "provider": {"@id": c["biz_id"]},
                "areaServed": {"@type": "City", "name": c["name"], "containedInPlace": {"@type": "State", "name": "Texas"}},
            }
            write(path, page(
                path=path, title=d["title"], desc=d["desc"], h1=d["h1"],
                eyebrow=f'{content_services.EYEBROW[slug]} · {c["name"]}, Texas',
                lead=d["lead"], body=body, crumbs=[(d["h1"], None)], city=city,
                schema=[svc_ld, faq_ld], service_value=form_value))


def agency_pages():
    for fn in (content_pages.fee, content_pages.vetting, content_pages.guarantee, content_pages.about,
               content_pages.reviews, content_pages.employers, content_pages.jobs):
        kw = fn()
        write(kw["path"], page(**kw))


def guide_pages():
    org = {"@type": "Organization", "name": "Caring Nannies", "url": SITE + "/"}
    cards = []
    for g in content_guides.GUIDES:
        path = f'/guides/{g["slug"]}/'
        faq_html, faq_ld = faq(g["faqs"], "Quick answers")
        body = summary(g["summary"], label="The short answer")
        for i, (eyebrow, heading, paras) in enumerate(g["sections"]):
            body += prose(eyebrow, heading, paras, bg="bg-paper" if i % 2 == 0 else "bg-cream")
        body += faq_html
        body += links("Keep reading", "Related pages", g["related"])
        article = {
            "@type": "Article", "headline": g["title"], "description": g["desc"],
            "datePublished": content_guides.PUBLISHED, "dateModified": TODAY,
            "author": org, "publisher": org, "mainEntityOfPage": SITE + path,
            "image": SITE + "/images/hero.jpg",
        }
        write(path, page(
            path=path, title=f'{g["title"]} | Caring Nannies', desc=g["desc"], h1=g["h1"],
            eyebrow="Guide · Updated December 2026", lead=g["lead"], body=body,
            crumbs=[("Guides", "/guides/"), (g["h1"], None)], city=g["city"],
            schema=[article, faq_ld], og_type="article"))
        cards.append((path, g["h1"], g["card"]))

    body = summary("Plain answers to the questions parents ask before hiring a nanny in San Antonio or Austin, Texas: what a nanny costs, what an agency fee buys, how pay works and what a placement guarantee covers. Written by Caring Nannies, a family-run nanny agency founded in 1989.", label="About these guides")
    body += links("All guides", "Guides for families", cards, bg="bg-paper")
    body += prose("Have a question we have not answered?", "Ask us directly.", [
        "Call or text (210) 880-2280 in San Antonio or (737) 260-7838 in Austin, every day from 7 AM to 9 PM. A first conversation is free and carries no obligation.",
    ], bg="bg-cream")
    write("/guides/", page(
        path="/guides/", title="Nanny Guides: San Antonio & Austin | Caring Nannies",
        desc="Guides for parents hiring a nanny in San Antonio or Austin, Texas: nanny costs and pay, agency fees, bilingual nannies, relocation and placement guarantees.",
        h1="Guides for families", eyebrow="Nanny hiring guides",
        lead="Straight answers on cost, pay, agencies and guarantees, from a family agency that has placed nannies since 1989.",
        body=body, crumbs=[("Guides", None)],
        schema=[{"@type": "CollectionPage", "name": "Guides for families", "url": SITE + "/guides/"}]))


def sitemap():
    urls = ["/", "/austin/"] + written
    rows = "\n".join(f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>" for u in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n')


def footer_partial():
    """Written so the hand-edited city pages can be given the same footer."""
    with open(os.path.join(ROOT, "_build", "footer.partial.html"), "w", encoding="utf-8") as f:
        f.write(footer() + "\n")


if __name__ == "__main__":
    service_pages()
    agency_pages()
    guide_pages()
    sitemap()
    footer_partial()
    print(f"wrote {len(written)} pages")
    for p in written:
        print(" ", p)
