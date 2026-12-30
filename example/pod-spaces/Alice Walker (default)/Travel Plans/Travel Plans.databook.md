---
id: http://www.example.org/elepod/pods/pod-71
title: "Travel Plans"
type: pod-databook
version: 1.0.0
created: 2026-12-26
description: >
  Pod DataBook for the "Travel Plans" pod (category tag: podcat:TravelPlans), in Alice's default pod space: Alice's running travel schedule, every trip she is planning or taking in one place. Alice created the pod and shared it with Dave so that he knows where she will be, including on trips he does not take with her, so it is a two-member pod with member entries about :Self and :Dave, and one form tool whose topic is Alice's travel plans (:Alice_Travel_Plans), to which Alice alone contributes a graph. Dave's own travel plans are a pod in his own instance.
pod:
  categoryTag:
    - "podcat:TravelPlans"
  creator: ":Self"
  owner: ":Self"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-161"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-162"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-54"
      type: "form"
      formTopic: ":Alice_Travel_Plans"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-163"
          claimant: ":Self"
          shape:
            - "itineraryshapes:TravelPlansShape"
            - "itineraryshapes:TravelSegmentShape"
---

## Graphs

<a id="graph-161"></a>
### Graph 161

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:TravelPlans` template's `pod:memberShape`. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: travel-plans-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-161#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Self rdf:type owl:NamedIndividual ,
               persona:Person .

:Self <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Alice"  # has text value
] .
```

<a id="graph-162"></a>
### Graph 162

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app once Alice shared the pod with him. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: travel-plans-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-162#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .

:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Dave <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → GivenName
    rdf:type cco:ent00000002 ;  # GivenName
    <https://w3id.org/cco-domains/cco/ont00001765> "Dave"  # has text value
] .
```

<a id="graph-163"></a>
### Graph 163

#### Overview

This graph is Alice's travel plans, `:Alice_Travel_Plans`, the form tool's topic, typed `itineraries:TravelPlans` and naming Alice as its traveler. Validated by `TravelPlansShape`, with each leg or stay checked by `TravelSegmentShape` (`other/shacl/itineraries-shacl.ttl`). Alice is the claimant.

The plans list two trips, one in each of the two ways. A three-day work trip to Boston for Acme in February 2027, which Alice takes alone, has no pod of its own, so its three segments are listed here: a JetBlue flight out, three nights at a Hilton, and the flight home. Each provider is a name-only mention, since Alice keeps no pod about JetBlue, and her *Hilton* pod holds her Hilton Honors account rather than the hotel company as an organization. The Kyoto trip in late March, which she takes with Dave, has its own pod, so the plans name `:Kyoto_Trip_2027` by `itineraries:includesTrip` and nothing more: its dates and bookings are claimed in that pod, and only its bare type is re-asserted here.

Nothing is copied into the plans from another pod. Alice's passport and the card she travels with are linked from the pod's note rather than written here, so sharing the plans with Dave shared the schedule and nothing more.

#### Graph

```turtle
<!-- databook:id: travel-plans-alice-plans-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-163#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix itineraries: <http://mee.foundation/ontologies/itineraries#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Alice_Travel_Plans rdf:type owl:NamedIndividual ,
               itineraries:TravelPlans .
:Self rdf:type owl:NamedIndividual ,
               persona:Person .
:Kyoto_Trip_2027 rdf:type owl:NamedIndividual ,
               itineraries:Itinerary .

:Alice_Travel_Plans
    itineraries:traveler :Self ;
    itineraries:includesTrip :Kyoto_Trip_2027 ;
    itineraries:includesSegment :Alice_Boston_Flight_Out , :Alice_Boston_Hotel , :Alice_Boston_Flight_Home .

# The Acme work trip to Boston, which has no pod of its own.
:Alice_Boston_Flight_Out rdf:type owl:NamedIndividual ,
               itineraries:TravelSegment ;
    itineraries:segmentKind "flight" ;
    itineraries:startsAt "2027-02-08T07:15:00-08:00"^^xsd:dateTime ;
    itineraries:endsAt "2027-02-08T15:52:00-05:00"^^xsd:dateTime ;
    itineraries:origin "SMF" ;
    itineraries:destination "BOS" ;
    itineraries:provider [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "JetBlue"
    ] ;
    itineraries:serviceNumber "B6 488" ;
    itineraries:confirmationCode "QKZT4M" .

:Alice_Boston_Hotel rdf:type owl:NamedIndividual ,
               itineraries:TravelSegment ;
    itineraries:segmentKind "lodging" ;
    itineraries:startsAt "2027-02-08T16:00:00-05:00"^^xsd:dateTime ;
    itineraries:endsAt "2027-02-11T11:00:00-05:00"^^xsd:dateTime ;
    itineraries:destination "Hilton Boston Back Bay, 40 Dalton St, Boston, MA" ;
    itineraries:provider [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "Hilton"
    ] ;
    itineraries:confirmationCode "3184402917" .

:Alice_Boston_Flight_Home rdf:type owl:NamedIndividual ,
               itineraries:TravelSegment ;
    itineraries:segmentKind "flight" ;
    itineraries:startsAt "2027-02-11T17:30:00-05:00"^^xsd:dateTime ;
    itineraries:endsAt "2027-02-11T21:05:00-08:00"^^xsd:dateTime ;
    itineraries:origin "BOS" ;
    itineraries:destination "SMF" ;
    itineraries:provider [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "JetBlue"
    ] ;
    itineraries:serviceNumber "B6 489" ;
    itineraries:confirmationCode "QKZT4M" .
```
