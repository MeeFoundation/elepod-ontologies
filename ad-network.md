# Private Advertising and the Elepod Ad Network

**Private advertising** aims to enable internet advertising tailored to the member's interests while eliminating the need for surveillance by cookies and other tracking technologies.

This document tells the whole design. It has two halves. The **Elepod app** matches offers against a member's pods and shows them, all on the member's own device. The **Elepod ad network** is the platform merchants use to publish campaigns to every instance alike. The two meet at one contract: the signed offer catalog that the network publishes and the app's offer matcher reads.

This is a draft. Of the design below, only what lands in a pod is in the ontologies: the `pod:OfferMatcher` connector, the `pod:offer` property and the `offers:Offer` record (see README.md's [Private Advertising](README.md#private-advertising) and other-ontologies.md's [Offers Ontology](other-ontologies.md#offers-ontology)). The rest is design, and its undecided parts are listed in [Open Questions](#open-questions).

## How It Differs from Ordinary Advertising

Digital advertising usually tracks the user across sites and apps, collects the data about them into a profile on an ad server, and lets the server pick which ads to show them, recognizing them by cookies, device fingerprinting and similar identifiers. Private advertising inverts that:

- **Ads come to the member.** Every instance fetches every campaign alike, so fetching reveals nothing about anyone.
- **Matching happens on the member's device.** The offer matcher reads the member's pods there. Nothing it reads leaves the device, and any model it uses runs there too.
- **Showing an offer contacts no one.** A creative arrives inside its signed campaign and is drawn from the member's own copy of a pod.
- **The merchant learns nothing about the member until the member takes an offer up.** Neither does the network or any of its hosts.

The name uses "private" in its everyday sense. In Elepod's own terms (README.md's opening "Secret and private" statement), the matching and the offers it produces are *secret*, but "secret advertising" sounds strange.

## The App's Half

The offer matcher is a connector, `pod:OfferMatcher`, which the member adds to their own copy of each pod they want matched. It is off by default and is never a tool or a member, so no other member of the pod sees it or its offers. Its only network traffic is fetching the network's campaigns. It keeps what it must remember for itself (frequency counts, dismissals, what has been shown) in its own module tags. Each offer it selects becomes a `pod:offer` on the member's own copy of the pod and is shown in that copy's secret **Offers** panel.

How the member turns the matcher on, the warning for a pod about someone else, the rule against matching an emergency pod, sharing an offer explicitly, and taking an offer up are app behavior: see app-behavior.md's [Offer Matcher](app-behavior.md#offer-matcher). For a worked offer, see example.md's [Private Advertising](example.md#private-advertising).

## The Ad Network's Half

The Elepod ad network lets a merchant reach Elepod members with little more work than adding one more ad network beside the ones it already uses.

### The Platform

The Mee Foundation specifies the ad network platform, and a range of commercial providers host it. A merchant integrates with any host, much as it would with another ad network, and uploads campaigns that the merchant signs. The host publishes them. Every Elepod instance fetches every host's campaigns alike.

### Campaigns

A campaign holds one or more creatives. Each creative carries:

- **its audience definition**: who the merchant is targeting, in the terms the merchant already uses elsewhere;
- **its bid**: what the merchant offers to pay for it.

Merchants bring campaigns they already run on other networks, so the platform imports the common forms of targeting, such as demographics, interests, in-market segments, location and device. A merchant does not have to rewrite a campaign for Elepod.

### Creatives

A creative is a self-contained file in one of the advertising industry's standard sizes and formats:

- **Sizes.** The IAB fixed ad sizes, such as 300×250, 728×90, 320×50, 300×600 and 160×600. A creative may come in several sizes, and the Offers panel shows whichever fits the device.
- **Formats.** Static images (JPEG, PNG, GIF, WebP), and HTML5 packaged as a zip holding every asset it uses.
- **Delivery.** Creatives arrive inside the signed campaign and are fetched with it. Nothing is fetched per offer, per view or per member.
- **Display.** The app draws the creative in the Offers panel, and drawing it contacts no one. HTML5 runs in a sandbox with no network, no storage and no access to the pod, so tracking pixels, click trackers and third-party scripts fail. A click inside a creative goes to the app, which starts the take-up flow for the offer's link. A creative never navigates by itself.

## Matching and Selection

The matcher does both steps on the member's device.

### Audience Normalization

Merchants describe audiences in many vocabularies, and pods describe people in Elepod's own. So the matcher brings both into one common vocabulary, the **IAB Tech Lab Audience Taxonomy**:

- **Campaign side.** Each creative's audience definition is mapped onto Audience Taxonomy segments. The result is the same for every member, so the platform could compute it once and ship it with the campaign, since it is as public as the campaign itself.
- **Pod side.** The pod's own data is mapped onto the same segments: its category tags, the space it sits in, and its form fields, such as a vehicle's make, model year and odometer reading, or a residence's region. This mapping is about the member, so it never leaves the device.
- **Comparison.** The matcher scores how closely the pod's segments meet each creative's audience.

### Selection

The matcher chooses which offers to show from a score that combines:

- **closeness of match** between the creative's audience and the pod's segments;
- **how often the creative has been shown** to this member, as a frequency cap with decay, counted in the matcher's module tags;
- **the bid.**

The winners become `pod:offer` values. The bid and the audience definition never reach the member's copy of the pod: they are inputs to selection, held in the matcher's own cache.

## What Lands in a Pod

Only the selected offer does. It is an `offers:Offer` held by `pod:offer` on the member's own copy of the pod, recording its merchant, the catalog that published it, the link that takes it up, and optionally its price, currency and last day (see other-ontologies.md's [Offers Ontology](other-ontologies.md#offers-ontology)). Campaigns, audiences and bids need no vocabulary in the ontologies, since none of them reaches a pod.

The ontologies do not yet record creatives. The design calls for an `offers:Creative` (a `sources:SourceItem` with its file name, media type and content hash), linked from the offer by `offers:creative` and sized by `offers:adSize`.

## Open Questions

The undecided parts are tracked in `notes/open-items.md`'s [Private advertising](notes/open-items.md#private-advertising) section:
- hosting and vetting;
- campaign size;
- offer lifecycle;
- billing and measurement;
- targeting that would leak;
- unmappable targeting;
- showing why an offer matched.

The reasoning behind the design is in the dated notes [2026-12-19-private-advertising.md](notes/2026-12-19-private-advertising.md) and [2026-12-19-elepod-ad-network.md](notes/2026-12-19-elepod-ad-network.md).
