# Medical, Flattened, and Health, Balanced

*2026-12-31.*

Primary Care Physicians and Specialists were the only Person categories four levels down, beneath Medical Providers. And Medical Appointments was a category of its own, though Dental, Vision, Mental Health and Physical Therapy keep appointments in the provider's pod.

- **Medical Providers is gone as a level.** Primary Care Physicians and Specialists sit directly beneath Medical, beside **Other Medical Providers** (`podcat:OtherMedicalProviders`), one pod per clinic, hospital, urgent care center, pharmacy, home nursing service or hospice. The name says Medical because a tag is read on its own, and Home, Vehicle and Travel Providers exist too. No Person category is more than three levels down.
- **Medical Appointments is gone.** An appointment is something a pod holds, not a kind of pod: your appointments with a provider go in that provider's pod.
- **Medical declares the form it carried**, the care summary and the appointment, as Health declares the physical characteristics form. Medical holds one pod per person: the summary those who look after them share, with the next appointment.
- **The example's Appointment pod is tagged `podcat:Medical`.** Its form and graphs are unchanged.
- **Vet Visits stays** in the Pet branch. It holds the record of each visit, and has no dental or vision sibling to be inconsistent with.
- **Medical History becomes Health History**, directly beneath Health (`podcat:HealthHistory`): one pod per person, across every kind of care. It sat under Medical while Dental, Vision, Mental Health and the rest had no equivalent. The form keeps its name, Medical History, since pets use it too.
- **Medical Insurance becomes Health Insurance**, beneath Money › Insurance (`podcat:HealthInsurance`): one pod per medical, dental or vision policy. A vehicle's policy is not under Vehicles nor a home's under Homes, so every policy now sits beneath Insurance. The cost is that a search for Health does not find it.
- **Not taken**: a History and an Insurance under each kind of care. That adds about ten near-identical categories, like those removed on 2026-12-15 ([2026-12-15-person-areas.md](2026-12-15-person-areas.md)).
- **139 templates**, 33 of them declaring a tool.

This changes [2026-12-15-specialists.md](2026-12-15-specialists.md), which placed Specialists beneath Medical Providers.
