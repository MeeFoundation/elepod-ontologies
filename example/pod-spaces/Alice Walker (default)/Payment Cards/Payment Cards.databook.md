---
id: http://www.example.org/elepod/pods/pod-69
title: "Payment Cards"
type: pod-databook
version: 1.0.0
created: 2026-12-23
description: >
  Pod DataBook for the "Payment Cards" pod (category tag: podcat:PaymentCards), in Alice's default pod space: the debit and credit cards the Walker household carries, gathered in one place. Alice created the pod and shared it with Dave, so it is a two-member pod with member entries about :Self and :Dave, and one form tool whose topic is the household's card list (:Walker_Payment_Cards), to which each member contributes one graph.
pod:
  categoryTag:
    - "podcat:PaymentCards"
  creator: ":Self"
  owner: ":Self"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-153"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-154"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-52"
      type: "form"
      formTopic: ":Walker_Payment_Cards"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-155"
          claimant: ":Self"
          shape:
            - "bankingshapes:PaymentCardListShape"
            - "bankingshapes:DebitCardShape"
            - "bankingshapes:CreditCardShape"
        - id: "http://www.example.org/elepod/graphs/graph-156"
          claimant: ":Dave"
          shape:
            - "bankingshapes:PaymentCardListShape"
            - "bankingshapes:CreditCardShape"
---

## Graphs

<a id="graph-153"></a>
### Graph 153

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:PaymentCards` template's `pod:memberShape`. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: payment-cards-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-153#graph -->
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

<a id="graph-154"></a>
### Graph 154

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app once Alice shared the pod with him. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: payment-cards-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-154#graph -->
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

<a id="graph-155"></a>
### Graph 155

#### Overview

This graph is Alice's part of the household's card list. The list, `:Walker_Payment_Cards`, is the form tool's topic, so it is named here and in Dave's graph about it, and the app shows the two graphs merged as one list. Alice adds two cards she holds. Validated by `PaymentCardListShape`, with each card checked by `DebitCardShape` or `CreditCardShape` (`other/shacl/banking-shacl.ttl`). Alice is the claimant.

Her VISA debit card is a copy. Citibank claims it in its own record about her in the *Citibank* pod (graph 76), and Alice copied it here: the same card, `:Alice_Debit_Card`, whose card number, CVV and expiration date are each a designator node carrying `prov:wasDerivedFrom` naming graph 76, where Citibank claimed them (README's Graphs section). The copy is Alice's own claim here. It was made with a warning: Dave is a member of this pod but not of the *Citibank* pod, so the app told Alice that the copy would show him the card's details, and she went ahead (elepod-app's app-behavior.md, Copying Content Between Pods). The issuer is Alice's own addition, a `mention:OrganizationMention` she confirmed as `:Citibank`.

Her Chase Sapphire credit card exists only in this pod. Alice keeps no pod for Chase, so she typed its details here, and its issuer is a name-only mention she has not confirmed.

#### Graph

```turtle
<!-- databook:id: payment-cards-alice-cards-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-155#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix o: <http://mee.foundation/ontologies/organization#> .
@prefix banking: <http://mee.foundation/ontologies/banking#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Walker_Payment_Cards rdf:type owl:NamedIndividual ,
               banking:PaymentCardList .
:Self rdf:type owl:NamedIndividual ,
               persona:Person .
:Citibank rdf:type owl:NamedIndividual ,
               o:Organization .

:Walker_Payment_Cards
    banking:includesCard :Alice_Debit_Card , :Alice_Chase_Card .

:Self cco:ent00000073 :Alice_Debit_Card , :Alice_Chase_Card .  # has payment card

# Copied from Citibank's record (graph 76): each designator node records its origin.
:Alice_Debit_Card rdf:type owl:NamedIndividual ,
                           banking:DebitCard ,
                           cco:ent00000051 ;  # Debit Card
    rdfs:label "Citi debit card"@en ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Card Number (PAN)
        rdf:type cco:ent00000052 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "4111-1111-1111-1111" ;
        prov:wasDerivedFrom <http://www.example.org/elepod/graphs/graph-76>  # where Citibank claimed it
    ] ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → CVV
        rdf:type cco:ent00000053 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "123" ;
        prov:wasDerivedFrom <http://www.example.org/elepod/graphs/graph-76>
    ] ;
    cco:ent00000070 [  # has expiration date → Calendar Date Identifier
        rdf:type cco:ont00001340 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "12/28" ;
        prov:wasDerivedFrom <http://www.example.org/elepod/graphs/graph-76>
    ] ;
    banking:issuedBy [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "Citibank" ;
        mention:organization :Citibank  # confirmed by Alice
    ] .

# Exists only in this pod.
:Alice_Chase_Card rdf:type owl:NamedIndividual ,
                           banking:CreditCard ;
    rdfs:label "Chase Sapphire"@en ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Card Number (PAN)
        rdf:type cco:ent00000052 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "4147-2020-3030-4040"
    ] ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → CVV
        rdf:type cco:ent00000053 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "456"
    ] ;
    cco:ent00000070 [  # has expiration date → Calendar Date Identifier
        rdf:type cco:ont00001340 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "03/29"
    ] ;
    banking:issuedBy [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "Chase"
    ] .
```

<a id="graph-156"></a>
### Graph 156

#### Overview

This graph is Dave's part of the household's card list: a Mastercard credit card from his credit union, which he added from his own instance of the app. It exists only in this pod, so nothing in it is copied, and its issuer is a name-only mention. Dave is the claimant, and his card sits beside Alice's two in the merged list both of them see.

#### Graph

```turtle
<!-- databook:id: payment-cards-dave-cards-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-156#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix banking: <http://mee.foundation/ontologies/banking#> .
@prefix mention: <http://mee.foundation/ontologies/mention#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

:Walker_Payment_Cards rdf:type owl:NamedIndividual ,
               banking:PaymentCardList .
:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Walker_Payment_Cards
    banking:includesCard :Dave_Credit_Card .

:Dave cco:ent00000073 :Dave_Credit_Card .  # has payment card

:Dave_Credit_Card rdf:type owl:NamedIndividual ,
                           banking:CreditCard ;
    rdfs:label "Sierra Central Mastercard"@en ;
    <https://w3id.org/cco-domains/cco/ont00001879> [  # designated by → Card Number (PAN)
        rdf:type cco:ent00000052 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "5500-0000-0000-0004"
    ] ;
    cco:ent00000070 [  # has expiration date → Calendar Date Identifier
        rdf:type cco:ont00001340 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "07/30"
    ] ;
    banking:issuedBy [
        rdf:type mention:OrganizationMention ;
        mention:nameAsWritten "Sierra Central Credit Union"
    ] .
```
