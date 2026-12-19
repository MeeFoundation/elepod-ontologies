# The Elepod Ad Network

This note extends [private advertising](2026-12-19-private-advertising.md) into an ad network that merchants can use. Everything that note settles still holds: the offer matcher (`pod:OfferMatcher`) is a connector on the member's own copy of a pod, and is never a tool or a member. Offers are secret to the member. The app warns before matching a pod about someone else, never matches an emergency pod, and lets a member share an offer only by explicitly copying it into their own member graph. Taking an offer up goes through the "leaving the protected world" warning and opens in the member's paired browser. This note covers where offers come from, how they are matched and chosen, and how they are shown. The design is now drafted in [ad-network.md](../ad-network.md); creatives are not yet in the ontologies.

**Goal.** Private advertising aims to enable internet advertising tailored to the member's interests while eliminating the need for surveillance by cookies and other tracking technologies. The Elepod ad network lets a merchant reach Elepod members with little more work than adding one more ad network beside the ones it already uses. Nothing about any member reaches the merchant, the network, or any host of the network until the member takes an offer up.

## The platform

The Mee Foundation specifies the ad network platform, and a range of commercial providers host it. A merchant integrates with any host, much as it would with another ad network. It uploads campaigns, signed by the merchant, and the host publishes them. Every Elepod instance fetches every host's campaigns alike, so fetching reveals nothing about anyone. The matcher's only network traffic is these fetches.

## Campaigns

A campaign holds one or more creatives. Each creative carries:

- **its audience definition:** who the merchant is targeting, in the terms the merchant already uses elsewhere;
- **its bid:** what the merchant offers to pay for it.

Merchants bring campaigns they already run on other networks, so the platform imports the common forms of targeting, such as demographics, interests, in-market segments, location, and device. The point is that a merchant does not have to rewrite a campaign for Elepod.

## Creatives

A creative is a self-contained file in one of the advertising industry's standard sizes and formats:

- **Sizes.** The IAB fixed ad sizes, such as 300×250, 728×90, 320×50, 300×600 and 160×600. A creative may come in several sizes, and the Offers panel shows whichever fits the device.
- **Formats.** Static images (JPEG, PNG, GIF, WebP), and HTML5 packaged as a zip holding every asset it uses.
- **Delivery.** Creatives arrive inside the signed campaign, fetched with it. Nothing is fetched per offer, per view or per member.
- **Display.** The app draws the creative in the **Offers** panel of the member's own copy of the pod, and drawing it contacts no one. HTML5 runs in a sandbox with no network, no storage and no access to the pod, so tracking pixels, click trackers and third-party scripts fail. A click inside a creative goes to the app, which starts the take-up flow for the offer's link. A creative never navigates by itself.

## Audience normalization

Merchants describe audiences in many vocabularies, and pods describe people in Elepod's own vocabulary, so the matcher brings both into one common vocabulary: the **IAB Tech Lab Audience Taxonomy**. All of this happens on the device.

- **Campaign side.** The matcher maps each creative's audience definition onto Audience Taxonomy segments. This is the same for every member, so it could be done once by the platform and shipped with the campaign, provided the result is public like the campaign itself.
- **Pod side.** The matcher maps the pod's own data onto the same segments: its category tags, the space it sits in, and its form fields, such as a vehicle's make, model year and odometer reading, or a residence's region. This mapping is about the member, so it is never shipped anywhere.
- **Comparison.** The matcher then scores how closely the pod's segments meet each creative's audience.

## Selection

The matcher chooses which offers to show from a score that combines:

- **closeness of match** between the creative's audience and the pod's segments;
- **how often the creative has been shown** to this member, as a frequency cap with decay, counted in the matcher's own module tags;
- **the bid.**

The winners become `pod:offer` values on the member's own copy of the pod, and each is shown with its creative. The bid and the audience definition never reach the member's copy: they are inputs to selection, held in the matcher's own cache.

## Vocabulary impact

To be added when this is folded into the docs:

- `offers:Creative`, a `sources:SourceItem` (file name, media type, content hash), and `offers:creative` linking an `offers:Offer` to one or more creatives, with `offers:adSize` giving each one's IAB size.
- No vocabulary for campaigns, audiences or bids, since none of them reach a pod.
- In the scaffolding, a pod folder would gain an `_offer-files` folder for creative files, since an offer is secret to its member and belongs in neither `_pod-files` nor `_attachment-files`.

## Open questions

- **Hosting and vetting.** Who may host the platform, how hosts stay in step so that every instance sees every campaign, and how a dishonest campaign is removed: a signature shows who published an offer, not that it is honest.
- **Size.** Every instance fetches every campaign, creatives included. Fetching only part, by region for example, would reveal which part a member is interested in.
- **Billing and measurement.** A bid implies payment, per impression or per take-up. How the counts reach merchants and hosts without identifying any member is undesigned.
- **Targeting that would leak.** Customer-match lists, retargeting and lookalike audiences depend on knowing who someone is or what they did elsewhere. Shipping a customer list to every instance would publish the merchant's customers. These may simply be unsupported.
- **Unmappable targeting.** What the matcher does with targeting that has no Audience Taxonomy segment.
- **Why an offer matched.** Whether an `offers:Offer` records the segments that matched, so the member can see why they got it.
- **Offer lifecycle.** Who removes an expired offer, and whether offers stay when the matcher is removed from a pod.
