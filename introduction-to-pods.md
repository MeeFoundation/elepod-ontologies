# Introduction to Pods

Elepod is a free, open-source app for **private collaboration** under development at The Mee Foundation. People and the organizations they deal with share personal information in private spaces that belong to their members. Everything shared passes directly between the members, each keeping their own copy, with no corporation in the middle to read or control it. Elepod calls these spaces **pods**. This document explains in plain language what a pod is. The data model behind it is described in the [Elepod Ontologies README](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#pod-ontology).

Two words are used here in particular senses. Something **secret** is never shared with anyone else. Something **private** is shared, but only within a pod: each member who receives it may keep and use it as their own, and never passes it to anyone who did not receive it. The [README](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md) gives both definitions in full.

## What a Pod Is

A pod is a private, secure space for information that can stay with the user alone or be shared with other users and services (e.g. a pod backup service or an organization's service provider). It is the atomic unit of information that the app manages for the user, held entirely inside the app, and a user's pods form a flat set. Some pods serve a relationship, like the one with a doctor or a bank. Others serve a shared context, like a family or an event being organized. A few are just for the user, holding what they will share with the rest. A shared pod enables its members to share context, communicate, and collaborate toward a common goal.

<p align="center"><img src="images/pod-ontology/pod-dimensions.png" alt="Pod dimensions"></p>

- **Goal** is the point: what the members want to achieve together, for example looking after a friend's pet.
- **Members** are the small group of people involved, plus any services they invite — such as a backup service, or the service through which an organization takes part.
- **Shared context** is what members share so they can achieve that goal: a note they all edit, structured data in forms, files and attachments, their contact information and so on.
- **Tools** are how they coordinate, for example a group chat or a calendar.

Organizing is the structure that makes it work, with one small pod per goal or relationship, each holding only what it needs.

## What a Pod Has

A pod has:

- **Note** — a jointly writable rich-text document that may link to other pods and to the pod's own structured content. The note is a **tool**, and the one tool every pod has (see [Tools](#tools) below).
- **Meta note** — the member's own personal note about the pod, written in the same editor as the note but visible only to them. It never reaches another member.
- **Members** — information about the members. Usually just contact information, although some pods will add richness.
- **Attachments** (📎) — an optional set of files that every member receives, like the attachments of an email. They are simply shared: no member vouches for them (see [Files and Attachments](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#files-and-attachments)). Some common file types (images, video, PDFs, Markdown) will show previews whereas others (Excel spreadsheets, Word documents, etc.) might not.
- **Files** (📎) — an optional set of files that a particular member stands behind, such as an image of their own driver's license. The same preview rules apply.
- **Tags** — optional labels for finding the pod again later: any number of category tags drawn from the app's taxonomy, and any number of free-text user tags. Tags are how pods are gathered, and every tag is the tagging member's own; see [Tags](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#tags) in the README.

A pod has a **name**. Sometimes this name is just a copy of the name of one of its categories, but usually the user gives the pod a name of their own choosing. The user may also leave it unnamed, in which case the app assigns `Untitled-N`, the lowest number not already used among their own pods. A name need not be unique: a pod is always resolved by its stable id, never by its name.

## Tools

A pod also has **tools**. A tool adds a capability to a pod, and every member of the pod has the same ones. The note is the one tool every pod has. The others are optional:

- **Chat** — a single chat stream shared with all members. A pod has at most one.
- **Form** — editable data structured according to one or more pre-defined **form shapes**, each a set of fields; see [Form Shapes](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#form-shapes) for the full list. For example, a form about a pet might include species: dog, breed: Labradoodle and weight: 26 pounds, and one about a credit card would have fields like name, card number, expiration date and CVV code.
- **Calendar** — dated entries, such as a weekly match. Its data format is not yet defined.
- **Canvas** — a drawing surface. Its data format is not yet defined.
- **Map** — a map on which members can share their live positions during set windows of time.

A pod gains the tools that the templates of its category tags declare, and any member may add more at any time. See [Tools](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#tools) in the README for the details.

## Categories and Tags

The app contains a pre-defined, non-user-editable taxonomy of **categories** with three branches. One is focused on helping organize the information in a person's personal life (Family & Household, Home & Belongings, Work, etc.), one on an organization's (Customers, Employees, etc.), and one on a pet's (Health, Care & Feeding, Records, etc.). Every category has a *template pod*, which may contain some starter content (or may be empty) and/or may define the fields that a pod of this category might contain.

A pod may carry **category tags** — each a category from the app's taxonomy that says what kind of thing the pod is about (e.g. "Immediate Family", "Pets", "Things"). It may carry several, all from the one branch its pod space uses, and a pod with none is of the Custom (user-defined) category. Each category comes with a pre-defined template pod that supplies its starter content, and may include one or more pre-defined form types.

## Pod Spaces

A pod sits in a **pod space**: the life it belongs to. Category tags say *what kind* of thing a pod is about, but not *whose*: a person's things and their mother's things are both Things. Pods about the user's own life — their relationships to other parties included — sit in their default space. To keep pods about someone else's life — a parent, a child, an employer, a pet — the user creates a space for that person, organization or pet, and the whole Person, Organization or Pet branch of the taxonomy is available inside it. See [Pod Spaces](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#pod-spaces) and [Placing Pods in Spaces](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#placing-pods-in-spaces) in the README.

## Owners and Sharing

A pod has a **creator**, which is the identity of the user who created it. This creator is automatically considered to be a pod **owner**. Any owner can promote another person who is a member to owner, or demote another owner. A pod owner has an elevated set of permissions for managing pod contents.

A pod can be **shared**. Any person who is a member of a pod can invite people, or services — a pod backup service, or the Elepod-compatible service of an organization — to join the pod. If they accept the invitation, they gain access to the pod. Pods are dynamic, not static: any change made to a pod's shared contents by any member is visible to all members, except a backup service, which holds only an encrypted copy (see [Service Ontology](https://github.com/MeeFoundation/elepod-ontologies/blob/main/README.md#service-ontology)). Pods are self-contained. How a user organizes their pods — the pod space each sits in, their tags, and the persistent views built from them — is personal to that user and not shared: when a pod is shared, the sender's category tags travel with the invitation only as suggestions the recipient may adopt or ignore, and nothing about the sender's pod space travels at all. Two users' organization will be similar to the extent that both draw on the app's built-in taxonomy of categories.

## Links Between Pods

Pods can be **linked**. Pods have globally unique identifiers (see [Pod Id](https://github.com/MeeFoundation/elepod-ontologies/blob/main/pod-databook.md#id)). This allows the note of a "source" pod to include a link to a "target" pod. The user can follow a link in a source pod if they also have access to the target pod. A note can also link to structured content inside its own pod — one of its tools, files, or attachments — and since that content travels with the note, every member can follow such a link.
