<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Event
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/Event. Temporary and scheduled event, like a festival or competition (definition taken from Wikidata, https://www.wikidata.org/wiki/Q1656682). Restricted so that s4city:isOrganizedBy only ever points to a s4city:Agent (a person, organization, or public administration, since PublicAdministration instances are typically co-typed as Agent).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Event'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasName[string]`: Name of the event. Model: [https://saref.etsi.org/saref4city/hasName](https://saref.etsi.org/saref4city/hasName)
- `isOrganizedBy[uri]`: The Agent (person, organization or public administration) that organizes the event. Restricted to s4city:Agent only. Model: [https://saref.etsi.org/saref4city/isOrganizedBy](https://saref.etsi.org/saref4city/isOrganizedBy)
- `hasAccessibility[array]`: The AccessibilityConcept(s) (e.g. metro, wheelchair access) describing how the event can be accessed. Model: [https://saref.etsi.org/saref4city/hasAccessibility](https://saref.etsi.org/saref4city/hasAccessibility)
- `takesPlaceAtFacility[uri]`: The Facility the event takes place at. Model: [https://saref.etsi.org/saref4city/takesPlaceAtFacility](https://saref.etsi.org/saref4city/takesPlaceAtFacility)
- `takesPlaceAtTime[uri]`: The time:TemporalEntity (instant or interval, from the W3C Time ontology) at which the event takes place. Model: [https://saref.etsi.org/saref4city/takesPlaceAtTime](https://saref.etsi.org/saref4city/takesPlaceAtTime)
- `isSubEventOf[uri]`: A more general Event that this event is part of (e.g. a single basketball match that is part of a basketball week). Model: [https://saref.etsi.org/saref4city/isSubEventOf](https://saref.etsi.org/saref4city/isSubEventOf)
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
Event:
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
      - Event
      description: NGSI-LD Entity type. It must be equal to 'Event'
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
    hasName:
      type: string
      description: Name of the event.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4city/hasName
    isOrganizedBy:
      type: string
      format: uri
      description: The Agent (person, organization or public administration) that organizes the event. Restricted to s4city:Agent only.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/isOrganizedBy
    hasAccessibility:
      type: array
      items:
        type: string
        format: uri
      description: The AccessibilityConcept(s) (e.g. metro, wheelchair access) describing how the event can be accessed.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/hasAccessibility
    takesPlaceAtFacility:
      type: string
      format: uri
      description: The Facility the event takes place at.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/takesPlaceAtFacility
    takesPlaceAtTime:
      type: string
      format: uri
      description: The time:TemporalEntity (instant or interval, from the W3C Time ontology) at which the event takes place.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/takesPlaceAtTime
    isSubEventOf:
      type: string
      format: uri
      description: A more general Event that this event is part of (e.g. a single basketball match that is part of a basketball week).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4city/isSubEventOf
  type: object
  description: https://saref.etsi.org/saref4city/Event. Temporary and scheduled event, like a festival or competition (definition taken from Wikidata, https://www.wikidata.org/wiki/Q1656682). Restricted so that s4city:isOrganizedBy only ever points to a s4city:Agent (a person, organization, or public administration, since PublicAdministration instances are typically co-typed as Agent).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,Event,Accessibility
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Event/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Event NGSI-v2 key-values Example

Here is an example of a Event in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:CopaDelReyBasketFinal2026",
  "type": "Event",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Copa del Rey Basketball Final 2026",
  "isOrganizedBy": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid",
  "hasAccessibility": [
    "urn:ngsi-ld:AccessibilityConcept:metro"
  ],
  "takesPlaceAtFacility": "urn:ngsi-ld:Facility:WiZinkCenter",
  "takesPlaceAtTime": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z",
  "isSubEventOf": "urn:ngsi-ld:Event:MadridBasketWeek2026"
}
```

</details>

#### Event NGSI-v2 normalized Example

Here is an example of a Event in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:CopaDelReyBasketFinal2026",
  "type": "Event",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  },
  "hasName": {
    "type": "Text",
    "value": "Copa del Rey Basketball Final 2026"
  },
  "isOrganizedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid"
  },
  "hasAccessibility": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:AccessibilityConcept:metro"
    ]
  },
  "takesPlaceAtFacility": {
    "type": "URL",
    "value": "urn:ngsi-ld:Facility:WiZinkCenter"
  },
  "takesPlaceAtTime": {
    "type": "URL",
    "value": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z"
  },
  "isSubEventOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Event:MadridBasketWeek2026"
  }
}
```

</details>

#### Event NGSI-LD key-values Example

Here is an example of a Event in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:CopaDelReyBasketFinal2026",
  "type": "Event",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "hasName": "Copa del Rey Basketball Final 2026",
  "isOrganizedBy": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid",
  "hasAccessibility": [
    "urn:ngsi-ld:AccessibilityConcept:metro"
  ],
  "takesPlaceAtFacility": "urn:ngsi-ld:Facility:WiZinkCenter",
  "takesPlaceAtTime": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z",
  "isSubEventOf": "urn:ngsi-ld:Event:MadridBasketWeek2026",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Event/context.jsonld"
  ]
}
```

</details>

#### Event NGSI-LD normalized Example

Here is an example of a Event in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:CopaDelReyBasketFinal2026",
  "type": "Event",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "hasName": {
    "type": "Property",
    "value": "Copa del Rey Basketball Final 2026"
  },
  "isOrganizedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Agent:AyuntamientoDeMadrid"
  },
  "hasAccessibility": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:AccessibilityConcept:metro"
    ]
  },
  "takesPlaceAtFacility": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Facility:WiZinkCenter"
  },
  "takesPlaceAtTime": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TimeInstant:2026-05-20T13:30:00Z"
  },
  "isSubEventOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Event:MadridBasketWeek2026"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Event/context.jsonld"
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
