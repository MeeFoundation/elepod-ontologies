# Private Advertising

**Definition.** Private advertising inverts how digital advertising usually works. Usually, the user is tracked across sites and apps, the data about them is collected into a profile on an ad server, and the server picks which ads to show them, recognizing them by cookies, device fingerprinting and similar identifiers. Here nothing about the user reaches the advertiser or any ad server. The ads come to them instead: every merchant's offers are sent to every user alike, and the matching happens on the user's own device. The advertiser learns nothing about them until they choose to take up an offer.

The name uses "private" in its everyday sense, which clashes with this project's own terms. Elepod defines *private* as shared within a pod, and *secret* as never shared with anyone else. By that definition, the matching and the offers it produces are secret, so the precise name would be "secret advertising". That sounds strange, so we use the catchier name.

An on-device offer-matching connector, which a member adds to their own copy of a pod, is the only kind of advertising Elepod allows. The design is now in the ontologies and docs: `pod:OfferMatcher` and `pod:offer` in `pod.ttl`, `offers:Offer` in `other/offers.ttl`, README.md's [Private Advertising](../README.md#private-advertising), app-behavior.md's [Offer Matcher](../app-behavior.md#offer-matcher), and the RAV4 offer in example.md's [Private Advertising](../example.md#private-advertising). This note keeps the reasoning and the open questions.

**Governing rule: offers are secret.** Unless the member explicitly overrides it, an offer is seen only by the member it was made for. No other member of the pod sees it, owners included.

## What the current model already settles

- **Private, not secret.** What a member receives in a pod they may keep and use, with anything acting only for them, but never pass to anyone who did not receive it. A connector reading pod content for its member sits within this rule.
- **A `pod:Connector` is the member's own.** It sits on the member's own `pod:SecretPod`, links that copy to a capability on their own device, is never sent when the pod is shared, and is not a member: no other member sees it, and no claim in the pod is its own. What it must remember for itself it keeps in `pod:moduleTag`s under its module's namespace, which never leave the instance that wrote them.
- **A `pod:Tool` is shared.** Every member holds the same tools, and every tool projects its content into the shared pod graph, so a matcher built as a tool would be seen by every member.

## Offers are secret

An offer says something about the member it targets: what the matcher inferred about their interests, health, money or plans. A medical-supply ad appearing in a shared family pod tells every other member what was inferred about one of them. So an offer is not shared pod content.

- **Where offers live.** On the member's own copy of the pod they were matched against, beside their space, connectors, tags and meta note, never as a `pod:FormGraph` or any other claim in the shared pod. The UI shows them in a secret Offers panel of that copy. Offers are values of a new `pod:offer` property (domain `pod:SecretPod`, 0..N), each an offer node from `other/offers.ttl`. Module tags cannot hold them, since module tags are never shown to the user and an offer must be; nor can `pod:toolData`, which is about the pod's tools and holds at most one value. The matcher's own hidden state, such as frequency caps, dismissals and what has already been shown, needs no further property: it stays in the connector's module tags.
- **What an offer records.** Each offer node records where it came from: the merchant and the catalog that published it, and the link the member follows to take it up, such as the merchant's product page. Without the link the offer is not actionable.
- **The Assistant reads them.** The member's Assistant reads offers wherever it can read the pod they sit on, so the member can ask it about them ("any deals on tires?"). Offers are secret, and so is the Assistant chat, so nothing it says about them reaches anyone else. A pod walled off from the Assistant, which assistant.md's Assistant Control Rules allow only in later releases, hides its offers too.
- **Explicit override.** The member may share an offer to the pod, for example to propose a hotel deal in a shared trip pod. Sharing copies the offer into their own member graph as their own claim, its `prov:wasDerivedFrom` naming the offer node it was copied from. The offer's only audience is the member, so every co-member is new to it, and the app's audience warning always appears, naming who will see it for the first time. Nothing reaches co-members except by this act, and nothing reaches the merchant by it.

## On-device matching

- **The connector.** A new `pod:Connector` subclass, `pod:OfferMatcher`, running on the member's own device.
- **No remote language model or service.** The matcher sends no pod content to a remote language model or any other remote service: any model it uses runs on the device. Its only network traffic is fetching merchants' catalogs.
- **Widening `pod:Connector`.** `pod.ttl` defines a connector as a link from one member's copy of a pod to a capability on their own device (an address book, a web browser, a location service), which holds no pod content of its own, what it brings in becoming ordinary pod content. The offer matcher differs on both counts: it is a module that runs on the device rather than a capability the device already has, and what it brings in, offers, becomes secret data on the member's own copy rather than pod content. The definition widens to cover both: *a link from one member's own copy of a pod to a capability on that member's own device, whether one the device already offers (an address book, a web browser, a location service) or a module that runs there (an offer matcher), contributing that capability to the app's UI for that member alone; what it brings in becomes either ordinary pod content or data on the member's own copy, such as offers.* The rest holds unchanged: the connector is never sent when the pod is shared, holds no pod content of its own, keeps its own state in `pod:moduleTag`s, and is not a member.
- **Merchants host their own catalogs.** There is no central feed. Each merchant publishes a signed offer catalog of its own, which every instance fetches alike, so fetching reveals nothing about anyone.
- **Matching is local.** The member adds the offer matcher to their own copy of each pod they want matched (vehicles, homes, travel, interests). It reads the pod with the member's access and matches catalog offers against its content on the device.
- **Whole pods only.** The offer matcher reads the whole pod it is added to. The member chooses which pods it reads, never which graphs within a pod.
- **Off by default.** The offer matcher is on no pod until the member turns it on. Turning it on for one or more pods at once is an app feature; the model records only the resulting `pod:OfferMatcher` connector on each pod's copy.
- **Never on an emergency pod.** The app does not offer the matcher for a pod tagged `podcat:Emergency`, or for one carrying an emergency-plan form, whose graphs are validated by `emergencyshapes:EmergencyPlanShape`. The form is shared content, so removing the tag, which is the member's own, does not lift the rule. When a pod gains either, the app removes the matcher from it.
- **Pods about other people.** A member's pods include pods in their spaces for others: a child's health records, a parent's car, a pet's medications. Adding the matcher to one of those matches offers against that other party's content. This stays within the private rule, since the member received that content and the connector acts only for them, but the offers it produces are inferences about someone else, and the app says so when the member turns the matcher on for such a pod. The app treats a pod as about someone else when it sits in a space other than the member's default one, or when its derived subject includes a `p:Person` other than `:Self`, which catches a pod about a friend or relative kept in the default space. A shared pod with no form is about its members, so the warning appears for every such pod with another person in it.
- **Multi-member pods.** The connector acts only for its member, nothing it reads leaves the device, and it sits on that member's copy alone, so co-members see neither the connector nor its offers. Their claims still feed the matching like any other content the member can read: a co-member's note about their back pain can bring the member physiotherapy offers.
- **What merchants learn.** Nothing about any one member until they act on an offer. The aggregate counts under Measurement below are the one exception, and they identify no one.

### Example: Alice's RAV4 pod

The offer matcher is added to Alice's own copy of a pod she already has, and offers appear on that same copy. In her RAV4 pod:

```
RAV4 pod (pod:SharedPod: what every member holds alike)
├─ member: Alice's member graph (claimed by and about Alice)
├─ tool:   the note (pod:Note)
└─ tool:   the Vehicle form (pod:Form: her car's make, model, year, odometer)

Alice's copy (pod:SecretPod: what only she sees)
├─ space, tags, meta note
├─ connector: the offer matcher (pod:OfferMatcher)
└─ offer:     offers matched against this pod (pod:offer, 0..N)
```

1. Alice adds the offer matcher to her copy of the RAV4 pod. It is neither her Assistant nor a member of the pod. The pod sits in her default space and is about her car, so no warning appears.
2. The connector fetches merchants' catalogs. On her device, it matches them against what Alice can read in the pod, for example finding a tire offer because the odometer reading is high.
3. It writes the match to Alice's own copy of the pod, and it appears in her secret Offers panel. If anyone else were a member of the pod, they would see neither the offer, nor the connector, nor that a match was made.
4. It records in its module tags that the offer was shown.
5. If Alice takes up the offer, she creates a new pod with the tire merchant's `s:ServiceProvider`. That is the only new pod, and the first point at which the merchant learns who she is.

A secret pod is not a second pod. Every pod a member holds is typed `pod:SecretPod`, being that member's own copy of the shared pod. Offers matched across several pods remain on each pod. A view listing all of them is app-level and is not a pod.

## Taking up an offer

Acting on an offer is the first moment the merchant learns anything about the member, and it takes one of two forms:

- **A merchant on Elepod.** Taking up the offer starts a relationship: a new pod with the merchant's own `s:ServiceProvider` as member, like any bank or retailer pod, holding only what the member chooses to put in it.
- **A merchant not on Elepod.** Most merchants will have no `s:ServiceProvider`. Taking up their offer means following the offer's link to their website, where ordinary tracking by cookies and fingerprinting resumes: from then on the merchant knows what any website knows about its visitors. Before the link opens, the app warns: "You're leaving the protected world of this pod." with **Continue** (the default) and **Cancel**. On Continue it opens the link in the member's paired browser, the one the app remembers for them (app-behavior.md's Browser Extension), and otherwise in the device's default browser.

## Vocabulary

Placed by CLAUDE.md's Where a New Term Goes:

- **`other/offers.ttl`**, with its shapes in `other/shacl/offers-shacl.ttl`: the offer class, aligned to schema.org `Offer`, since an offer is a record.
- **`pod.ttl`**: `pod:offer`, its range the offer class in `other/offers.ttl`, referenced by name; `pod:OfferMatcher`, a `pod:Connector` subclass; and the widened `pod:Connector` comment.

## Open questions

- **Finding and trusting catalogs.** How an instance learns which catalogs exist without that list becoming a central feed under another name, and how a dishonest catalog is kept off members' devices: a signature shows who published an offer, not that the offer is honest.
- **Catalog size.** Every instance fetches every catalog. Fetching only part, by region for example, would reveal which part a member is interested in.
- **Offer lifecycle.** Who removes an expired offer from the member's copy, and whether offers stay when the member removes the matcher from a pod.
- **Measurement.** Merchants will want conversion figures. The connector could report anonymous aggregate counts per offer (shown, redeemed) and nothing per member; the mechanism is undesigned.
