# Payment Cards

*2026-12-23.*

A person's payment cards were scattered: a debit card's details in its bank's `podcat:BankingPayments` pod, claimed by the bank; a credit card's in its lender's `podcat:LendingCredit` pod; the plastic card itself in `podcat:Things`. A new category gathers them in one pod a household can share.

- **`podcat:PaymentCards`**, directly under `podcat:Money`. One pod per household, shared with the people in it, or one per person, holding every debit and credit card its members carry, whatever the issuer. Banking & Payments, Lending & Credit and Things each point to it, and it points back: the issuer's own record stays in the issuer's pod, and the plastic card and where it is kept stay in Things.
- **The card list is the form's topic.** The template declares one form tool whose topic is a `banking:PaymentCardList`; each member contributes one graph about it (`banking:includesCard`), and the app shows them merged, as with the household emergency plan.
- **Credit cards are now modeled.** `banking:PaymentCard` is the parent of `banking:DebitCard` and the new `banking:CreditCard`, which uses the same designators. No loaded ontology declares a CCO credit card class, so a credit card carries `banking:CreditCard` alone. `banking:issuedBy` names a card's issuer as a `mention:OrganizationMention`. Persona's *has payment card* check now accepts either kind.
- **Copies follow the existing rule.** A card copied from the issuer's pod becomes the copying member's own claim, each designator carrying `prov:wasDerivedFrom` naming the issuer's graph, and the app warns first when other members of the pod never received it.

Worked example: Alice and Dave's *Payment Cards* pod (graphs 153–156). Alice's Citi debit card is copied from Citibank's graph 76 with a warning, since Dave isn't a Citibank pod member. Her Chase credit card and Dave's credit union card exist only in this pod.
