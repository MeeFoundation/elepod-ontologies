---
id: http://www.example.org/elepod/pods/pod-70
title: "Passwords"
type: pod-databook
version: 1.0.0
created: 2026-12-23
description: >
  Pod DataBook for the "Passwords" pod (category tag: podcat:Passwords), in Alice's default pod space: the logins and access codes the Walker household shares, gathered in one place. Alice created the pod and shared it with Dave, so it is a two-member pod with member entries about :Self and :Dave, and one form tool whose topic is the household's password list (:Walker_Passwords), to which each member contributes one graph.
pod:
  categoryTag:
    - "podcat:Passwords"
  creator: ":Self"
  owner: ":Self"
  member:
    - id: "http://www.example.org/elepod/graphs/graph-157"
      claimant: ":Self"
      subject: ":Self"
      shape: "pshapes:ContactInfoShape"
    - id: "http://www.example.org/elepod/graphs/graph-158"
      claimant: ":Dave"
      subject: ":Dave"
      shape: "pshapes:ContactInfoShape"
  tool:
    - id: "http://www.example.org/elepod/tools/tool-53"
      type: "form"
      formTopic: ":Walker_Passwords"
      graph:
        - id: "http://www.example.org/elepod/graphs/graph-159"
          claimant: ":Self"
          shape:
            - "sashapes:PasswordListShape"
            - "sashapes:ServiceAccountShape"
            - "sashapes:AccessCodeShape"
        - id: "http://www.example.org/elepod/graphs/graph-160"
          claimant: ":Dave"
          shape:
            - "sashapes:PasswordListShape"
            - "sashapes:ServiceAccountShape"
---

## Graphs

<a id="graph-157"></a>
### Graph 157

#### Overview

This graph captures Alice's own bare identity claim (just her given name) — her `member` entry, satisfying `ContactInfoShape`, the `podcat:Passwords` template's `pod:memberShape`. Alice is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: passwords-alice-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-157#graph -->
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

<a id="graph-158"></a>
### Graph 158

#### Overview

This graph captures Dave's own bare identity claim (just his given name) — his `member` entry, claimed from his own instance of the app once Alice shared the pod with him. Dave is both the claimant and the subject.

#### Graph

```turtle
<!-- databook:id: passwords-dave-member-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-158#graph -->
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

<a id="graph-159"></a>
### Graph 159

#### Overview

This graph is Alice's part of the household's password list. The list, `:Walker_Passwords`, is the form tool's topic, so it is named here and in Dave's graph about it, and the app shows the two graphs merged as one list. Alice adds three items. Validated by `PasswordListShape`, with each login checked by `ServiceAccountShape` and the access code by `AccessCodeShape` (`other/shacl/service-accounts-shacl.ttl`). Alice is the claimant.

Her Google login is a copy. She keeps it in her *Google* pod (graph 73), where she claims it herself, so the copy here records no origin: a copy of a value the user claimed themselves records nothing (README's Graphs section). Dave is a member of this pod but not of the *Google* pod, so the copy shows him the login for the first time, but the app gives no warning: a value the user claimed themselves is theirs to share (elepod-app's app-behavior.md, Copying Content Between Pods). Here she gives the login what a password manager keeps with it: a title, the email address it is registered to, a second website, its one-time code secret so Dave can produce a code when he signs in for her, a security question, the date she last changed the password, and a logo.

The household's Netflix login exists only in this pod. It carries a custom field, the PIN that locks Alice's profile, marked concealed, so the app hides it until asked, though Dave receives it like the rest of the login, and a note.

The home Wi-Fi is an `sa:AccessCode`, a code that opens something at a place rather than an online account. It is used at `:Alice_Home`, whose own facts live in the *Marriage License* pod (graph 115), so this graph re-asserts only its bare type.

Each logo is a file of this graph, a `sources:Image` in the pod's `_pod-files` folder. The app fetched each site's favicon once, when the login gained its website, so Dave's device never contacts the site to show it; in this example each is a lettered placeholder, not the service's real logo.

#### Graph

```turtle
<!-- databook:id: passwords-alice-list-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-159#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix serviceaccounts: <http://mee.foundation/ontologies/service-accounts#> .
@prefix sources: <http://mee.foundation/ontologies/sources#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Walker_Passwords rdf:type owl:NamedIndividual ,
               serviceaccounts:PasswordList .
:Self rdf:type owl:NamedIndividual ,
               persona:Person .
:Alice_Home rdf:type owl:NamedIndividual ,
               cco:ont00000410 .  # Residential Facility

:Walker_Passwords
    serviceaccounts:includesLogin :Alice_Google_Account , :Walker_Netflix_Account , :Walker_Home_WiFi .

:Self cco:ent00000045 :Alice_Google_Account , :Walker_Netflix_Account .  # holds user account

# Copied from Alice's own claim in her Google pod (graph 73): no origin recorded.
:Alice_Google_Account rdf:type owl:NamedIndividual ,
                     serviceaccounts:ServiceAccount ,
                     cco:ent00000033 ;  # Online Service Account
    serviceaccounts:title "Google — Alice" ;
    cco:ent00000034 "Google" ;                       # has service name
    cco:ent00000035 "awalker@gmail.com" ;            # has user handle (username)
    serviceaccounts:email "awalker@gmail.com" ;
    serviceaccounts:hasPassword "Alice#Google2026!" ;
    cco:ent00000036 "https://myaccount.google.com"^^xsd:anyURI ,  # has service URI
                    "https://accounts.google.com/signin"^^xsd:anyURI ;
    serviceaccounts:otpSecret "otpauth://totp/Google:awalker%40gmail.com?secret=JBSWY3DPEHPK3PXP&issuer=Google"^^xsd:anyURI ;
    serviceaccounts:passwordChanged "2026-03-14"^^xsd:date ;
    serviceaccounts:securityQuestion [
        rdf:type serviceaccounts:SecurityQuestion ;
        serviceaccounts:question "What was the name of your first pet?" ;
        serviceaccounts:answer "Biscuit"
    ] ;
    serviceaccounts:logo :Alice_Google_Logo .

:Walker_Netflix_Account rdf:type owl:NamedIndividual ,
                     serviceaccounts:ServiceAccount ,
                     cco:ent00000033 ;  # Online Service Account
    serviceaccounts:title "Netflix" ;
    cco:ent00000034 "Netflix" ;
    cco:ent00000035 "walkers.home@gmail.com" ;
    serviceaccounts:email "walkers.home@gmail.com" ;
    serviceaccounts:hasPassword "Popcorn-Friday-42" ;
    cco:ent00000036 "https://www.netflix.com"^^xsd:anyURI ;
    serviceaccounts:customField [
        rdf:type serviceaccounts:CustomField ;
        serviceaccounts:fieldLabel "Profile PIN (Alice)" ;
        serviceaccounts:fieldValue "4821" ;
        serviceaccounts:concealed true
    ] ;
    <https://w3id.org/cco-domains/cco/ont00001917> [  # described by → note
        rdf:type cco:ent00000048 ;
        <https://w3id.org/cco-domains/cco/ont00001765> "Standard plan, billed to the Citi debit card."
    ] ;
    serviceaccounts:logo :Walker_Netflix_Logo .

:Walker_Home_WiFi rdf:type owl:NamedIndividual ,
                     serviceaccounts:AccessCode ;
    serviceaccounts:title "Home Wi-Fi (WalkerNet)" ;
    serviceaccounts:code "paradise-pines-2025" ;
    serviceaccounts:usedAt :Alice_Home ;
    serviceaccounts:customField [
        rdf:type serviceaccounts:CustomField ;
        serviceaccounts:fieldLabel "Guest network" ;
        serviceaccounts:fieldValue "WalkerNet-Guest / welcome-to-paradise"
    ] .

:Alice_Google_Logo rdf:type owl:NamedIndividual ,
                            sources:Image ;
    sources:fileName "alice-google-logo.png" ;
    sources:mediaType "image/png" ;
    sources:byteSize "1097"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-12-23T09:12:00-08:00"^^xsd:dateTime .

:Walker_Netflix_Logo rdf:type owl:NamedIndividual ,
                              sources:Image ;
    sources:fileName "netflix-logo.png" ;
    sources:mediaType "image/png" ;
    sources:byteSize "701"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-12-23T09:15:00-08:00"^^xsd:dateTime .
```

<a id="graph-160"></a>
### Graph 160

#### Overview

This graph is Dave's part of the household's password list: his Google, Apple ID and Amazon logins, which he added from his own instance of the app so that Alice can sign in for him when he asks. None of them lives in any other pod, so nothing in it is copied. His Apple ID carries two security questions. His Amazon login signs in with his phone number, so the email address the account is registered to is a separate value. Each login has a logo, a file of this graph, fetched once from the site's favicon (a lettered placeholder in this example). Dave is the claimant, and his logins sit beside Alice's in the merged list both of them see.

#### Graph

```turtle
<!-- databook:id: passwords-dave-list-graph -->
<!-- databook:graph: http://www.example.org/elepod/graphs/graph-160#graph -->
@prefix : <http://www.example.org/elepod#> .
@prefix persona: <http://mee.foundation/ontologies/persona#> .
@prefix serviceaccounts: <http://mee.foundation/ontologies/service-accounts#> .
@prefix sources: <http://mee.foundation/ontologies/sources#> .
@prefix cco: <https://w3id.org/cco-domains/cco/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

:Walker_Passwords rdf:type owl:NamedIndividual ,
               serviceaccounts:PasswordList .
:Dave rdf:type owl:NamedIndividual ,
               persona:Person .

:Walker_Passwords
    serviceaccounts:includesLogin :Dave_Google_Account , :Dave_Apple_ID , :Dave_Amazon_Account .

:Dave cco:ent00000045 :Dave_Google_Account , :Dave_Apple_ID , :Dave_Amazon_Account .  # holds user account

:Dave_Google_Account rdf:type owl:NamedIndividual ,
                     serviceaccounts:ServiceAccount ,
                     cco:ent00000033 ;  # Online Service Account
    serviceaccounts:title "Google — Dave" ;
    cco:ent00000034 "Google" ;
    cco:ent00000035 "dwalker@gmail.com" ;
    serviceaccounts:email "dwalker@gmail.com" ;
    serviceaccounts:hasPassword "Trail&Bike-2026" ;
    cco:ent00000036 "https://myaccount.google.com"^^xsd:anyURI ;
    serviceaccounts:logo :Dave_Google_Logo .

:Dave_Apple_ID rdf:type owl:NamedIndividual ,
                     serviceaccounts:ServiceAccount ,
                     cco:ent00000033 ;  # Online Service Account
    serviceaccounts:title "Apple ID" ;
    cco:ent00000034 "Apple" ;
    cco:ent00000035 "dave.walker@icloud.com" ;
    serviceaccounts:email "dave.walker@icloud.com" ;
    serviceaccounts:hasPassword "Orchard!Paradise7" ;
    cco:ent00000036 "https://account.apple.com"^^xsd:anyURI ;
    serviceaccounts:securityQuestion [
        rdf:type serviceaccounts:SecurityQuestion ;
        serviceaccounts:question "In what city did your parents meet?" ;
        serviceaccounts:answer "Chico"
    ] , [
        rdf:type serviceaccounts:SecurityQuestion ;
        serviceaccounts:question "What was the model of your first car?" ;
        serviceaccounts:answer "Corolla"
    ] ;
    serviceaccounts:logo :Dave_Apple_Logo .

:Dave_Amazon_Account rdf:type owl:NamedIndividual ,
                     serviceaccounts:ServiceAccount ,
                     cco:ent00000033 ;  # Online Service Account
    serviceaccounts:title "Amazon" ;
    cco:ent00000034 "Amazon" ;
    cco:ent00000035 "+15305550188" ;                 # signs in with his phone number
    serviceaccounts:email "dwalker@gmail.com" ;      # the address the account is registered to
    serviceaccounts:hasPassword "Prime-Time-1988" ;
    cco:ent00000036 "https://www.amazon.com"^^xsd:anyURI ;
    serviceaccounts:passwordChanged "2025-11-02"^^xsd:date ;
    serviceaccounts:logo :Dave_Amazon_Logo .

:Dave_Google_Logo rdf:type owl:NamedIndividual ,
                           sources:Image ;
    sources:fileName "dave-google-logo.png" ;
    sources:mediaType "image/png" ;
    sources:byteSize "1097"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-12-23T19:40:00-08:00"^^xsd:dateTime .

:Dave_Apple_Logo rdf:type owl:NamedIndividual ,
                          sources:Image ;
    sources:fileName "apple-id-logo.png" ;
    sources:mediaType "image/png" ;
    sources:byteSize "879"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-12-23T19:42:00-08:00"^^xsd:dateTime .

:Dave_Amazon_Logo rdf:type owl:NamedIndividual ,
                           sources:Image ;
    sources:fileName "amazon-logo.png" ;
    sources:mediaType "image/png" ;
    sources:byteSize "820"^^xsd:nonNegativeInteger ;
    sources:addedAt "2026-12-23T19:45:00-08:00"^^xsd:dateTime .
```
