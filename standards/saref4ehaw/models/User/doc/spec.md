<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: User
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/User. A health actor (patient included) that can be equiped with BANs or health devices for monitoring, control, care (specific case of patients) or support purposes (ttl rdfs:comment). Modelled as a subClassOf HealthActor; inherits firstName, lastName, dob, phone, hasMbox, gender, ageCategory, hasPhysicalLocation, usesBan and hasActivity from HealthActor (see standards/saref4ehaw/models/HealthActor/schema.json). Superclass of Patient, a zero-own-property candidate that inherits every property declared here (hasHabit, hasImpairment, hasChronicDisease, posture) with nothing of its own.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'User'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasHabit[array]`: The habits of a user and a patient (as sub-class of user it also inherits habit), e.g. smoking or overeating. TS-table-confirmed property name (ETSI TS 103 410-8 Table 2: s4ehaw:hasHabit, domain User, range Habit); the Habit class and its 4 StateValue individuals ARE ttl-confirmed, but the hasHabit object-property triple itself is not found in the published saref4ehaw.ttl -- flagged provisional for the property name/IRI specifically.
- `hasImpairment[array]`: The impairment type of a user and a patient (as sub-class of user it also inherits impairment), e.g. aural, skeletal, ocular, mobility, intellectual. These are non-exhaustive and compatible with the World Health Organization classification per the ttl comment. TS-table-confirmed property name (ETSI TS 103 410-8 Table 2: s4ehaw:hasImpairment, domain User, range Impairment); the Impairment class and its 5 StateValue individuals ARE ttl-confirmed, but the hasImpairment object-property triple itself is not found in the published saref4ehaw.ttl -- flagged provisional for the property name/IRI specifically.
- `hasChronicDisease[array]`: For chronic disease modelling, e.g. diabetes, asthma. Non-exhaustive by design: ETSI TS 103 410-8 clause 4.3.1's worked example additionally infers a Covid-19 ChronicDisease individual ad hoc at runtime, so implementations should treat this list as open rather than closed. Property name attested in TS clause 4.3.1 prose ('the user is automatically inferred as patient that has (s4ehaw:hasChronicDisease property) COVID-19 disease (a s4ehaw:ChronicDisease)'); the ChronicDisease class and its 2 StateValue individuals ARE ttl-confirmed, the hasChronicDisease property name is TS-prose-attested only, not a declared ttl triple -- flagged provisional.
- `posture[string]`: The posture of a health actor (mainly a patient or a user), e.g. exercising, lying, running, sitting, walking. ttl-confirmed State class (s4ehaw:Posture) and its 5 StateValue individuals; undomained by any explicit OWL restriction, attached here to User per ETSI TS 103 410-8 clause 4.2.2's prose, which groups Postures together with Habit/Impairment/ChronicDisease under 'Patient and User may have in particular'.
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
User:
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
      - User
      description: NGSI-LD Entity type. It must be equal to 'User'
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
    hasHabit:
      type: array
      items:
        type: string
        enum:
        - AlcoholDrinking
        - Overeating
        - Smoking
        - Undereating
      description: 'The habits of a user and a patient (as sub-class of user it also inherits habit), e.g. smoking or overeating. TS-table-confirmed property name (ETSI TS 103 410-8 Table 2: s4ehaw:hasHabit, domain User, range Habit); the Habit class and its 4 StateValue individuals ARE ttl-confirmed, but the hasHabit object-property triple itself is not found in the published saref4ehaw.ttl -- flagged provisional for the property name/IRI specifically.'
      x-ngsi:
        type: Property
    hasImpairment:
      type: array
      items:
        type: string
        enum:
        - AuralImpairment
        - IntellectualImpairment
        - MobilityImpairment
        - OcularImpairment
        - SkeletalImpairment
      description: 'The impairment type of a user and a patient (as sub-class of user it also inherits impairment), e.g. aural, skeletal, ocular, mobility, intellectual. These are non-exhaustive and compatible with the World Health Organization classification per the ttl comment. TS-table-confirmed property name (ETSI TS 103 410-8 Table 2: s4ehaw:hasImpairment, domain User, range Impairment); the Impairment class and its 5 StateValue individuals ARE ttl-confirmed, but the hasImpairment object-property triple itself is not found in the published saref4ehaw.ttl -- flagged provisional for the property name/IRI specifically.'
      x-ngsi:
        type: Property
    hasChronicDisease:
      type: array
      items:
        type: string
        enum:
        - Asthma
        - Diabetes
      description: 'For chronic disease modelling, e.g. diabetes, asthma. Non-exhaustive by design: ETSI TS 103 410-8 clause 4.3.1''s worked example additionally infers a Covid-19 ChronicDisease individual ad hoc at runtime, so implementations should treat this list as open rather than closed. Property name attested in TS clause 4.3.1 prose (''the user is automatically inferred as patient that has (s4ehaw:hasChronicDisease property) COVID-19 disease (a s4ehaw:ChronicDisease)''); the ChronicDisease class and its 2 StateValue individuals ARE ttl-confirmed, the hasChronicDisease property name is TS-prose-attested only, not a declared ttl triple -- flagged provisional.'
      x-ngsi:
        type: Property
    posture:
      type: string
      enum:
      - Walking
      - Sitting
      - Running
      - Lying
      - Exercising
      description: The posture of a health actor (mainly a patient or a user), e.g. exercising, lying, running, sitting, walking. ttl-confirmed State class (s4ehaw:Posture) and its 5 StateValue individuals; undomained by any explicit OWL restriction, attached here to User per ETSI TS 103 410-8 clause 4.2.2's prose, which groups Postures together with Habit/Impairment/ChronicDisease under 'Patient and User may have in particular'.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ehaw/User. A health actor (patient included) that can be equiped with BANs or health devices for monitoring, control, care (specific case of patients) or support purposes (ttl rdfs:comment). Modelled as a subClassOf HealthActor; inherits firstName, lastName, dob, phone, hasMbox, gender, ageCategory, hasPhysicalLocation, usesBan and hasActivity from HealthActor (see standards/saref4ehaw/models/HealthActor/schema.json). Superclass of Patient, a zero-own-property candidate that inherits every property declared here (hasHabit, hasImpairment, hasChronicDisease, posture) with nothing of its own.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Actor
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/User/schema.json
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

#### User NGSI-v2 key-values Example

Here is an example of a User in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:example01",
  "type": "User",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "hasHabit": ["Overeating"],
  "hasImpairment": ["MobilityImpairment"],
  "hasChronicDisease": ["Diabetes"],
  "posture": "Sitting"
}
```

</details>

#### User NGSI-v2 normalized Example

Here is an example of a User in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:example01",
  "type": "User",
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
  "hasHabit": {
    "type": "StructuredValue",
    "value": [
      "Overeating"
    ]
  },
  "hasImpairment": {
    "type": "StructuredValue",
    "value": [
      "MobilityImpairment"
    ]
  },
  "hasChronicDisease": {
    "type": "StructuredValue",
    "value": [
      "Diabetes"
    ]
  },
  "posture": {
    "type": "Text",
    "value": "Sitting"
  }
}
```

</details>

#### User NGSI-LD key-values Example

Here is an example of a User in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:example01",
  "type": "User",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "hasHabit": [
    "Overeating"
  ],
  "hasImpairment": [
    "MobilityImpairment"
  ],
  "hasChronicDisease": [
    "Diabetes"
  ],
  "posture": "Sitting",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/User/context.jsonld"
  ]
}
```

</details>

#### User NGSI-LD normalized Example

Here is an example of a User in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:User:example01",
  "type": "User",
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
  "hasHabit": {
    "type": "Property",
    "value": [
      "Overeating"
    ]
  },
  "hasImpairment": {
    "type": "Property",
    "value": [
      "MobilityImpairment"
    ]
  },
  "hasChronicDisease": {
    "type": "Property",
    "value": [
      "Diabetes"
    ]
  },
  "posture": {
    "type": "Property",
    "value": "Sitting"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/User/context.jsonld"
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
