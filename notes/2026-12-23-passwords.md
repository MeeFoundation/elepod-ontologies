# Passwords

*2026-12-23.*

Like payment cards, a household's logins were scattered, each one in the pod of the company it is held with. A new category gathers the ones a household shares, and the login itself now carries what a good password manager keeps.

- **`podcat:Passwords`**, under `podcat:Companies`, beside ID Verification. One pod per household, shared with the people in it, or one per person. Logins are held with firms from every area (banks, utilities, hotels, streaming services), so the catch-all Companies area takes it. Companies, Banking & Payments, Home Providers, Travel Providers and Sports & Entertainment each point to it, and it points back: the account stays in the company's pod, and a copy of its login can sit here. Payment Cards and Passwords point to each other.
- **The list is the form's topic.** The template declares one form whose topic is a `sa:PasswordList`. Each member contributes one graph about it (`sa:includesLogin`), and the app shows them merged, as with Payment Cards and the emergency plan.
- **A login is password-manager grade.** On `sa:ServiceAccount`:
  - A title.
  - An email the account is registered to, kept apart from the username.
  - Any number of websites.
  - A logo.
  - A one-time code secret (`otpauth://`).
  - Notes, using the CCO note pattern Contact Info's Remarks use.
  - Places it is used at.
  - Custom fields, each optionally concealed.
  - Security questions.
  - The date the password last changed.

  Username and password stay the only required fields, so the four other templates naming the shape are unaffected.
- **The logo is stored once.** The app fetches the website's favicon once and keeps it as a `sources:Image` file of the graph, which the user may replace. One device contacts the site, not every member's.
- **Location means where a login is used.** `sa:usedAt` names a place picked or created through `pshapes:PlaceShape`. It matters most for the new `sa:AccessCode`: a code that opens a door, an alarm, a Wi-Fi network or a safe, which has no username, email or website.
- **Concealed is about display, not sharing.** A concealed custom field is hidden until asked for, like a password, but every member who holds the login receives it. It is private, not secret.
- **A person may hold any number of accounts.** `shacl/persona-shacl.ttl` had capped CCO's *holds user account* at one per person, which a password list breaks; the cap is gone.

Worked example: Alice and Dave's *Passwords* pod (graphs 157–160). Alice's Google login is copied from her own claim in graph 73, so it records no origin. The app still warned her first, since Dave isn't a member of that pod. The household Netflix login and Dave's Google, Apple ID and Amazon logins exist only here. The home Wi-Fi is an access code used at `:Alice_Home`.
