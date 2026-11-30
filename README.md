# ItsAI Polska / Orange - landing, PIN and news-banner preview

Open these local pages:

- **index.html** — main page: Radar Dnia, an original fictional Polish news/magazine portal with the ItsAI banner integrated into the homepage and six articles.
- **landing.html** — responsive ItsAI landing based on the supplied PHONE ORANGE reference.
- **news/index.html** — working compatibility copy of the news homepage; news navigation returns to the main `index.html`.
- **pin.html** — responsive PIN page based on the supplied PIN ORANGE reference.
- Footer pages: **contact.html**, **faq.html**, **terms.html**, **publisher.html**.
- Additional documents: **orange-info.html**, **privacy.html**, **withdrawal.html**, **regulamin.txt**, **formularz-odstapienia.txt**.

Everything is saved in the existing `itsai dot` folder. Original PNG/JPG references and the existing `banner` folder are preserved. No hosting or deployment has been performed.

## Design

The supplied hero is used unchanged, including its embedded title/logo and portrait strip. The orange/white landing keeps the reference's provider line, compact price under the button, consent checkbox on the first step only, legal paragraphs and footer. The first-step consent includes the additional Orange billing permission with a 70 PLN/month limit, following the updated reference. Desktop uses two columns without a surrounding phone frame; mobile uses the original single-column composition. The button has a gentle glow/shine that respects reduced-motion preferences.

The footer/help-page logo uses the supplied `itsAI_logo.png` at its original quality, displayed at the existing 45px desktop / 37px mobile widths.

Terms and the other footer pages use the original ItsAI help-page visual style: dark background, green links, top logo bar, menu, round back arrow, centered text and dark footer. Polish content and this offer's details are retained. All four footer items link to real local Polish pages. Return links lead to `landing.html` and preserve the PIN step when opened from there.

Radar Dnia uses an editorial masthead, local categories/search, a large lead story, article grid, sidebar and six original illustrative articles. The 120x600 placement displays the supplied 360x1800 image at its intended size. The mobile placement uses the supplied 300x300 variant. Both are clearly marked REKLAMA and link to the landing. This is a fictional demonstration portal, not a copy of or affiliation with a real publisher. That context is disclosed in the utility bar/footer and on `news/about.html`.

## Offer and navigation

Values in `offer.json` follow the supplied design:

- ItsAI / NEXT MOVE DIGITAL LTD.
- PLN 18.44 including VAT, every 7 days, recurring subscription.
- Support: support@nextmovedigital.com / 800 00 7173.
- Cancellation: STOP ITSAI to 80708 (0 zł), as supplied in the reference.
- Final button URL, supplied by the user: **https://itsai-online.com/al/VQez5**.

The complete navigation is **index.html (news) → advertising banner → landing.html → pin.html → https://itsai-online.com/al/VQez5**.

`Dalej` on `landing.html` requires the unchecked consent box to be explicitly selected and opens `pin.html`.

`Zamawiam i płacę` requires a five-digit PIN, matching the updated reference, and has no checkbox. It then navigates to the supplied external URL. The placeholder 89210 is only an example, not a prefilled or accepted test PIN. No confirmation/success screen is simulated.

**This local frontend does not request an SMS, authenticate a real PIN, bill a customer or prove activation.** It checks only the entered format. PIN, phone and consent values are not serialized into the redirect URL, logged or saved to browser storage. The form controls have no names, so the HTML fallback does not append these values either. The actual provider/Orange integration must supply real authentication, session continuity, consent evidence and billing. The live URL was not clicked or tested for purchase.

Clicking a banner or reading the mock news portal is not itself confirmation of a purchase.

## Polish footer and legal sources

The Polish help text was adapted from the original ItsAI FAQ and existing ItsAI help/terms structure, using the price, operator, support and cancellation details of this specific design. The production terms URL currently exposes the page shell rather than readable legal content, and the staging terms URL returned 503. The Polish local terms are therefore an adapted draft for review, not a claimed verbatim translation of current production terms or a legal-compliance certificate.

Sources consulted on 30 November 2026:

- ItsAI FAQ: https://itsai-online.com/faq
- ItsAI contact: https://itsai-online.com/contact-us
- ItsAI terms page: https://itsai-online.com/terms-and-conditions
- ItsAI staging terms (unavailable during this request): https://stage.itsai-online.com/terms-and-conditions
- Company identity/address: https://find-and-update.company-information.service.gov.uk/company/14906500
- Current Orange payment information: https://www.orange.pl/zobacz/plac-z-orange
- Orange documents: https://www.orange.pl/view/regulaminy_cenniki
- Orange personal-data information: https://www.orange.pl/mojedane
- Consumer rights, complaints and digital content: https://eli.gov.pl/api/acts/DU/2024/1796/text.html

The company registration number in the screenshot appeared to be an incomplete tax number. The publisher/legal pages instead use the verified Companies House number **14906500** and registered address. No unverified VAT number has been invented.

The supplied `regulamin Zamów z Orange` link opens a Polish local document hub pointing to the current official Orange documents, payments/limits and personal-data pages. A current service-specific Orange PDF was not available from the provided materials, so no old PDF has been presented as current. Replace this hub URL in the generator/config with the operator-approved direct document if Orange supplies it. The privacy text likewise needs to be aligned with actual hosting/payment processors and cross-border transfers before launch.

The immediate-access consent text follows the supplied reference. Before production, the provider must ensure that any loss of withdrawal rights meets the applicable requirements, including separate informed consent where required and durable confirmation. No blanket loss of consumer rights is inferred from simply visiting the page or typing a PIN.

## News photographs

The ItsAI hero and advertising creatives are local and unchanged. Editorial photographs are external Unsplash images, separate from the advertisement. A browser internet connection is needed to load them; they were not downloaded because outbound DNS in the local execution environment is unavailable. The static articles are original illustrative copy rather than factual news about current events.

The Warsaw photo comes from Tomas Oni on Unsplash: https://unsplash.com/fr/photos/un-bus-jaune-dans-la-rue-APFPizMurLY

The image URLs used by the layout are listed in `build_news.py`; replace them with licensed local assets if a completely offline package is needed.

## Rebuild

Only the Python standard library is needed:

```
python build.py
python build_news.py
```

Edit `offer.json` before rebuilding the landing/help pages. `styles.css`, `app.js`, `news.css` and `news.js` are directly editable. All navigation works from local HTML files; no build server is required.

## Verification

Local links, fragments, assets, original-image hashes, footer destinations, offer consistency, consent gating, PIN format, exact external redirect, absence of PIN serialization/storage, news search/category logic and JavaScript syntax were checked. No supported browser preview is available here, so rendered desktop/mobile appearance and live operator billing have not been browser/device tested.
