# Pod Categories

This document describes the pod categories that ship with Elepod, a free, open-source application under development at The Mee Foundation. The app holds the user's information in **pods**, places to keep and collaborate on what concerns one thing: a relative, a passport, a bank, a trip. Pods do not nest. To find them again, the member who holds a pod tags it with zero or more categories (`pod:categoryTag`), freely added and removed. Each category is a concept in a SKOS concept scheme, `podcat:PodCategoryScheme`, defined in `pod-categories.ttl`.

Every pod also sits in one **pod space**, the life it belongs to: the user's own, or that of another person, an organization or a pet they keep information for. The scheme has one top concept for each kind of life, `podcat:Person`, `podcat:Organization` and `podcat:Pet`, and a pod's category tags all fall beneath the top concept its space is rooted at. The hierarchy is what makes search broaden: searching for a category also finds every pod tagged with a category beneath it. Two **qualifiers**, Former and Deceased, sit beneath no top concept and apply to a pod whatever else it is tagged with. A pod tagged with no category is shown as Custom.

Each of the four sections below opens with its categories as an outline, one sentence apiece, and then gives each category's details. The design behind the taxonomy is explained in the [Elepod Ontologies README](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#pod-categories).

## Reading an Entry

Each entry gives the concept's IRI and its place in the tree, then the one-sentence summary its section's outline shows, which is the concept's `skos:definition`. Up to four details follow, which together are its `skos:scopeNote`:

- **Holds**: the unit one pod holds, and what goes in it.
- **Not here**: what belongs to another category instead, and which one. Where two categories could take the same pod, each names the other here, and the two agree on which one holds it.
- **Rules**: the shared rules below that bear on the category, with anything particular to it.
- **Notes**: anything else.

A shared rule applies to every category it fits, whether or not the entry cites it; an entry cites a rule where a reader would otherwise have to work it out.

## Shared Rules

### One pod per unit

An entry's **Holds** names the unit one pod holds — a policy, a loan, a vehicle, a firm. One pod covers however many things that unit covers: one policy pod covers every vehicle or home it insures, and one bank pod every account and card held there. A unit spanning two kinds carries both tags. See [What makes a category](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#pod-categories) in README.md.

### Firm pod

A firm the organization deals with — a customer, prospect, supplier, partner, analyst firm, media outlet or law firm — has one relationship pod in the organization's space, tagged with what the firm is to the organization and holding what the firm is: its name, size, website and anything else its form records. That pod stays there once the firm has a pod space of its own. Its people, and every other pod about the organization's dealings with it (projects, meetings, contracts and the rest), go in a pod space for the firm once you keep any such pod, where its people are tagged with what they are to the firm, usually `podcat:Employees`. Until then, its people are members of its relationship pod or are named in its content. A person who works alone, or at a firm the organization keeps no pod for, has a pod of their own in the firm's category. See [Placing Pods in Spaces](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#placing-pods-in-spaces) in README.md.

### Ended → Former

A pod about a relationship or a standing thing that has ended carries `podcat:Former`, and keeps its other tags. There are three exceptions:

- **Retag rather than mark.** When a role or status changes but the relationship goes on, the tag changes instead: a prospect that becomes a customer is retagged Customers, a candidate who is hired Employees, and a reporting line or a working relationship that ends while the person stays (Direct Reports, Managers, Colleagues) loses its tag. Former marks the whole pod, so it is added only when the whole relationship has ended.
- **Dated things need nothing.** A pod whose own dates make it past — an expired document, a medication course run to its planned end, a tax year, a project, a meeting, an event — needs no qualifier. A document surrendered or replaced before it expires does carry Former.
- **Relatives are never Former.** When a marriage ends, the former spouse's pod is retagged; a relative or pet who has died carries `podcat:Deceased`. A pet given away or rehomed is the exception, and carries Former.

### Family first

A relative's pod carries only the relative categories — Immediate Family, Extended Family and In-Laws / Step-Family — even when the relative is also a friend, a colleague or a caregiver: family takes precedence over Friends & Others and Work. Someone else's relative, such as a friend's child, is not your family, and is tagged with what they are to you.

### Whose life

A pod goes in the pod space of the party whose life it is part of, whoever it is about: a child's school in the child's space, a caregiver in the space of the person cared for, a pet's medical care in the pet's space. A pod that serves several parties' lives, such as one policy covering several pets, sits in one of their spaces, chosen by the user. See [Placing Pods in Spaces](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#placing-pods-in-spaces) and [The Placement Rules](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#the-placement-rules) in README.md.

### Known through work

A person known through work is placed by the reach of the working relationship. Someone never met is kept beside the organization that captured them, tagged `podcat:Contacts` or named in a firm's pod; someone met within one organizational setting has a pod in that setting's space, tagged with what they are there; and someone whose working relationship spans more than one setting is a colleague, with a `podcat:Colleagues` pod in your default space. See [Placing Pods in Spaces](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#placing-pods-in-spaces) in README.md.

## Personal Categories

`podcat:Person` categories organize the information about one person's life, in a pod space rooted at `podcat:Person` — the user's own default space, and one for each other person whose life the user keeps, such as a child or an aging parent. A pod tagged with the bare top concept holds what concerns the person in general. The categories are grouped into twelve areas, each a concept directly beneath `podcat:Person`, so that a person choosing a tag scans one short list first. They run from what is closest to a person outward: their people (Family & Household, Community); what they live on (Health, Money, Home & Belongings); what they do and who they are officially (Work, Education, IDs & Legal); and what they take part in and enjoy (Occasions, Travel, Interests). Companies, the catch-all, comes last. That life includes the person's relationships: the people, groups, organizations and pets in it are tagged from the Family & Household, Community, Work and Companies areas. Family & Household also holds what the household keeps together, and every other area covers an aspect of the life itself — health, money, home, identity documents and the like.

The whole tree is also on one printable page, [personal-categories.pdf](https://github.com/MeeFoundation/elepod-ontologies/blob/main/personal-categories.pdf).

1. **[Family & Household](#family--household)** — the people and pets you count as family, the household you live in, and what it keeps together.
    - **[Immediate Family](#immediate-family)** — your closest living relatives — parents, siblings, spouses or partners, and children.
    - **[Extended Family](#extended-family)** — relatives outside your immediate family — grandparents, aunts, uncles, cousins, nieces and nephews.
    - **[In-Laws / Step-Family](#in-laws--step-family)** — relatives gained through marriage or legal guardianship — a spouse's parents and siblings, or children from a previous relationship.
    - **[Pets](#pets)** — a pet in your life, counted as part of your family.
    - **[Caregivers](#caregivers)** — a person or service that cares for someone in your family.
    - **[Emergency](#emergency)** — what a household and the people who help it need in an emergency.
    - **[Passwords](#passwords)** — the logins and access codes you and your household share, gathered in one place.
    - **[Legacy Plans](#legacy-plans)** — everything the people you leave behind will need when you die, gathered in one place.
1. **[Community](#community)** — the people and groups in your life outside your family.
    - **[Friends & Others](#friends--others)** — people you know socially who are not family — friends, acquaintances, neighbors and other connections.
    - **[Colleagues](#colleagues)** — people whose working relationship with you is your own, spanning more than one organizational setting.
    - **[Groups](#groups)** — a catch-all for clubs, charities, faith groups, support groups and other groups no more specific category covers.
1. **[Health](#health)** — your health across every kind of care, fitness, nutrition and mental health included.
    - **[Health History](#health-history)** — past and ongoing conditions, surgeries, injuries and allergies, across every kind of care.
    - **[Medical](#medical)** — your medical care overall, as opposed to dental or vision care.
        - **[Primary Care Physicians](#primary-care-physicians)** — your primary care doctor, the physician you see first for checkups, referrals and everyday health concerns.
        - **[Specialists](#specialists)** — a medical specialist you see for one kind of condition.
        - **[Other Medical Providers](#other-medical-providers)** — a clinic, hospital, pharmacy or other medical provider that is not one of your physicians.
    - **[Dental](#dental)** — dental care.
    - **[Vision](#vision)** — vision and eye care.
    - **[Fitness](#fitness)** — general fitness and preventive physical health.
    - **[Nutrition](#nutrition)** — nutrition care from a nutritionist or dietitian.
    - **[Mental Health](#mental-health)** — care from a therapist, counselor, psychiatrist or treatment program.
    - **[Physical Therapy](#physical-therapy)** — physical therapy and rehabilitative care.
1. **[Money](#money)** — your personal finances — bookkeeping, banking, payment cards, investing, borrowing, insurance, financial advice and taxes.
    - **[Bookkeeping](#bookkeeping)** — budgeting, expense tracking, income, debts, IOUs and savings goals.
    - **[Banking & Payments](#banking--payments)** — a bank, credit union or payment service that holds your everyday money or moves it for you.
    - **[Investing](#investing)** — a firm that holds your investments so your money can grow toward goals like buying a home or retiring.
    - **[Lending & Credit](#lending--credit)** — a lender you borrow from — credit cards, personal loans and student loans.
        - **[Auto Loans](#auto-loans)** — a loan taken out to buy a vehicle.
        - **[Mortgages](#mortgages)** — a loan secured by a home — a purchase mortgage, a refinance or a home equity loan.
    - **[Payment Cards](#payment-cards)** — the debit and credit cards you and your household carry, gathered in one place.
    - **[Insurance](#insurance)** — an insurance policy that protects you and your family against financial loss, such as life, disability or umbrella insurance.
        - **[Auto Insurance](#auto-insurance)** — a vehicle insurance policy.
        - **[Home Insurance](#home-insurance)** — a homeowners, condo or renters insurance policy.
        - **[Health Insurance](#health-insurance)** — a medical, dental or vision insurance policy.
    - **[Advisory](#advisory)** — a person or firm who advises you on your money.
    - **[Taxes](#taxes)** — your tax returns and records.
1. **[Home & Belongings](#home--belongings)** — where you live and what you own — your homes, your vehicles, the firms that serve them, and your possessions.
    - **[Homes](#homes)** — a home, apartment or other dwelling you own or rent.
        - **[Home Providers](#home-providers)** — a firm that serves a home you own or rent.
    - **[Vehicles](#vehicles)** — a vehicle you own and maintain.
        - **[Vehicle Providers](#vehicle-providers)** — firms and shops that keep a vehicle on the road — roadside assistance, dealerships, accessory vendors and repair shops.
    - **[Things](#things)** — your personal possessions, and the cards and documents you carry.
1. **[Work](#work)** — your professional life — your roles, your employer and your working history.
    - **[Projects](#projects)** — your involvement in a specific project or initiative at work.
1. **[Education](#education)** — your educational history and ongoing learning.
1. **[IDs & Legal](#ids--legal)** — your official identity and legal affairs — government-issued documents and identifiers, benefits and civic matters, and your wills, contracts and lawyers.
    - **[Social Security Numbers](#social-security-numbers)** — a Social Security number issued by the federal Social Security Administration.
    - **[Passports](#passports)** — a passport issued by the Department of State.
    - **[Birth Certificates](#birth-certificates)** — a birth certificate issued by a state agency that issues and holds these records.
    - **[Driver's Licenses](#drivers-licenses)** — a driver's license issued by a state agency that issues and holds these records.
    - **[Marriage Licenses](#marriage-licenses)** — a marriage license, and the certificate it becomes once the marriage is solemnized and recorded, issued under state law.
    - **[Government](#government)** — your dealings with government agencies that no more specific category covers.
    - **[Legal](#legal)** — legal matters, contracts, agreements, trusts and wills, and the lawyers and law firms you work with.
1. **[Occasions](#occasions)** — taking part in, or your relationship to, a specific occasion or gathering.
    - **[Holidays](#holidays)** — a holiday celebrated or observed — New Year's, Christmas, Ramadan, Diwali, Hanukkah, Lunar New Year, Thanksgiving and the like.
    - **[Birthdays](#birthdays)** — a birthday celebration, your own or someone else's.
    - **[Anniversaries](#anniversaries)** — a wedding, relationship or other anniversary being marked.
    - **[Weddings](#weddings)** — a wedding you are part of or attending.
    - **[Funerals](#funerals)** — a funeral, memorial or wake you are part of or attending.
1. **[Travel](#travel)** — travel plans, trips and related information.
    - **[Travel Plans](#travel-plans)** — a person's running travel schedule — every trip they are planning or taking, in one place.
    - **[Trips](#trips)** — an individual trip being planned or taken.
    - **[Travel Providers](#travel-providers)** — travel providers you book with — airlines, hotels, rail and bus lines, car rental companies, cruise lines and travel agencies.
1. **[Interests](#interests)** — what you enjoy and what you are like — food, sports and entertainment, hobbies and topics, your personality and your life story.
    - **[Food](#food)** — food preferences, dietary restrictions, favorite restaurants, recipes and shopping lists, and the grocery and meal-delivery services you use.
    - **[Sports & Entertainment](#sports--entertainment)** — sports, watched or played, and entertainment — movies, plays, jazz clubs.
    - **[Hobbies & Topics](#hobbies--topics)** — a hobby, pastime or topic that interests or inspires you.
    - **[Personality](#personality)** — self-assessments of personality, temperament or social style — Myers-Briggs (MBTI), Big Five, DISC, Enneagram and the like.
    - **[Life Story](#life-story)** — your own story and inner life.
1. **[Companies](#companies)** — a catch-all for companies that provide you services or products and that no more specific category covers.
    - **[ID Verification](#id-verification)** — companies that verify who you are, or one fact about you such as your age, and issue you a credential attesting to it.

### Person

`podcat:Person` · Person

The root of one person's life, in a pod space rooted at it.

- **Holds:** A pod tagged with the bare top concept holds what concerns the person in general.

### Family & Household

`podcat:FamilyHousehold` · Person › Family & Household

The people and pets you count as family, the household you live in, and what it keeps together.

- **Holds:** A pod tagged Family & Household itself holds a matter of the whole household that no narrower category covers — chores, house rules, who does what — or your ancestry and family history: family trees, genealogy research, and ancestors whose connection to you is unconfirmed.
- **Not here:** the home itself, the firms that serve it and the things in it → [`podcat:HomeBelongings`](#home--belongings); a housemate who is neither a relative nor your partner → [`podcat:FriendsOthers`](#friends--others); the payment cards a household shares → [`podcat:PaymentCards`](#payment-cards); genealogy pursued as a hobby → [`podcat:HobbiesTopics`](#hobbies--topics); your own life story → [`podcat:LifeStory`](#life-story).
- **Rules:** [Family first](#family-first): a relative's pod carries only the relative categories, even when the relative is also a friend or a colleague. Relatives are never [Former](#ended--former): when a marriage ends, the former spouse's pod is retagged — Immediate Family removed, and Friends & Others or In-Laws / Step-Family added as fits — and the pod of a relative or pet who has died carries [`podcat:Deceased`](#deceased). A pet given away or rehomed is the exception, and its pod carries [`podcat:Former`](#former). An ancestor whose connection is confirmed may have a pod of their own under Extended Family, with [`podcat:Deceased`](#deceased).
- **Notes:** This area is the people and what they run together; [`podcat:HomeBelongings`](#home--belongings) is the place and the possessions. A search for Family & Household finds every relative's, pet's and caregiver's pod, and the household's emergency plan, passwords and legacy plans. `skos:broader` is topical, so placing Pets here says a pet is part of your family, not that it is a person.

### Immediate Family

`podcat:ImmediateFamily` · Person › Family & Household › Immediate Family

Your closest living relatives — parents, siblings, spouses or partners, and children.

- **Not here:** prenatal care → [`podcat:Medical`](#medical), in the expecting parent's space.
- **Rules:** A child on the way is tagged here before birth, in a pod space of their own like any child of yours.

### Extended Family

`podcat:ExtendedFamily` · Person › Family & Household › Extended Family

Relatives outside your immediate family — grandparents, aunts, uncles, cousins, nieces and nephews.

### In-Laws / Step-Family

`podcat:InLawsStepFamily` · Person › Family & Household › In-Laws / Step-Family

Relatives gained through marriage or legal guardianship — a spouse's parents and siblings, or children from a previous relationship.

### Pets

`podcat:Pets` · Person › Family & Household › Pets

A pet in your life, counted as part of your family.

- **Holds:** The pod about the pet itself, as a pod about a relative is about that person.
- **Rules:** [Whose life](#whose-life): everything about the pet's own life — its medical care, feeding, providers and records — is tagged from the [`podcat:Pet`](#pet) branch, in a pod space for that pet.

### Caregivers

`podcat:Caregivers` · Person › Family & Household › Caregivers

A person or service that cares for someone in your family.

- **Holds:** One pod per caregiver or provider — a babysitter, nanny or au pair; a daycare center or after-school program; or a home aide or companion who helps an aging parent with daily living.
- **Not here:** clinical care at home, such as home nursing → [`podcat:OtherMedicalProviders`](#other-medical-providers); a child's school → [`podcat:Education`](#education); a pet's sitter or walker → [`podcat:PetSitters`](#sitters--walkers).
- **Rules:** [Whose life](#whose-life): the pod sits in the pod space of the person being cared for. [Family first](#family-first): a relative who looks after a child is tagged from Family's relative categories alone. [Ended → Former](#ended--former): a caregiver who no longer works for you.

### Emergency

`podcat:Emergency` · Person › Family & Household › Emergency

What a household and the people who help it need in an emergency.

- **Holds:** One pod per household, shared with the people in it, or one per person living alone — whom to call and in what order; the household's plan: where to meet, how to leave, and where the water, gas and electric shutoffs are; and, for each person the plan covers, what responders need to know, such as allergies and medical history, which each member states for themselves.
- **Not here:** the medical records themselves → [`podcat:Medical`](#medical); the health care proxy agreement → [`podcat:Legal`](#legal); what those you leave behind will need when you die → [`podcat:LegacyPlans`](#legacy-plans).
- **Rules:** A person living alone keeps the pod in their own pod space.
- **Notes:** Much of it also lives in other pods — a doctor in [`podcat:PrimaryCarePhysicians`](#primary-care-physicians), a health care proxy in [`podcat:Legal`](#legal) — and the app offers to update every copy when the user changes one.

### Passwords

`podcat:Passwords` · Person › Family & Household › Passwords

The logins and access codes you and your household share, gathered in one place.

- **Holds:** One pod per household, shared with the people in it, or one per person — the logins for any company's online account, and the codes for doors, alarms, Wi-Fi networks and safes.
- **Not here:** the company itself, and its own record of your account → that company's pod, such as [`podcat:Companies`](#companies), [`podcat:BankingPayments`](#banking--payments), [`podcat:HomeProviders`](#home-providers), [`podcat:TravelProviders`](#travel-providers) or [`podcat:SportsEntertainment`](#sports--entertainment); payment cards → [`podcat:PaymentCards`](#payment-cards).
- **Notes:** A login often also lives in its company's pod; a member copies it here as their own claim, and the app offers to update every copy when the user changes one. A copy can also sit in a [`podcat:LegacyPlans`](#legacy-plans) pod, for those who will need it when you die.

### Legacy Plans

`podcat:LegacyPlans` · Person › Family & Household › Legacy Plans

Everything the people you leave behind will need when you die, gathered in one place.

- **Holds:** One pod per person, complete enough to be used, or printed, on its own — whom to notify, and who is in charge; the will, any trust, insurance policies and other important documents, each as a copy, where the original is kept, or both; your accounts, with their logins and what to do with each; the codes for phones, safes and doors; your funeral wishes; the care of dependents and pets; and letters to those you love.
- **Not here:** the funeral itself → [`podcat:Funerals`](#funerals); memoirs and written memories → [`podcat:LifeStory`](#life-story); what a household does in an emergency → [`podcat:Emergency`](#emergency); a hospice → [`podcat:OtherMedicalProviders`](#other-medical-providers).
- **Rules:** [Whose life](#whose-life): the pod sits in the pod space of the person whose plans they are, so an aging parent's sits in the parent's space. It never carries [`podcat:Deceased`](#deceased), which belongs on the pod about the person.
- **Notes:** Much of it also lives in other pods, and stays there — a will in [`podcat:Legal`](#legal), a policy in [`podcat:Insurance`](#insurance), an account in [`podcat:BankingPayments`](#banking--payments), a login in [`podcat:Passwords`](#passwords). A member copies it here as their own claim, and the app offers to update every copy when the user changes one. Every member of the pod can read all of it, logins included, and nobody else can, so it is shared before it is needed.

### Community

`podcat:Community` · Person › Community

The people and groups in your life outside your family.

- **Holds:** Friends, neighbors and acquaintances, colleagues whose working relationship with you is your own, and the clubs, charities, faith groups, support groups and other groups you belong to.
- **Not here:** relatives, and the household you live in → [`podcat:FamilyHousehold`](#family--household); your employer and your own working life → [`podcat:Work`](#work).

### Friends & Others

`podcat:FriendsOthers` · Person › Community › Friends & Others

People you know socially who are not family — friends, acquaintances, neighbors and other connections.

- **Holds:** One pod per person, a housemate who is neither a relative nor your partner included.
- **Not here:** anyone a more specific category covers — a bookkeeper you know → [`podcat:Advisory`](#advisory); your primary care physician → [`podcat:PrimaryCarePhysicians`](#primary-care-physicians); your children's babysitter → [`podcat:Caregivers`](#caregivers); a colleague → [`podcat:Colleagues`](#colleagues).
- **Rules:** A colleague who has become a friend carries both Friends & Others and Colleagues for as long as you work together, and keeps Friends & Others when the work ends: once a friend, always a friend. [Family first](#family-first): a relative is never tagged here, even when also a friend. A friend's relative you know through them is tagged here rather than as a relative, since they are the friend's family, not yours; the relationship between them is recorded in the pod's content.

### Colleagues

`podcat:Colleagues` · Person › Community › Colleagues

People whose working relationship with you is your own, spanning more than one organizational setting.

- **Holds:** One pod per person you have met at least once, online or in person, and had an exchange with, in more than one organizational setting — coworkers who have moved with you or on from you, people at a firm who have moved to another, people who work with several firms you deal with, and people you kept working with after the dealing that introduced you ended. You may also tag someone here sooner, when you expect the relationship to outlast the dealing.
- **Not here:** your employer itself → [`podcat:Work`](#work); someone you know only within one setting → a pod in the space you keep for it, tagged [`podcat:Employees`](#employees), [`podcat:Consultants`](#consultants), [`podcat:Candidates`](#candidates), [`podcat:Advisors`](#advisors), [`podcat:Directors`](#directors), [`podcat:Contacts`](#contacts), [`podcat:Analysts`](#analysts) or [`podcat:Journalists`](#journalists), or a name in a customer's, supplier's or partner's pod there; someone you have never met → beside the organization that captured them (see [`podcat:Contacts`](#contacts)).
- **Rules:** [Known through work](#known-through-work): someone known within one setting is tagged here only when you keep no space for that setting. A pod between you and a colleague is about your relationship and stays in your default space; a pod about their place in an organization's life may sit in that organization's space beside it. A colleague who is also a friend carries [`podcat:FriendsOthers`](#friends--others) as well; a friend you know through work within one setting has a pod in your default space tagged [`podcat:FriendsOthers`](#friends--others) alone. [Retag rather than mark](#ended--former): when you no longer work together the Colleagues tag is removed, since [`podcat:Former`](#former) would mark the whole pod, friendship included; a friend keeps Friends & Others. [Family first](#family-first): a relative you work with is tagged from the relative categories under [`podcat:FamilyHousehold`](#family--household) only.

### Groups

`podcat:Groups` · Person › Community › Groups

A catch-all for clubs, charities, faith groups, support groups and other groups no more specific category covers.

- **Holds:** One pod per group. A support group is a peer-led or mutual-help group or program, such as one for recovery from addiction, for grief, for living with an illness, or for the family and friends of someone affected.
- **Not here:** groups a more specific category covers, such as [`podcat:SportsEntertainment`](#sports--entertainment) or [`podcat:Food`](#food); care from a therapist, counselor, psychiatrist or treatment program → [`podcat:MentalHealth`](#mental-health).

### Health

`podcat:Health` · Person › Health

Your health across every kind of care, fitness, nutrition and mental health included.

- **Holds:** A pod tagged Health itself holds your physical characteristics — height, eye color, hair color.
- **Not here:** each kind of care → its narrower category; a health insurance policy → [`podcat:HealthInsurance`](#health-insurance).

### Health History

`podcat:HealthHistory` · Person › Health › Health History

Past and ongoing conditions, surgeries, injuries and allergies, across every kind of care.

- **Holds:** One pod per person — what any provider treating you may ask about, whichever kind of care it came from. A pod tagged with it gains a medical history form.
- **Not here:** the treatment a provider gives you, and your appointments with them → that provider's pod, such as [`podcat:PrimaryCarePhysicians`](#primary-care-physicians), [`podcat:Dental`](#dental) or [`podcat:PhysicalTherapy`](#physical-therapy); the summary those who look after you share → [`podcat:Medical`](#medical).

### Medical

`podcat:Medical` · Person › Health › Medical

Your medical care overall, as opposed to dental or vision care.

- **Holds:** One pod per person — your diagnoses and treatments, and the summary those who look after you share: your medications, allergies, history, primary care physician, insurance and preferred pharmacy, and your next appointment. A pod tagged with it gains a care summary and appointment form.
- **Not here:** your full history → [`podcat:HealthHistory`](#health-history); an insurance policy → [`podcat:HealthInsurance`](#health-insurance); a provider, and your appointments with them → [`podcat:PrimaryCarePhysicians`](#primary-care-physicians), [`podcat:Specialists`](#specialists) or [`podcat:OtherMedicalProviders`](#other-medical-providers); the summary of it that responders need → [`podcat:Emergency`](#emergency); what those you leave behind will need when you die → [`podcat:LegacyPlans`](#legacy-plans).

### Primary Care Physicians

`podcat:PrimaryCarePhysicians` · Person › Health › Medical › Primary Care Physicians

Your primary care doctor, the physician you see first for checkups, referrals and everyday health concerns.

- **Holds:** One pod per physician, with name, contact information, the provider they are associated with, and your appointments with them.
- **Not here:** a physician you see for one kind of condition → [`podcat:Specialists`](#specialists).

### Specialists

`podcat:Specialists` · Person › Health › Medical › Specialists

A medical specialist you see for one kind of condition.

- **Holds:** One pod per specialist — a cardiologist, dermatologist, allergist, endocrinologist or other physician — with name, contact information, specialty, the provider they are associated with, and your appointments with them.
- **Not here:** your primary care doctor → [`podcat:PrimaryCarePhysicians`](#primary-care-physicians).

### Other Medical Providers

`podcat:OtherMedicalProviders` · Person › Health › Medical › Other Medical Providers

A clinic, hospital, pharmacy or other medical provider that is not one of your physicians.

- **Holds:** One pod per provider — a clinic, a hospital, an urgent care center, a pharmacy that fills your prescriptions, a home nursing service, or a hospice — with its contact information and your appointments there.
- **Not here:** individual physicians → [`podcat:PrimaryCarePhysicians`](#primary-care-physicians) and [`podcat:Specialists`](#specialists); non-medical care at home, such as a home aide → [`podcat:Caregivers`](#caregivers).

### Dental

`podcat:Dental` · Person › Health › Dental

Dental care.

- **Holds:** One pod per dentist or practice — their contact information, your treatments, and your appointments.
- **Not here:** your health history → [`podcat:HealthHistory`](#health-history); an insurance policy → [`podcat:HealthInsurance`](#health-insurance).

### Vision

`podcat:Vision` · Person › Health › Vision

Vision and eye care.

- **Holds:** One pod per eye doctor or practice — their contact information, your prescriptions and treatments, and your appointments.
- **Not here:** your health history → [`podcat:HealthHistory`](#health-history); an insurance policy → [`podcat:HealthInsurance`](#health-insurance).

### Fitness

`podcat:Fitness` · Person › Health › Fitness

General fitness and preventive physical health.

- **Holds:** One pod per gym, trainer, coach or class — memberships, training plans and other non-clinical well-being information.

### Nutrition

`podcat:Nutrition` · Person › Health › Nutrition

Nutrition care from a nutritionist or dietitian.

- **Holds:** One pod per nutritionist or dietitian — their contact information, your consultations, diet plans and dietary conditions.
- **Not here:** your food preferences and recipes → [`podcat:Food`](#food).

### Mental Health

`podcat:MentalHealth` · Person › Health › Mental Health

Care from a therapist, counselor, psychiatrist or treatment program.

- **Holds:** One pod per therapist, counselor, psychiatrist, practice or treatment program — their contact information, your history and treatment, and your appointments.
- **Not here:** mental health coverage that is part of a medical plan → [`podcat:HealthInsurance`](#health-insurance); peer-led support groups → [`podcat:Groups`](#groups).

### Physical Therapy

`podcat:PhysicalTherapy` · Person › Health › Physical Therapy

Physical therapy and rehabilitative care.

- **Holds:** One pod per therapist or practice — their contact information, your injuries, treatments and rehabilitation plans, and your appointments.

### Money

`podcat:Money` · Person › Money

Your personal finances — bookkeeping, banking, payment cards, investing, borrowing, insurance, financial advice and taxes.

### Bookkeeping

`podcat:Bookkeeping` · Person › Money › Bookkeeping

Budgeting, expense tracking, income, debts, IOUs and savings goals.

### Banking & Payments

`podcat:BankingPayments` · Person › Money › Banking & Payments

A bank, credit union or payment service that holds your everyday money or moves it for you.

- **Holds:** One pod per firm — checking and savings accounts, debit cards, and the payment and money-transfer services you use to pay for things or send money to family and friends.
- **Not here:** a credit card → [`podcat:LendingCredit`](#lending--credit); the cards you and your household carry, gathered in one place → [`podcat:PaymentCards`](#payment-cards); the logins you and your household share, gathered in one place → [`podcat:Passwords`](#passwords).
- **Notes:** The bank's own record of a debit card stays here; a copy of it can sit in a [`podcat:PaymentCards`](#payment-cards) pod. Its online account stays here too; a copy of its login can sit in a [`podcat:Passwords`](#passwords) pod. A copy of the account and its login can also sit in a [`podcat:LegacyPlans`](#legacy-plans) pod.

### Investing

`podcat:Investing` · Person › Money › Investing

A firm that holds your investments so your money can grow toward goals like buying a home or retiring.

- **Holds:** One pod per firm — brokerage and retirement accounts and the stocks, bonds and funds in them, including an account that an app manages for you.
- **Not here:** a person who advises you on what to invest in → [`podcat:Advisory`](#advisory).

### Lending & Credit

`podcat:LendingCredit` · Person › Money › Lending & Credit

A lender you borrow from — credit cards, personal loans and student loans.

- **Holds:** One pod per lender, however many cards or loans you hold with it.
- **Not here:** a home loan → [`podcat:Mortgages`](#mortgages), and a vehicle loan → [`podcat:AutoLoans`](#auto-loans), one pod per loan; a debit card → [`podcat:BankingPayments`](#banking--payments); the cards you and your household carry, gathered in one place → [`podcat:PaymentCards`](#payment-cards).
- **Notes:** The lender's own record of a credit card stays here; a copy of it can sit in a [`podcat:PaymentCards`](#payment-cards) pod.

### Auto Loans

`podcat:AutoLoans` · Person › Money › Lending & Credit › Auto Loans

A loan taken out to buy a vehicle.

- **Holds:** One pod per loan — the lender, the lien, the payment schedule and the payoff.
- **Not here:** each vehicle and its title and lien paperwork → [`podcat:Vehicles`](#vehicles).

### Mortgages

`podcat:Mortgages` · Person › Money › Lending & Credit › Mortgages

A loan secured by a home — a purchase mortgage, a refinance or a home equity loan.

- **Holds:** One pod per loan — the lender, the payment schedule, escrow and the payoff.
- **Not here:** each home itself → [`podcat:Homes`](#homes).

### Payment Cards

`podcat:PaymentCards` · Person › Money › Payment Cards

The debit and credit cards you and your household carry, gathered in one place.

- **Holds:** One pod per household, shared with the people in it, or one per person — each card's holder, issuer, number, expiration date and CVV, whatever bank or lender issued it.
- **Not here:** the bank that issued a debit card, and its accounts → [`podcat:BankingPayments`](#banking--payments); the lender that issued a credit card → [`podcat:LendingCredit`](#lending--credit); the plastic card as a thing you own, and where it is kept → [`podcat:Things`](#things); the logins you and your household share → [`podcat:Passwords`](#passwords).
- **Notes:** A card's details often also live in its issuer's pod, claimed by the issuer; a member copies them here as their own claim, and the app offers to update every copy when the user changes one.

### Insurance

`podcat:Insurance` · Person › Money › Insurance

An insurance policy that protects you and your family against financial loss, such as life, disability or umbrella insurance.

- **Holds:** One pod per policy — its insurer, coverage and claims.
- **Not here:** a vehicle policy → [`podcat:AutoInsurance`](#auto-insurance); a homeowners or renters policy → [`podcat:HomeInsurance`](#home-insurance); health coverage → [`podcat:HealthInsurance`](#health-insurance); a pet's coverage → [`podcat:PetInsurance`](#pet-insurance), in that pet's own space.
- **Notes:** The policy stays here; a copy of it can sit in a [`podcat:LegacyPlans`](#legacy-plans) pod.

### Auto Insurance

`podcat:AutoInsurance` · Person › Money › Insurance › Auto Insurance

A vehicle insurance policy.

- **Holds:** One pod per policy — its coverage, claims and proof of insurance.
- **Not here:** each vehicle it insures → [`podcat:Vehicles`](#vehicles).
- **Rules:** A policy bundling vehicle and home coverage also carries [`podcat:HomeInsurance`](#home-insurance).

### Home Insurance

`podcat:HomeInsurance` · Person › Money › Insurance › Home Insurance

A homeowners, condo or renters insurance policy.

- **Holds:** One pod per policy — its coverage, claims and proof of insurance.
- **Not here:** each home it insures → [`podcat:Homes`](#homes).
- **Rules:** A policy bundling home and vehicle coverage also carries [`podcat:AutoInsurance`](#auto-insurance).

### Health Insurance

`podcat:HealthInsurance` · Person › Money › Insurance › Health Insurance

A medical, dental or vision insurance policy.

- **Holds:** One pod per policy — its insurer, coverage and claims, whichever kinds of care it covers, mental health care included.
- **Not here:** the providers it pays for → their own pods beneath [`podcat:Health`](#health); a pet's coverage → [`podcat:PetInsurance`](#pet-insurance), in that pet's own space.

### Advisory

`podcat:Advisory` · Person › Money › Advisory

A person or firm who advises you on your money.

- **Holds:** One pod per advisor — a financial planner who helps you plan for retirement, budgeting and taxes; an estate planner who helps you write a will and decide what passes to your children; and an accountant or bookkeeper who tracks your income and expenses or prepares your taxes.
- **Not here:** the will or trust itself → [`podcat:Legal`](#legal); your returns → [`podcat:Taxes`](#taxes).
- **Notes:** The advisor stays here; whom to call can be copied into a [`podcat:LegacyPlans`](#legacy-plans) pod.

### Taxes

`podcat:Taxes` · Person › Money › Taxes

Your tax returns and records.

- **Holds:** One pod per tax year — income tax returns, W-2s and 1099s, estimated payments, property tax, and correspondence with tax authorities.
- **Not here:** the accountant or tax preparer who prepares them → [`podcat:Advisory`](#advisory); your other dealings with government agencies → [`podcat:Government`](#government).

### Home & Belongings

`podcat:HomeBelongings` · Person › Home & Belongings

Where you live and what you own — your homes, your vehicles, the firms that serve them, and your possessions.

- **Not here:** the people you live with, and what the household keeps together → [`podcat:FamilyHousehold`](#family--household); a home's loan → [`podcat:Mortgages`](#mortgages); its insurance → [`podcat:HomeInsurance`](#home-insurance); a vehicle's loan → [`podcat:AutoLoans`](#auto-loans); its insurance → [`podcat:AutoInsurance`](#auto-insurance).

### Homes

`podcat:Homes` · Person › Home & Belongings › Homes

A home, apartment or other dwelling you own or rent.

- **Holds:** The residence itself, its address and dates, leases and deeds, the renovations and improvements made to it, and its maintenance and repair history and upkeep schedule — air filter sizes and replacement dates, furnace and water heater service, gutter cleaning, smoke detector batteries.
- **Not here:** the landlords, utilities and other firms that serve it → [`podcat:HomeProviders`](#home-providers); an appliance's own receipt, manual and warranty → [`podcat:Things`](#things).
- **Rules:** [Ended → Former](#ended--former): a home you have left.

### Home Providers

`podcat:HomeProviders` · Person › Home & Belongings › Homes › Home Providers

A firm that serves a home you own or rent.

- **Holds:** One pod per firm, however many homes it serves, including the account held for each — landlords, property managers and rental companies; real estate brokers; electricity, gas, heating oil and propane suppliers; water and sewer; trash, recycling and sanitation; homeowners associations; and the people and firms who maintain it — contractors, plumbers and electricians, cleaners, lawn care and snow removal, pest control, and home warranty companies.
- **Not here:** the home's own maintenance and repair history, whoever did the work → [`podcat:Homes`](#homes); homeowners or renters insurance → [`podcat:HomeInsurance`](#home-insurance); a mortgage → [`podcat:Mortgages`](#mortgages); the logins you and your household share, gathered in one place → [`podcat:Passwords`](#passwords).
- **Notes:** The account held with a firm stays here; a copy of its login can sit in a [`podcat:Passwords`](#passwords) pod.

### Vehicles

`podcat:Vehicles` · Person › Home & Belongings › Vehicles

A vehicle you own and maintain.

- **Holds:** One pod per vehicle — its registration, title, and maintenance and repair history. Its paperwork — title and lien applications, odometer disclosure, purchase agreement, arbitration agreement, insurance acknowledgment, powertrain warranty and service agreement — is kept as the pod's attachments or as files in its graphs.
- **Not here:** the firms and shops that service it → [`podcat:VehicleProviders`](#vehicle-providers); its financing → [`podcat:AutoLoans`](#auto-loans); its insurance → [`podcat:AutoInsurance`](#auto-insurance).

### Vehicle Providers

`podcat:VehicleProviders` · Person › Home & Belongings › Vehicles › Vehicle Providers

Firms and shops that keep a vehicle on the road — roadside assistance, dealerships, accessory vendors and repair shops.

- **Not here:** vehicle insurance → [`podcat:AutoInsurance`](#auto-insurance).

### Things

`podcat:Things` · Person › Home & Belongings › Things

Your personal possessions, and the cards and documents you carry.

- **Holds:** Valuables, electronics, appliances, furniture, collections, and the cards and documents you carry, with their receipts, manuals and warranties.
- **Not here:** the home itself, and the upkeep of its built-in systems → [`podcat:Homes`](#homes); cars and other vehicles → [`podcat:Vehicles`](#vehicles); a home warranty company that covers a home's systems → [`podcat:HomeProviders`](#home-providers); a payment card's number, expiration date and CVV → [`podcat:PaymentCards`](#payment-cards).

### Work

`podcat:Work` · Person › Work

Your professional life — your roles, your employer and your working history.

- **Holds:** Employment history, resume/CV and professional bios, job level, job function and industry. Your employer itself is a pod tagged Work in your default space.
- **Not here:** an organization's own life, as you keep it → a pod space rooted at [`podcat:Organization`](#organization); the people you work with → [`podcat:Colleagues`](#colleagues), or an organization's space ([Known through work](#known-through-work)); personal biographies → [`podcat:LifeStory`](#life-story).

### Projects

`podcat:Projects` · Person › Work › Projects

Your involvement in a specific project or initiative at work.

- **Not here:** a renovation of your home → [`podcat:Homes`](#homes).

### Education

`podcat:Education` · Person › Education

Your educational history and ongoing learning.

- **Holds:** Schools, degrees, certifications, transcripts, enrolled courses, and conferences attended for professional development or life-long learning; for a child, one pod per school or program, covering school, tutoring and lessons.
- **Not here:** daycare and after-school care → [`podcat:Caregivers`](#caregivers); a team or league → [`podcat:SportsEntertainment`](#sports--entertainment).
- **Rules:** [Whose life](#whose-life): a child's schooling goes in that child's pod space.

### IDs & Legal

`podcat:IDsLegal` · Person › IDs & Legal

Your official identity and legal affairs — government-issued documents and identifiers, benefits and civic matters, and your wills, contracts and lawyers.

- **Not here:** companies that verify who you are and issue you a credential → [`podcat:IdVerification`](#id-verification).
- **Rules:** [Ended → Former](#ended--former): a document surrendered or replaced before it expires carries [`podcat:Former`](#former); one that has simply expired needs nothing, since its own expiry date says so.

### Social Security Numbers

`podcat:SSNs` · Person › IDs & Legal › Social Security Numbers

A Social Security number issued by the federal Social Security Administration.

### Passports

`podcat:Passports` · Person › IDs & Legal › Passports

A passport issued by the Department of State.

### Birth Certificates

`podcat:BirthCertificates` · Person › IDs & Legal › Birth Certificates

A birth certificate issued by a state agency that issues and holds these records.

### Driver's Licenses

`podcat:DriversLicenses` · Person › IDs & Legal › Driver's Licenses

A driver's license issued by a state agency that issues and holds these records.

### Marriage Licenses

`podcat:MarriageLicenses` · Person › IDs & Legal › Marriage Licenses

A marriage license, and the certificate it becomes once the marriage is solemnized and recorded, issued under state law.

### Government

`podcat:Government` · Person › IDs & Legal › Government

Your dealings with government agencies that no more specific category covers.

- **Holds:** One pod per program or matter — benefits such as Social Security and Medicare, voter registration, jury duty, resident, parking and building permits, local courts, and town services.
- **Not here:** the documents themselves → [`podcat:SSNs`](#social-security-numbers), [`podcat:Passports`](#passports), [`podcat:BirthCertificates`](#birth-certificates), [`podcat:DriversLicenses`](#drivers-licenses) and [`podcat:MarriageLicenses`](#marriage-licenses); tax returns and property tax → [`podcat:Taxes`](#taxes).

### Legal

`podcat:Legal` · Person › IDs & Legal › Legal

Legal matters, contracts, agreements, trusts and wills, and the lawyers and law firms you work with.

- **Holds:** Includes durable power of attorney and health care proxy agreements.
- **Not here:** the household's emergency plan → [`podcat:Emergency`](#emergency).
- **Notes:** A will, trust or power of attorney stays here; a copy of it, or a note of where the original is kept, can sit in a [`podcat:LegacyPlans`](#legacy-plans) pod.

### Occasions

`podcat:Occasions` · Person › Occasions

Taking part in, or your relationship to, a specific occasion or gathering.

- **Not here:** sporting events, concerts and the like → [`podcat:SportsEntertainment`](#sports--entertainment); events put on by clubs, faith groups and other groups → [`podcat:Groups`](#groups).

### Holidays

`podcat:Holidays` · Person › Occasions › Holidays

A holiday celebrated or observed — New Year's, Christmas, Ramadan, Diwali, Hanukkah, Lunar New Year, Thanksgiving and the like.

- **Holds:** One pod per holiday, named for it.

### Birthdays

`podcat:Birthdays` · Person › Occasions › Birthdays

A birthday celebration, your own or someone else's.

### Anniversaries

`podcat:Anniversaries` · Person › Occasions › Anniversaries

A wedding, relationship or other anniversary being marked.

### Weddings

`podcat:Weddings` · Person › Occasions › Weddings

A wedding you are part of or attending.

### Funerals

`podcat:Funerals` · Person › Occasions › Funerals

A funeral, memorial or wake you are part of or attending.

- **Not here:** the wishes someone leaves for their own funeral → [`podcat:LegacyPlans`](#legacy-plans).

### Travel

`podcat:Travel` · Person › Travel

Travel plans, trips and related information.

- **Holds:** General travel information that no narrower category covers — packing lists, travel checklists, the eSIM service you use abroad.

### Travel Plans

`podcat:TravelPlans` · Person › Travel › Travel Plans

A person's running travel schedule — every trip they are planning or taking, in one place.

- **Holds:** One pod per person, listing every trip they are planning or taking, whatever its size: each trip that has a pod of its own, by reference, and each leg or stay of any other trip — a flight, a train, a drive, a hotel stay — with its times, places, provider and confirmation code. Shared with whoever should know where the traveler will be, such as a partner, even on trips they do not take together.
- **Not here:** a trip planned with the people taking it, or big enough to plan, book and document on its own → [`podcat:Trips`](#trips), which the plans list by reference; the airlines, hotels and rail lines you book with, and your loyalty accounts there → [`podcat:TravelProviders`](#travel-providers); a passport → [`podcat:Passports`](#passports); the cards you pay with → [`podcat:PaymentCards`](#payment-cards).
- **Rules:** [Whose life](#whose-life): the pod sits in the pod space of the person whose travel it is. People who travel together each keep their own Travel Plans pod, and each lists the trip's one shared pod.
- **Notes:** The plans link to a passport, a card or a trip rather than copying it, so sharing them with a partner shares the schedule and nothing more.

### Trips

`podcat:Trips` · Person › Travel › Trips

An individual trip being planned or taken.

- **Holds:** Its own itinerary, dates and destination-specific details.
- **Not here:** a person's running schedule across all their trips → [`podcat:TravelPlans`](#travel-plans); the airlines, hotels and rail lines you book with, and your loyalty accounts there → [`podcat:TravelProviders`](#travel-providers); general travel information → [`podcat:Travel`](#travel).
- **Notes:** Each traveler's [`podcat:TravelPlans`](#travel-plans) pod lists the trip by reference; its legs, bookings and documents stay here.

### Travel Providers

`podcat:TravelProviders` · Person › Travel › Travel Providers

Travel providers you book with — airlines, hotels, rail and bus lines, car rental companies, cruise lines and travel agencies.

- **Holds:** Including the loyalty program accounts and preferences held with each.
- **Not here:** the logins you and your household share, gathered in one place → [`podcat:Passwords`](#passwords); a booking for one trip → that trip's own pod, [`podcat:Trips`](#trips), or the traveler's [`podcat:TravelPlans`](#travel-plans).
- **Notes:** The account held with a firm stays here; a copy of its login can sit in a [`podcat:Passwords`](#passwords) pod.

### Interests

`podcat:Interests` · Person › Interests

What you enjoy and what you are like — food, sports and entertainment, hobbies and topics, your personality and your life story.

### Food

`podcat:Food` · Person › Interests › Food

Food preferences, dietary restrictions, favorite restaurants, recipes and shopping lists, and the grocery and meal-delivery services you use.

- **Not here:** a nutritionist or dietitian → [`podcat:Nutrition`](#nutrition).

### Sports & Entertainment

`podcat:SportsEntertainment` · Person › Interests › Sports & Entertainment

Sports, watched or played, and entertainment — movies, plays, jazz clubs.

- **Holds:** Favorite teams and groups, venues, streaming services and ticketing; a team, league or club you or your child play in, and a carpool to a child's games or practices.
- **Not here:** lessons and coaching → [`podcat:Education`](#education); other interests → [`podcat:HobbiesTopics`](#hobbies--topics); the logins you and your household share, gathered in one place → [`podcat:Passwords`](#passwords).
- **Rules:** [Whose life](#whose-life): a team, league or club goes in the player's pod space.
- **Notes:** A streaming or ticketing account stays here; a copy of its login can sit in a [`podcat:Passwords`](#passwords) pod.

### Hobbies & Topics

`podcat:HobbiesTopics` · Person › Interests › Hobbies & Topics

A hobby, pastime or topic that interests or inspires you.

- **Holds:** One pod per hobby or topic — drawing, painting, dancing, music, gaming, religion — and the articles, web links, documents and images you collect about it.
- **Not here:** sports and entertainment → [`podcat:SportsEntertainment`](#sports--entertainment); lessons → [`podcat:Education`](#education); formal memberships tied to a hobby or interest → [`podcat:Groups`](#groups).

### Personality

`podcat:Personality` · Person › Interests › Personality

Self-assessments of personality, temperament or social style — Myers-Briggs (MBTI), Big Five, DISC, Enneagram and the like.

- **Not here:** journals and reflections → [`podcat:LifeStory`](#life-story).

### Life Story

`podcat:LifeStory` · Person › Interests › Life Story

Your own story and inner life.

- **Holds:** Journals and diaries, including a log of what you did each day, week, month or year, which some people keep as a calendar; an autobiography or life timeline, memoirs and written memories, personal reflections such as values, resolutions and gratitude, and biographies of you written for personal rather than professional use.
- **Not here:** your resume/CV and professional bios → [`podcat:Work`](#work); personality self-assessments → [`podcat:Personality`](#personality); the favorites and interests themselves, including those from your childhood → [`podcat:SportsEntertainment`](#sports--entertainment) and [`podcat:HobbiesTopics`](#hobbies--topics); letters to be read when you die → [`podcat:LegacyPlans`](#legacy-plans).

### Companies

`podcat:Companies` · Person › Companies

A catch-all for companies that provide you services or products and that no more specific category covers.

- **Holds:** One pod per company, including the online account or subscription you hold with it — an email or cloud storage account, a mobile phone plan, a software subscription.
- **Not here:** firms a more specific category covers, such as [`podcat:Money`](#money), [`podcat:Health`](#health) or [`podcat:Food`](#food); landlords, utilities and contractors → [`podcat:HomeProviders`](#home-providers); travel firms → [`podcat:TravelProviders`](#travel-providers); shops that service a vehicle → [`podcat:VehicleProviders`](#vehicle-providers); streaming services → [`podcat:SportsEntertainment`](#sports--entertainment); grocery and meal-delivery services → [`podcat:Food`](#food); the logins you and your household share, gathered in one place → [`podcat:Passwords`](#passwords).
- **Notes:** The account held with a firm stays here; a copy of its login can sit in a [`podcat:Passwords`](#passwords) pod.

### ID Verification

`podcat:IdVerification` · Person › Companies › ID Verification

Companies that verify who you are, or one fact about you such as your age, and issue you a credential attesting to it.

- **Holds:** Age-verification providers, identity-proofing services and other credential issuers. The pod holds the credentials a provider issued you, as files, alongside that provider as an `s:WebsiteService` member.

## Organizational Categories

`podcat:Organization` categories organize the information about one organization's life, in a pod space rooted at `podcat:Organization` — one space per organization the user keeps, such as an employer or a firm the employer works with (see [Placing Pods in Spaces](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#placing-pods-in-spaces)). That life includes the user's own role within it: the user appears in the organization's space as one of its people, tagged Employees (or Direct Reports or Managers) like anyone else who works there, and a pod tagged with the bare top concept holds the organization's own profile. A pod about the organization itself, in the user's own space, is tagged from the Person branch instead — Work, Groups or Companies.

1. **[Customers](#customers)** — the organization's customers.
1. **[Sales & Marketing](#sales--marketing)** — sales and marketing activities, campaigns and related organizations.
    - **[Prospects & Opportunities](#prospects--opportunities)** — a firm the organization hopes to sell to, or a specific deal it is pursuing.
    - **[Contacts](#contacts)** — the people the organization's sales and marketing reach — leads, people met at events and trade shows, inbound inquiries and mailing-list subscribers.
    - **[Analysts](#analysts)** — the industry analysts the organization briefs, and the firms they work for.
    - **[Journalists](#journalists)** — the journalists and media outlets that cover the organization.
    - **[Market Research](#market-research)** — the organization's research into its markets, customers and competitors.
1. **[Products & Services](#products--services)** — a specific product or service the organization offers.
    - **[Research](#research)** — research behind the organization's products or services.
    - **[Development](#development)** — development of the organization's products or services.
1. **[Partners](#partners)** — firms the organization works with as peers rather than buys from.
1. **[Employees](#employees)** — the organization's employees.
    - **[Direct Reports](#direct-reports)** — employees who report directly to a specific manager or role within the organization.
    - **[Managers](#managers)** — the manager or managers a specific employee or role reports to within the organization.
    - **[Candidates](#candidates)** — job applicants and recruits — résumés, interview notes and offers.
1. **[Consultants](#consultants)** — consultants the organization engages.
1. **[Advisors](#advisors)** — individuals who advise the organization in a non-employee capacity.
1. **[Directors](#directors)** — members of the organization's Board of Directors.
1. **[KB](#kb)** — the organization's knowledge bases — internal documentation, how-tos, policies and reference material.
1. **[Projects (org)](#projects-org)** — the organization's time-bound efforts, in any function.
1. **[Programs](#programs)** — the organization's continuing initiatives, with an ongoing purpose and no planned end.
1. **[Meetings](#meetings)** — face-to-face or online meetings, internal or with clients and customers.
1. **[Events](#events)** — external events people travel to, or larger-scale gatherings — conferences, webinars, town halls and the like.
    - **[Conferences](#conferences)** — a conference or professional gathering.
1. **[Suppliers](#suppliers)** — companies that supply goods or services to the organization, including its landlords and utilities.
1. **[Legal (org)](#legal-org)** — the organization's contracts and agreements, intellectual property such as patents and trademarks, and disputes and litigation.
    - **[Law Firms](#law-firms)** — the law firms and individual lawyers the organization engages as outside counsel.
1. **[Government (org)](#government-org)** — the organization's dealings with government — business registrations, licenses and permits, and regulatory filings.
1. **[Finances](#finances)** — corporate finance — banking, investors, fundraising, lending, insurance, financial advice and taxes.
    - **[Banking & Payments (org)](#banking--payments-org)** — firms that help the organization store, access, move and invest its cash.
    - **[Investors](#investors)** — the parties that invest in the organization.
    - **[Fundraising](#fundraising)** — the organization's efforts to raise money.
    - **[Lending & Credit (org)](#lending--credit-org)** — banks and specialized companies that lend for specific purposes, and card issuers that give employees a card for travel and related expenses.
    - **[Insurance (org)](#insurance-org)** — firms that protect the organization from risks.
    - **[Advisory (org)](#advisory-org)** — financial planners, outsourced CFO consultants, accountants, bookkeepers and tax preparers.
    - **[Taxes (org)](#taxes-org)** — the organization's tax filings and records.

### Organization

`podcat:Organization` · Organization

The root of one organization's life, in a pod space rooted at it.

- **Holds:** A pod tagged with the bare top concept holds the organization's own profile.
- **Not here:** a pod about the organization itself, in your own space → [`podcat:Work`](#work), [`podcat:Groups`](#groups) or [`podcat:Companies`](#companies).

### Customers

`podcat:Customers` · Organization › Customers

The organization's customers.

- **Holds:** One pod per customer, holding what the customer is.
- **Not here:** those not yet customers → [`podcat:ProspectsOpportunities`](#prospects--opportunities).
- **Rules:** [Firm pod](#firm-pod). [Ended → Former](#ended--former): a customer the organization has lost.
- **Notes:** Can be renamed, e.g. to "Clients".

### Sales & Marketing

`podcat:SalesMarketing` · Organization › Sales & Marketing

Sales and marketing activities, campaigns and related organizations.

- **Not here:** the individual people sales and marketing reach → [`podcat:Contacts`](#contacts); the firms it hopes to sell to and the deals it pursues → [`podcat:ProspectsOpportunities`](#prospects--opportunities); the industry analysts it briefs → [`podcat:Analysts`](#analysts); the press that covers it → [`podcat:Journalists`](#journalists); its studies of its markets, customers and competitors → [`podcat:MarketResearch`](#market-research).

### Prospects & Opportunities

`podcat:ProspectsOpportunities` · Organization › Sales & Marketing › Prospects & Opportunities

A firm the organization hopes to sell to, or a specific deal it is pursuing.

- **Holds:** One pod per prospect or opportunity.
- **Rules:** [Retag rather than mark](#ended--former): once a prospect becomes a customer, its pod is retagged [`podcat:Customers`](#customers); a prospect or opportunity lost without a sale carries [`podcat:Former`](#former). [Firm pod](#firm-pod): an opportunity with a firm that already has a pod in the organization's space, such as a customer expanding its account, goes in that firm's pod space.
- **Notes:** Can be renamed, e.g. to "Client prospects & opportunities".

### Contacts

`podcat:Contacts` · Organization › Sales & Marketing › Contacts

The people the organization's sales and marketing reach — leads, people met at events and trade shows, inbound inquiries and mailing-list subscribers.

- **Holds:** One pod per person.
- **Not here:** someone who works for a firm the organization keeps a pod for → named in that firm's pod ([`podcat:ProspectsOpportunities`](#prospects--opportunities), [`podcat:Customers`](#customers), [`podcat:Suppliers`](#suppliers), [`podcat:Partners`](#partners), [`podcat:Analysts`](#analysts), [`podcat:Journalists`](#journalists)); someone who works for the organization itself → [`podcat:Employees`](#employees); industry analysts → [`podcat:Analysts`](#analysts); journalists → [`podcat:Journalists`](#journalists).
- **Rules:** [Firm pod](#firm-pod): someone at such a firm whom you have met and had an exchange with has a pod of their own in that firm's pod space, tagged with what they are to it, usually [`podcat:Employees`](#employees). [Known through work](#known-through-work): this stays the person's pod once you have met them; only when the working relationship comes to span another organizational setting do they also get a pod tagged [`podcat:Colleagues`](#colleagues) in your default space.

### Analysts

`podcat:Analysts` · Organization › Sales & Marketing › Analysts

The industry analysts the organization briefs, and the firms they work for.

- **Holds:** One pod per analyst or analyst firm — research and advisory firms such as Gartner, Forrester and IDC, and independent analysts — with their coverage areas, briefings, reports, and rankings that mention the organization.
- **Not here:** market research the organization buys from an analyst firm → [`podcat:MarketResearch`](#market-research); journalists → [`podcat:Journalists`](#journalists); the people sales and marketing reach → [`podcat:Contacts`](#contacts).
- **Rules:** [Firm pod](#firm-pod), its analysts tagged [`podcat:Employees`](#employees) in the firm's space. An analyst firm is tagged here rather than [`podcat:Suppliers`](#suppliers), even when the organization pays for its research or advice. [Ended → Former](#ended--former): an analyst the organization no longer works with.

### Journalists

`podcat:Journalists` · Organization › Sales & Marketing › Journalists

The journalists and media outlets that cover the organization.

- **Holds:** One pod per journalist or outlet — reporters, editors, freelance writers, podcasters and newsletter writers, and the publications, broadcasters and other outlets they work for — with their beats, briefings, interviews, embargoes and the coverage they publish. A meeting with the press is kept in the journalist's or outlet's pod.
- **Not here:** a press conference or other press event the organization holds → [`podcat:Events`](#events); industry analysts → [`podcat:Analysts`](#analysts); influencers and the other people sales and marketing reach → [`podcat:Contacts`](#contacts).
- **Rules:** [Firm pod](#firm-pod), an outlet's journalists tagged [`podcat:Employees`](#employees) in its space. [Ended → Former](#ended--former): a journalist the organization no longer works with.

### Market Research

`podcat:MarketResearch` · Organization › Sales & Marketing › Market Research

The organization's research into its markets, customers and competitors.

- **Holds:** One pod per study or report — market sizing, customer surveys and interviews, focus groups, competitive analyses, and research reports the organization buys.
- **Not here:** a research firm hired to carry out a study → [`podcat:Suppliers`](#suppliers); an industry analyst firm, and the reports it publishes that mention or rank the organization → [`podcat:Analysts`](#analysts); research behind the organization's own products or services → [`podcat:Research`](#research).

### Products & Services

`podcat:ProductsServices` · Organization › Products & Services

A specific product or service the organization offers.

- **Not here:** work in progress toward one → [`podcat:Research`](#research) or [`podcat:Development`](#development).

### Research

`podcat:Research` · Organization › Products & Services › Research

Research behind the organization's products or services.

- **Not here:** research into the organization's markets, customers and competitors → [`podcat:MarketResearch`](#market-research).
- **Notes:** Most relevant to product companies, though a services firm may research its own service offerings.

### Development

`podcat:Development` · Organization › Products & Services › Development

Development of the organization's products or services.

- **Notes:** Most relevant to product companies, though a services firm may develop specific service offerings.

### Partners

`podcat:Partners` · Organization › Partners

Firms the organization works with as peers rather than buys from.

- **Holds:** Resellers and channel partners, technology and integration partners, co-marketing partners, and joint ventures.
- **Not here:** firms that sell to the organization → [`podcat:Suppliers`](#suppliers).
- **Rules:** [Firm pod](#firm-pod).

### Employees

`podcat:Employees` · Organization › Employees

The organization's employees.

- **Holds:** One pod per person — role, start date, contact information and employment records.
- **Not here:** the employees you report to or who report to you → [`podcat:Managers`](#managers) and [`podcat:DirectReports`](#direct-reports); the people the organization may hire → [`podcat:Candidates`](#candidates).
- **Rules:** [Ended → Former](#ended--former): a former employee.

### Direct Reports

`podcat:DirectReports` · Organization › Employees › Direct Reports

Employees who report directly to a specific manager or role within the organization.

- **Rules:** [Retag rather than mark](#ended--former): when the reporting line changes the tag is removed; [`podcat:Former`](#former) is added only when the person leaves the organization, since it marks the whole pod.

### Managers

`podcat:Managers` · Organization › Employees › Managers

The manager or managers a specific employee or role reports to within the organization.

- **Rules:** [Retag rather than mark](#ended--former): when the reporting line changes the tag is removed; [`podcat:Former`](#former) is added only when the person leaves the organization, since it marks the whole pod.

### Candidates

`podcat:Candidates` · Organization › Employees › Candidates

Job applicants and recruits — résumés, interview notes and offers.

- **Rules:** [Retag rather than mark](#ended--former): a candidate who is hired is retagged Employees; one who is not hired or withdraws carries [`podcat:Former`](#former).

### Consultants

`podcat:Consultants` · Organization › Consultants

Consultants the organization engages.

- **Holds:** One pod per person or firm.
- **Not here:** outsourced financial and accounting help → [`podcat:Advisory(org)`](#advisory-org).
- **Rules:** [Ended → Former](#ended--former): a past engagement.

### Advisors

`podcat:Advisors` · Organization › Advisors

Individuals who advise the organization in a non-employee capacity.

- **Not here:** financial advisory firms → [`podcat:Advisory(org)`](#advisory-org).

### Directors

`podcat:Directors` · Organization › Directors

Members of the organization's Board of Directors.

### KB

`podcat:KB` · Organization › KB

The organization's knowledge bases — internal documentation, how-tos, policies and reference material.

### Projects (org)

`podcat:Projects(org)` · Organization › Projects (org)

The organization's time-bound efforts, in any function.

- **Holds:** One pod per project — work with a defined goal or deliverable, a team, and a planned end date, in R&D, manufacturing, sales, marketing, operations or HR.
- **Not here:** continuing initiatives with no planned end → [`podcat:Programs`](#programs); work toward a specific product or service → [`podcat:Research`](#research) and [`podcat:Development`](#development).
- **Rules:** [Firm pod](#firm-pod): in a pod space for a firm the organization works with, its projects for or with that firm are tagged here, since they are part of the firm's account.

### Programs

`podcat:Programs` · Organization › Programs

The organization's continuing initiatives, with an ongoing purpose and no planned end.

- **Holds:** One pod per program — a mentoring or internship program, a safety or compliance program, a sustainability initiative, a community outreach program or a partner program — with its owner, goals, budget and recurring activities.
- **Not here:** a time-bound effort with a defined goal and end date → [`podcat:Projects(org)`](#projects-org); a program often spawns projects, each a pod of its own.

### Meetings

`podcat:Meetings` · Organization › Meetings

Face-to-face or online meetings, internal or with clients and customers.

- **Not here:** external, travel-to or larger-scale gatherings → [`podcat:Events`](#events).

### Events

`podcat:Events` · Organization › Events

External events people travel to, or larger-scale gatherings — conferences, webinars, town halls and the like.

- **Not here:** ordinary internal or client and customer meetings → [`podcat:Meetings`](#meetings).

### Conferences

`podcat:Conferences` · Organization › Events › Conferences

A conference or professional gathering.

### Suppliers

`podcat:Suppliers` · Organization › Suppliers

Companies that supply goods or services to the organization, including its landlords and utilities.

- **Not here:** law firms and lawyers → [`podcat:LawFirms`](#law-firms); analyst firms → [`podcat:Analysts`](#analysts), even when the organization pays them; firms it works with as peers → [`podcat:Partners`](#partners); its banks, investors, insurers and financial advisors → [`podcat:Finances`](#finances).
- **Rules:** [Firm pod](#firm-pod).

### Legal (org)

`podcat:Legal(org)` · Organization › Legal (org)

The organization's contracts and agreements, intellectual property such as patents and trademarks, and disputes and litigation.

- **Not here:** the outside counsel who handle them → [`podcat:LawFirms`](#law-firms).

### Law Firms

`podcat:LawFirms` · Organization › Legal (org) › Law Firms

The law firms and individual lawyers the organization engages as outside counsel.

- **Holds:** One pod per firm or lawyer — engagement letters, contacts, billing rates and invoices.
- **Not here:** the contracts, patents and disputes they work on → each a pod of its own under [`podcat:Legal(org)`](#legal-org).
- **Rules:** [Firm pod](#firm-pod); law firms and lawyers are tagged here rather than [`podcat:Suppliers`](#suppliers). [Ended → Former](#ended--former): a firm or lawyer the organization no longer uses.

### Government (org)

`podcat:Government(org)` · Organization › Government (org)

The organization's dealings with government — business registrations, licenses and permits, and regulatory filings.

- **Not here:** tax filings → [`podcat:Taxes(org)`](#taxes-org).

### Finances

`podcat:Finances` · Organization › Finances

Corporate finance — banking, investors, fundraising, lending, insurance, financial advice and taxes.

### Banking & Payments (org)

`podcat:BankingPayments(org)` · Organization › Finances › Banking & Payments (org)

Firms that help the organization store, access, move and invest its cash.

- **Holds:** Retail banks and credit unions, which provide checking accounts, savings accounts and debit cards; payment processors such as Visa, Mastercard or PayPal; and brokerage firms such as Charles Schwab and mutual fund companies such as Vanguard or Fidelity, which invest the organization's cash.

### Investors

`podcat:Investors` · Organization › Finances › Investors

The parties that invest in the organization.

- **Holds:** One pod per investor — venture capital and private equity firms, angel investors, and, for a nonprofit, its major donors and grant-making foundations — each with its contacts, terms and holdings.
- **Not here:** each round or campaign in which the organization raises money → [`podcat:Fundraising`](#fundraising).

### Fundraising

`podcat:Fundraising` · Organization › Finances › Fundraising

The organization's efforts to raise money.

- **Holds:** One pod per effort — an equity or debt round, a donor or capital campaign, a grant application, or a crowdfunding drive — each with its target, timeline, pitch materials, prospects and commitments.
- **Not here:** the parties who invest, each with a pod of its own → [`podcat:Investors`](#investors); a loan from a bank → [`podcat:LendingCredit(org)`](#lending--credit-org).

### Lending & Credit (org)

`podcat:LendingCredit(org)` · Organization › Finances › Lending & Credit (org)

Banks and specialized companies that lend for specific purposes, and card issuers that give employees a card for travel and related expenses.

### Insurance (org)

`podcat:Insurance(org)` · Organization › Finances › Insurance (org)

Firms that protect the organization from risks.

### Advisory (org)

`podcat:Advisory(org)` · Organization › Finances › Advisory (org)

Financial planners, outsourced CFO consultants, accountants, bookkeepers and tax preparers.

- **Not here:** consultants and advisors outside finance → [`podcat:Consultants`](#consultants) and [`podcat:Advisors`](#advisors); the filings themselves → [`podcat:Taxes(org)`](#taxes-org).

### Taxes (org)

`podcat:Taxes(org)` · Organization › Finances › Taxes (org)

The organization's tax filings and records.

- **Holds:** One pod per filing period — income, payroll and sales tax returns, and correspondence with tax authorities.
- **Not here:** the accountants who prepare them → [`podcat:Advisory(org)`](#advisory-org).

## Pet Categories

`podcat:Pet` categories organize the information about one pet's life, in a pod space rooted at `podcat:Pet` — one space per pet. That life is the pet's alone: its health, care, providers, records, belongings and travel, and a pod tagged with the bare top concept holds the pet's own profile. A pod about the pet itself, in the user's own space, is tagged `podcat:Pets` from the Person branch instead.

1. **[Pet Health](#pet-health)** — a pet's health — its medical care and the insurance that pays for it.
    - **[Pet Medical](#pet-medical)** — a pet's medical care.
        - **[Veterinarians](#veterinarians)** — veterinary practices and providers a pet sees for care.
        - **[Vet Visits](#vet-visits)** — appointments with a veterinarian, and the record of each visit — reason, findings and follow-up.
        - **[Medications](#medications)** — medicines a pet takes, with dosage, schedule and refill details.
        - **[Vaccinations](#vaccinations)** — a pet's vaccination history and certificates, such as a rabies certificate, and when each booster is due.
        - **[Devices](#devices)** — medical devices and supplies used in a pet's care — syringes, nebulizers, injection solutions.
    - **[Pet Insurance](#pet-insurance)** — a pet health insurance policy.
1. **[Care & Feeding](#care--feeding)** — day-to-day instructions for someone else to take care of a pet, summarized in one place.
    - **[Diet](#diet)** — what a pet eats — food brands and where to buy them, portions, feeding schedule, treats and dietary restrictions.
    - **[Grooming](#grooming)** — grooming routines — bathing, brushing, nail trimming and dental care.
    - **[Exercise](#exercise)** — walks, play and other exercise a pet needs, and when.
1. **[Care Providers](#care-providers)** — people and businesses who look after a pet, other than for medical care.
    - **[Sitters & Walkers](#sitters--walkers)** — pet sitters and dog walkers.
    - **[Boarding](#boarding)** — kennels and other boarding facilities that keep a pet while its owner is away.
    - **[Groomers](#groomers)** — groomers and grooming salons.
    - **[Trainers](#trainers)** — trainers and behaviorists, and the classes a pet attends.
1. **[Records](#records)** — official and identifying records about a pet.
    - **[Registrations](#registrations)** — a pet's license or registration with a city or county, and its license tag.
    - **[Microchips](#microchips)** — a pet's microchip number and the registry it is enrolled with.
    - **[Adoption & Pedigree](#adoption--pedigree)** — where a pet came from — adoption papers, breeder, purchase records and pedigree.
1. **[Pet Things](#pet-things)** — a pet's belongings and supplies — crate, carrier, bed, collar and toys.
1. **[Pet Travel](#pet-travel)** — traveling with a pet — pet passport, health certificates for travel, and airline or hotel pet rules.

### Pet

`podcat:Pet` · Pet

The root of one pet's life, in a pod space rooted at it.

- **Holds:** A pod tagged with the bare top concept holds the pet's own profile.
- **Not here:** the pod about the pet itself, in your own space → [`podcat:Pets`](#pets).

### Pet Health

`podcat:PetHealth` · Pet › Pet Health

A pet's health — its medical care and the insurance that pays for it.

### Pet Medical

`podcat:PetMedical` · Pet › Pet Health › Pet Medical

A pet's medical care.

- **Holds:** Veterinarians, prescriptions, medications and dosing instructions, devices, diagnoses and treatments. A pod tagged with it gains a medical history form, for the pet's allergies and conditions.

### Veterinarians

`podcat:PetVeterinarians` · Pet › Pet Health › Pet Medical › Veterinarians

Veterinary practices and providers a pet sees for care.

- **Not here:** the visits made with them → [`podcat:PetVetVisits`](#vet-visits); those who look after a pet other than for medical care → [`podcat:PetCareProviders`](#care-providers).

### Vet Visits

`podcat:PetVetVisits` · Pet › Pet Health › Pet Medical › Vet Visits

Appointments with a veterinarian, and the record of each visit — reason, findings and follow-up.

- **Not here:** the practices themselves → [`podcat:PetVeterinarians`](#veterinarians).

### Medications

`podcat:PetMedications` · Pet › Pet Health › Pet Medical › Medications

Medicines a pet takes, with dosage, schedule and refill details.

- **Holds:** A pod tagged with it gains a medication record form.
- **Rules:** [Ended → Former](#ended--former): a medicine the pet has stopped taking carries [`podcat:Former`](#former); a course that ran to its planned end needs nothing, since its own dates say so.

### Vaccinations

`podcat:PetVaccinations` · Pet › Pet Health › Pet Medical › Vaccinations

A pet's vaccination history and certificates, such as a rabies certificate, and when each booster is due.

### Devices

`podcat:PetDevices` · Pet › Pet Health › Pet Medical › Devices

Medical devices and supplies used in a pet's care — syringes, nebulizers, injection solutions.

- **Not here:** everyday belongings and supplies → [`podcat:PetThings`](#pet-things).

### Pet Insurance

`podcat:PetInsurance` · Pet › Pet Health › Pet Insurance

A pet health insurance policy.

- **Holds:** One pod per policy — its coverage and claims.
- **Rules:** [Whose life](#whose-life): a policy covering several pets sits in one of their spaces, chosen by the user.

### Care & Feeding

`podcat:PetCareAndFeeding` · Pet › Care & Feeding

Day-to-day instructions for someone else to take care of a pet, summarized in one place.

- **Holds:** Feeding, sleeping and other routine care.
- **Not here:** each in detail → [`podcat:PetDiet`](#diet), [`podcat:PetGrooming`](#grooming) and [`podcat:PetExercise`](#exercise).

### Diet

`podcat:PetDiet` · Pet › Care & Feeding › Diet

What a pet eats — food brands and where to buy them, portions, feeding schedule, treats and dietary restrictions.

### Grooming

`podcat:PetGrooming` · Pet › Care & Feeding › Grooming

Grooming routines — bathing, brushing, nail trimming and dental care.

- **Not here:** the people who do it → [`podcat:PetGroomers`](#groomers).

### Exercise

`podcat:PetExercise` · Pet › Care & Feeding › Exercise

Walks, play and other exercise a pet needs, and when.

### Care Providers

`podcat:PetCareProviders` · Pet › Care Providers

People and businesses who look after a pet, other than for medical care.

- **Not here:** veterinary care → [`podcat:PetVeterinarians`](#veterinarians).

### Sitters & Walkers

`podcat:PetSitters` · Pet › Care Providers › Sitters & Walkers

Pet sitters and dog walkers.

- **Not here:** the people who care for the people in your family → [`podcat:Caregivers`](#caregivers).

### Boarding

`podcat:PetBoarding` · Pet › Care Providers › Boarding

Kennels and other boarding facilities that keep a pet while its owner is away.

- **Not here:** traveling with a pet → [`podcat:PetTravel`](#pet-travel).

### Groomers

`podcat:PetGroomers` · Pet › Care Providers › Groomers

Groomers and grooming salons.

- **Not here:** the routine itself → [`podcat:PetGrooming`](#grooming).

### Trainers

`podcat:PetTrainers` · Pet › Care Providers › Trainers

Trainers and behaviorists, and the classes a pet attends.

### Records

`podcat:PetRecords` · Pet › Records

Official and identifying records about a pet.

### Registrations

`podcat:PetRegistrations` · Pet › Records › Registrations

A pet's license or registration with a city or county, and its license tag.

- **Rules:** [Ended → Former](#ended--former): a license surrendered or transferred before it expires carries [`podcat:Former`](#former); one that has simply expired needs nothing, since its own expiry date says so.

### Microchips

`podcat:PetMicrochips` · Pet › Records › Microchips

A pet's microchip number and the registry it is enrolled with.

### Adoption & Pedigree

`podcat:PetOrigin` · Pet › Records › Adoption & Pedigree

Where a pet came from — adoption papers, breeder, purchase records and pedigree.

### Pet Things

`podcat:PetThings` · Pet › Pet Things

A pet's belongings and supplies — crate, carrier, bed, collar and toys.

- **Not here:** medical devices and supplies → [`podcat:PetDevices`](#devices).

### Pet Travel

`podcat:PetTravel` · Pet › Pet Travel

Traveling with a pet — pet passport, health certificates for travel, and airline or hotel pet rules.

- **Not here:** the vaccination certificates travel requires → [`podcat:PetVaccinations`](#vaccinations); where a pet stays when it does not travel → [`podcat:PetBoarding`](#boarding).

## Qualifier Categories

A **qualifier** is a category that sits under no other concept and applies to a pod whatever else it is tagged with. Some distinctions cut across the whole taxonomy rather than through one branch of it: anything a user keeps a pod about can stop being current, and any person or pet in their life can die. Giving each category its own narrower concept for that would mint one identical concept, with one identical empty template, beneath every category that needs it. A qualifier is the one concept instead. Every qualifier is a `skos:Concept` in `podcat:PodCategoryScheme` with no `skos:broader`, and a member of the `podcat:Qualifiers` collection (a `skos:Collection`), which is what marks it as one.

1. **[Former](#former)** — a pod about a relationship or a standing thing that has ended.
1. **[Deceased](#deceased)** — a pod about a person or pet who has died.

### Former

`podcat:Former` · Former

A pod about a relationship or a standing thing that has ended.

- **Holds:** A home you have moved out of, an employer or employee you no longer work with, a customer or supplier the organization has lost, a provider you no longer use.
- **Not here:** a pod whose own dates already make it past — a finished project, a meeting, an event, a tax year — which needs no qualifier; a death → [`podcat:Deceased`](#deceased).
- **Rules:** It qualifies the pod's other category tags, and the pod keeps them: a former home is still tagged Homes, so a search for Homes finds it, and a search for Former finds every former pod. Former describes the whole pod; a pod cannot be former in one respect and current in another. See [Ended → Former](#ended--former) for when it is used.

### Deceased

`podcat:Deceased` · Deceased

A pod about a person or pet who has died.

- **Holds:** The pod about the one who died — a relative, a friend, a pet — not every pod about their life, and never a pod about yourself.
- **Rules:** It qualifies the pod's other category tags, and the pod keeps them: a parent who has died is still tagged Immediate Family, so a search for Family & Household finds the pod and a search for Deceased finds every such pod. A pod carries Deceased or [`podcat:Former`](#former), never both; an organization that has closed is Former.
