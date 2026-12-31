# Home, Vehicle and Travel Services

*2026-12-31.*

"Home Providers" was accurate, but not a phrase people use, and "provider" suggests healthcare. What would a person look for when filing the electric company or a plumber?

- **Home Services, Vehicle Services and Travel Services** are the new names of Home, Vehicle and Travel Providers: `podcat:HomeServices`, `podcat:VehicleServices` and `podcat:TravelServices`, with their template pods renamed to match. The three were renamed together so that they stay parallel.
- **What each holds does not change.** Each still holds one pod per firm and declares the same form, if any. Travel Services' summary now says "travel companies".
- **Care Providers and Other Medical Providers keep their names**, "provider" being the everyday word there.
- **A category is not a service in the ontology's sense.** `s:Service` is a participant that can join a pod; a pod tagged Home Services is about a firm, which may have no such participant at all.

## Beside Homes and Vehicles, not beneath them

Each home and each vehicle has a pod of its own, so what did nesting the firms beneath them add? Only search: a search for Homes also returned every plumber and utility, with no way to ask for the homes alone, and a plumber's pod carried the implied tag Homes.

- **Home Services and Vehicle Services move up** to sit directly beneath Home & Belongings, beside Homes, Vehicles and Things. A search for Home & Belongings still finds them all; a search for Homes finds homes.
- **The rule**: beneath a topic, anything within the topic fits; beneath a countable kind, only kinds of that thing. Travel Services stays beneath Travel, which is a topic.
- **Nesting never gathered everything about a home anyway**: its mortgage and its insurance sit beneath Money.
- **Beyond these**: three Organization concepts the rule puts in question, settled in [2026-12-31-candidates.md](2026-12-31-candidates.md) and [2026-12-31-research-development.md](2026-12-31-research-development.md).

## Considered and not taken

- **Home Contractors**: leaves out utilities, landlords, brokers and homeowners associations.
- **Utilities & Contractors**: easy to recognize, but leaves out landlords and associations, and loses "Home".

## Diagram to redraw

`example/images/travel.png`: the Hilton pod's tag becomes `#TravelServices`.
