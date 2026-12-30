# Travel Plans

*2026-12-26.*

Many people keep one running travel log each: every trip, large or small, in one place, often shared with a partner. The taxonomy had nowhere for it. `podcat:Trips` holds one trip per pod, and `podcat:Travel`'s own description repeated Travel Providers'.

- **`podcat:TravelPlans`**, under Travel, beside Trips and Travel Providers. One pod per person, in the space of the person whose travel it is. Travel Plans, Trips and Travel Providers point to each other. Travel's description now holds general travel information only.
- **Two ways to list a trip.** A trip with a pod of its own is named by reference (`itineraries:includesTrip`), and its legs and bookings stay in that pod. Any other trip is listed leg by leg, each leg or stay an `itineraries:TravelSegment`: kind, start, end, origin, destination, provider (an organization mention), flight or train number, confirmation code. Nothing is copied, so the plans and the trip never disagree.
- **Traveling together.** One shared Trips pod holds the trip. Each traveler keeps their own Travel Plans pod, and each names that trip pod. Neither plans pod owns the trip.
- **Traveling alone, sharing with a partner.** The traveler invites the partner to their Travel Plans pod. The pod stays in the traveler's space. The partner sees the whole schedule, private rather than secret.
- **Links, not copies, for documents.** A passport, a card or a trusted traveler number is linked from the pod's note, never written into the plans. Sharing the plans with a partner shares the schedule and nothing more. A link into a pod the partner doesn't hold leads nowhere for them.
- **The plans name their traveler** (`itineraries:traveler`). The pod space can't say whose plans they are, because each member places the pod in a space of their own.
- **A form, not a calendar.** The template declares a form (`TravelPlansShape` with `TravelSegmentShape`), since a calendar entry has no data format yet. `notes/open-items.md` item 1 now asks whether the plans should also show as a calendar.

Worked example: Alice's *Travel Plans* pod (graphs 161–163), shared with Dave. A solo Acme trip to Boston is listed as three segments. *Kyoto Trip 2027* is listed by reference, and its pod's note now links back.
