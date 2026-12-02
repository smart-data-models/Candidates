<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: HealthActor
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/HealthActor. The eHealth actors like e.g. caregivers, patients, users, helpers... (ttl rdfs:comment). Modelled as a subClassOf foaf:Agent. Superclass of Caregiver, Helper, ResponsibleParty and User (and transitively Patient), which inherit every property declared here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'HealthActor'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `firstName[string]`: The first name of a health actor. ttl-confirmed, domain HealthActor (s4ehaw:firstName).
- `lastName[string]`: The family name of a health actor. ttl-confirmed, domain HealthActor (s4ehaw:lastName).
- `dob[date-time]`: The date of birth of a health actor. ttl-confirmed, domain HealthActor, range xsd:dateTime (s4ehaw:dob).
- `phone[string]`: The phone number of a health actor, in international format. ttl-confirmed, domain HealthActor (s4ehaw:phone).
- `hasMbox[uri]`: An email address (or mail box) of a health actor: a URI with the 'mailto' scheme as defined by RFC 6068. ttl-confirmed, domain HealthActor, range xsd:anyURI (s4ehaw:hasMbox).
- `gender[string]`: The gender of a health actor. ttl-confirmed State class (s4ehaw:Gender) and its 4 StateValue individuals; HealthActor carries an explicit OWL restriction rdfs:subClassOf [owl:onProperty saref:hasState; owl:hasValue s4ehaw:Gender], so this State is genuinely anchored to HealthActor by the ontology itself, via the generic reused saref:hasState mechanism (not a SAREF4EHAW-specific named object property).
- `ageCategory[string]`: The age group of a health actor, e.g. old or young. ttl-confirmed State class (s4ehaw:AgeCategory) and its 2 StateValue individuals; undomained by any explicit OWL restriction, attached here to HealthActor because its own rdfs:comment reads 'of a health actor'.
- `hasPhysicalLocation[object]`: geo:json. The physical location (geolocation) of this health actor. Property name attested verbatim in ETSI TS 103 410-8 clause 4.3.1's worked Covid-19 proximity-detection example ('the geolocation property (s4ehaw:hasPhysicalLocation property) of patients... computed using the latitude and longitude... with the Haversine formula'); NOT found as a declared triple in the published saref4ehaw.ttl. Mapped here to the ttl's confirmed generic Location State class (s4ehaw:Location), whose own definition explicitly covers 'a physical location (a postal address, a geolocation)', as distinct from its LocationRelativeToBody branch used on HealthDevice for on-body/implant placement. HealthActor also carries the matching explicit OWL restriction hasState hasValue Location in the ttl.
  - `type[string]`
  - `coordinates[array]`
- `usesBan[uri]`: A health actor (e.g. a caregiver, a patient or a helper) uses a BAN for collecting, aggregating and relaying vital parameters. ttl-confirmed, domain HealthActor, range Ban (s4ehaw:usesBan). May also be an array of URIs when a health actor uses more than one BAN. Model: [https://saref.etsi.org/saref4ehaw/Ban](https://saref.etsi.org/saref4ehaw/Ban)
- `hasActivity[uri]`: A health actor may have one or multiple activities. ttl-confirmed, domain HealthActor, range Activity (s4ehaw:hasActivity). May also be an array of URIs when a health actor has more than one activity. Model: [https://saref.etsi.org/saref4ehaw/Activity](https://saref.etsi.org/saref4ehaw/Activity)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `type`
<!-- /35-RequiredProperties -->

<!-- 40-NotesYaml -->
<!-- /40-NotesYaml -->

<!-- 50-DataModelHeader -->
## Data Model description of properties

Sorted alphabetically (click for details)
<!-- /50-DataModelHeader -->

<!-- 60-ModelYaml -->
<details><summary><strong>full yaml details</strong></summary>

```yaml
HealthActor:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - HealthActor
      description: NGSI-LD Entity type. It must be equal to 'HealthActor'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    source:
      type: string
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    firstName:
      type: string
      description: The first name of a health actor. ttl-confirmed, domain HealthActor (s4ehaw:firstName).
      x-ngsi:
        type: Property
    lastName:
      type: string
      description: The family name of a health actor. ttl-confirmed, domain HealthActor (s4ehaw:lastName).
      x-ngsi:
        type: Property
    dob:
      type: string
      format: date-time
      description: The date of birth of a health actor. ttl-confirmed, domain HealthActor, range xsd:dateTime (s4ehaw:dob).
      x-ngsi:
        type: Property
    phone:
      type: string
      description: The phone number of a health actor, in international format. ttl-confirmed, domain HealthActor (s4ehaw:phone).
      x-ngsi:
        type: Property
    hasMbox:
      type: string
      format: uri
      description: 'An email address (or mail box) of a health actor: a URI with the ''mailto'' scheme as defined by RFC 6068. ttl-confirmed, domain HealthActor, range xsd:anyURI (s4ehaw:hasMbox).'
      x-ngsi:
        type: Property
    gender:
      type: string
      enum:
      - Male
      - Female
      - NonBinary
      - UndeterminedGender
      description: The gender of a health actor. ttl-confirmed State class (s4ehaw:Gender) and its 4 StateValue individuals; HealthActor carries an explicit OWL restriction rdfs:subClassOf [owl:onProperty saref:hasState; owl:hasValue s4ehaw:Gender], so this State is genuinely anchored to HealthActor by the ontology itself, via the generic reused saref:hasState mechanism (not a SAREF4EHAW-specific named object property).
      x-ngsi:
        type: Property
    ageCategory:
      type: string
      enum:
      - Old
      - Young
      description: The age group of a health actor, e.g. old or young. ttl-confirmed State class (s4ehaw:AgeCategory) and its 2 StateValue individuals; undomained by any explicit OWL restriction, attached here to HealthActor because its own rdfs:comment reads 'of a health actor'.
      x-ngsi:
        type: Property
    hasPhysicalLocation:
      type: object
      description: geo:json. The physical location (geolocation) of this health actor. Property name attested verbatim in ETSI TS 103 410-8 clause 4.3.1's worked Covid-19 proximity-detection example ('the geolocation property (s4ehaw:hasPhysicalLocation property) of patients... computed using the latitude and longitude... with the Haversine formula'); NOT found as a declared triple in the published saref4ehaw.ttl. Mapped here to the ttl's confirmed generic Location State class (s4ehaw:Location), whose own definition explicitly covers 'a physical location (a postal address, a geolocation)', as distinct from its LocationRelativeToBody branch used on HealthDevice for on-body/implant placement. HealthActor also carries the matching explicit OWL restriction hasState hasValue Location in the ttl.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
          minItems: 2
          maxItems: 2
    usesBan:
      type: string
      format: uri
      description: A health actor (e.g. a caregiver, a patient or a helper) uses a BAN for collecting, aggregating and relaying vital parameters. ttl-confirmed, domain HealthActor, range Ban (s4ehaw:usesBan). May also be an array of URIs when a health actor uses more than one BAN.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/Ban
    hasActivity:
      type: string
      format: uri
      description: A health actor may have one or multiple activities. ttl-confirmed, domain HealthActor, range Activity (s4ehaw:hasActivity). May also be an array of URIs when a health actor has more than one activity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/Activity
  type: object
  description: https://saref.etsi.org/saref4ehaw/HealthActor. The eHealth actors like e.g. caregivers, patients, users, helpers... (ttl rdfs:comment). Modelled as a subClassOf foaf:Agent. Superclass of Caregiver, Helper, ResponsibleParty and User (and transitively Patient), which inherit every property declared here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Actor
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthActor/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### HealthActor NGSI-v2 key-values Example

Here is an example of a HealthActor in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActor:example01",
  "type": "HealthActor",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "firstName": "Alex",
  "lastName": "Demo",
  "dob": "1975-03-14T00:00:00Z",
  "phone": "+34600000000",
  "hasMbox": "mailto:alex.demo@example.org",
  "gender": "NonBinary",
  "ageCategory": "Old",
  "hasPhysicalLocation": {
    "type": "Point",
    "coordinates": [-3.7038, 40.4168]
  },
  "usesBan": "urn:ngsi-ld:Ban:example01",
  "hasActivity": "urn:ngsi-ld:Activity:example01"
}
```

</details>

#### HealthActor NGSI-v2 normalized Example

Here is an example of a HealthActor in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActor:example01",
  "type": "HealthActor",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4EHAW"
  },
  "firstName": {
    "type": "Text",
    "value": "Alex"
  },
  "lastName": {
    "type": "Text",
    "value": "Demo"
  },
  "dob": {
    "type": "DateTime",
    "value": "1975-03-14T00:00:00Z"
  },
  "phone": {
    "type": "Text",
    "value": "+34600000000"
  },
  "hasMbox": {
    "type": "Text",
    "value": "mailto:alex.demo@example.org"
  },
  "gender": {
    "type": "Text",
    "value": "NonBinary"
  },
  "ageCategory": {
    "type": "Text",
    "value": "Old"
  },
  "hasPhysicalLocation": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4168
      ]
    }
  },
  "usesBan": {
    "type": "URL",
    "value": "urn:ngsi-ld:Ban:example01"
  },
  "hasActivity": {
    "type": "URL",
    "value": "urn:ngsi-ld:Activity:example01"
  }
}
```

</details>

#### HealthActor NGSI-LD key-values Example

Here is an example of a HealthActor in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActor:example01",
  "type": "HealthActor",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "firstName": "Alex",
  "lastName": "Demo",
  "dob": "1975-03-14T00:00:00Z",
  "phone": "+34600000000",
  "hasMbox": "mailto:alex.demo@example.org",
  "gender": "NonBinary",
  "ageCategory": "Old",
  "hasPhysicalLocation": {
    "type": "Point",
    "coordinates": [
      -3.7038,
      40.4168
    ]
  },
  "usesBan": "urn:ngsi-ld:Ban:example01",
  "hasActivity": "urn:ngsi-ld:Activity:example01",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthActor/context.jsonld"
  ]
}
```

</details>

#### HealthActor NGSI-LD normalized Example

Here is an example of a HealthActor in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthActor:example01",
  "type": "HealthActor",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4EHAW"
  },
  "firstName": {
    "type": "Property",
    "value": "Alex"
  },
  "lastName": {
    "type": "Property",
    "value": "Demo"
  },
  "dob": {
    "type": "Property",
    "value": "1975-03-14T00:00:00Z"
  },
  "phone": {
    "type": "Property",
    "value": "+34600000000"
  },
  "hasMbox": {
    "type": "Property",
    "value": "mailto:alex.demo@example.org"
  },
  "gender": {
    "type": "Property",
    "value": "NonBinary"
  },
  "ageCategory": {
    "type": "Property",
    "value": "Old"
  },
  "hasPhysicalLocation": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4168
      ]
    }
  },
  "usesBan": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Ban:example01"
  },
  "hasActivity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Activity:example01"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthActor/context.jsonld"
  ]
}
```

</details>
<!-- /80-Examples -->

<!-- 90-FooterNotes -->
<!-- /90-FooterNotes -->

<!-- 95-Units -->
See [FAQ 10](https://smartdatamodels.org/index.php/faqs/) to get an answer on how to deal with magnitude units
<!-- /95-Units -->

<!-- 97-LastFooter -->
---
[Smart Data Models](https://smartdatamodels.org) +++ [Contribution Manual](https://bit.ly/contribution_manual) +++ [About](https://bit.ly/Introduction_SDM)
<!-- /97-LastFooter -->
