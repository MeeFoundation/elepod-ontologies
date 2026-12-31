# Family & Household, and Legacy Plans

*2026-12-31.*

Family covered relatives, pets and caregivers. But a family is also a household, the living unit, and what a household keeps together had no home of its own: its emergency plan was an area by itself, and its shared passwords sat under Companies because logins come from every kind of firm. There was also nowhere for a "death box", what the people someone leaves behind will need.

- **Family & Household** (`podcat:FamilyHousehold`) replaces Family. It holds the relatives, pets and caregivers as before, and what the household keeps together. The Person branch has thirteen areas.
- **Emergency moves beneath it.** This reverses part of [2026-12-15-emergency.md](2026-12-15-emergency.md), which made Emergency an area so that it would be on the first list scanned in a crisis. It is now one level down.
- **Passwords moves beneath it**, from Companies. Payment Cards stays under Money, its natural home.
- **Home & Belongings stays an area of its own.** Family & Household is the people and what they run together; Home & Belongings is the place and the possessions. Possessions are often one person's own, a former or rented-out home belongs to no current household, and a search for family should not return utilities and warranties.
- **Legacy Plans** (`podcat:LegacyPlans`) is the death box: one pod per person, in that person's space. It is a gathering pod, like Emergency, Passwords and Payment Cards. It holds copies of the will, policies, logins and codes, so that it can be used or printed on its own, while the originals stay in their own pods.
- **A new form**, `legacy:LegacyPlan` in `other/legacy.ttl`: people in charge and to notify, documents (a copy, where the original is kept, or both), accounts with their logins and what to do with each, access codes, and wishes as free text. It reuses `sa:ServiceAccount` and `sa:AccessCode`, so a login or a code is copied whole.
- **Family first names the relative categories.** A relative's pod carries only Immediate Family, Extended Family or In-Laws / Step-Family, since the area now holds more than relatives.
- **The Placement Rules name three exceptions.** Tags under Family & Household are relationship tags, except Emergency, Passwords and Legacy Plans, which are life-aspect tags. Otherwise an aging parent's legacy plan would be placed in the user's own space.

The example has no Legacy Plans pod. Its Emergency and Passwords pods keep their tags.

- **Every change to a claim is offered to the other pods it is relevant to.** Updating, replacing, adding and deleting all work alike, whether the change is the user's own or arrives from someone whose claim they copied: the app lists the relevant pods and the user chooses all, some, none or **Remind me later**, which asks again when they next open one of those pods. Everything still waiting is listed in one place, Pending Updates. This is what keeps a gathering pod current (elepod-app's app-behavior.md, Editing a Claim Made in Several Pods).
- **Passwords has a diagram of its own**, `example/images/passwords.png`, no longer drawn in `companies.png`.

## Left open

In [open-items.md](open-items.md), under Legacy plans: releasing a pod on death, offer matchers, and printing a pod.
