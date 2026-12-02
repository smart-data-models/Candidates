<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommercialEvent
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A commercial promotion event, e.g. a fair or thematic market (edintpro:CommercialEvent, subclass of schema:Event).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommercialEvent'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the event in the source data (dct:identifier), e.g. 'EV-2025-CH-001'.
- `startDate[date-time]`: The date and time the event starts (schema:startDate). Inherited from Event. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `endDate[date-time]`: The date and time the event ends (schema:endDate). Inherited from Event. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `hasCommercialEventType[string]`: Type of commercial event, from the CommercialEventType controlled vocabulary (edintpro:hasCommercialEventType).
- `locatedInZone[uri]`: The zone (e.g. edint-zona-regulatoria's RegulatedZone with zoneType=EconomicInterestZone) this event is located in (edintpro:locatedInZone).
- `budget[number]`: An estimate of expenditure for the event (edintpro:budget). The source ontology does not constrain the currency/unit.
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
CommercialEvent:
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
      - CommercialEvent
      description: NGSI-LD Entity type. It must be equal to 'CommercialEvent'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    identifier:
      type: string
      description: A human-readable code identifying the event in the source data (dct:identifier), e.g. 'EV-2025-CH-001'.
      x-ngsi:
        type: Property
    startDate:
      type: string
      format: date-time
      description: The date and time the event starts (schema:startDate). Inherited from Event.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    endDate:
      type: string
      format: date-time
      description: The date and time the event ends (schema:endDate). Inherited from Event.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    hasCommercialEventType:
      type: string
      enum:
      - Fair
      - ThematicMarket
      - LocalEvent
      description: Type of commercial event, from the CommercialEventType controlled vocabulary (edintpro:hasCommercialEventType).
      x-ngsi:
        type: Property
    locatedInZone:
      type: string
      format: uri
      description: The zone (e.g. edint-zona-regulatoria's RegulatedZone with zoneType=EconomicInterestZone) this event is located in (edintpro:locatedInZone).
      x-ngsi:
        type: Relationship
    budget:
      type: number
      description: An estimate of expenditure for the event (edintpro:budget). The source ontology does not constrain the currency/unit.
      x-ngsi:
        type: Property
  type: object
  description: A commercial promotion event, e.g. a fair or thematic market (edintpro:CommercialEvent, subclass of schema:Event).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-promocion-comercial/models/CommercialEvent/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CommercialEvent NGSI-v2 key-values Example

Here is an example of a CommercialEvent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEvent:EV-2025-CH-001",
  "type": "CommercialEvent",
  "name": "Semana Gastronómica Mercado de Chamberí 2025",
  "description": "Evento local de dinamización comercial en la zona gastronómica del Mercado de Chamberí, tomando como referencia la oferta real de restauración del mercado y sus horarios de servicio.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-promocion-comercial",
  "identifier": "EV-2025-CH-001",
  "startDate": "2025-06-06T12:30:00Z",
  "endDate": "2025-06-08T16:30:00Z",
  "hasCommercialEventType": "LocalEvent",
  "locatedInZone": "urn:ngsi-ld:RegulatedZone:ZONA-CHAMBERI-001"
}
```

</details>

#### CommercialEvent NGSI-v2 normalized Example

Here is an example of a CommercialEvent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEvent:EV-2025-CH-001",
  "type": "CommercialEvent",
  "name": {
    "type": "Text",
    "value": "Semana Gastronómica Mercado de Chamberí 2025"
  },
  "description": {
    "type": "Text",
    "value": "Evento local de dinamización comercial en la zona gastronómica del Mercado de Chamberí, tomando como referencia la oferta real de restauración del mercado y sus horarios de servicio."
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-promocion-comercial"
  },
  "identifier": {
    "type": "Text",
    "value": "EV-2025-CH-001"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2025-06-06T12:30:00Z"
  },
  "endDate": {
    "type": "DateTime",
    "value": "2025-06-08T16:30:00Z"
  },
  "hasCommercialEventType": {
    "type": "Text",
    "value": "LocalEvent"
  },
  "locatedInZone": {
    "type": "URL",
    "value": "urn:ngsi-ld:RegulatedZone:ZONA-CHAMBERI-001"
  }
}
```

</details>

#### CommercialEvent NGSI-LD key-values Example

Here is an example of a CommercialEvent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEvent:EV-2025-CH-001",
  "type": "CommercialEvent",
  "name": "Semana Gastronómica Mercado de Chamberí 2025",
  "description": "Evento local de dinamización comercial en la zona gastronómica del Mercado de Chamberí, tomando como referencia la oferta real de restauración del mercado y sus horarios de servicio.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-promocion-comercial",
  "identifier": "EV-2025-CH-001",
  "startDate": "2025-06-06T12:30:00Z",
  "endDate": "2025-06-08T16:30:00Z",
  "hasCommercialEventType": "LocalEvent",
  "locatedInZone": "urn:ngsi-ld:RegulatedZone:ZONA-CHAMBERI-001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-promocion-comercial/models/CommercialEvent/context.jsonld"
  ]
}
```

</details>

#### CommercialEvent NGSI-LD normalized Example

Here is an example of a CommercialEvent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEvent:EV-2025-CH-001",
  "type": "CommercialEvent",
  "name": {
    "type": "Property",
    "value": "Semana Gastronómica Mercado de Chamberí 2025"
  },
  "description": {
    "type": "Property",
    "value": "Evento local de dinamización comercial en la zona gastronómica del Mercado de Chamberí, tomando como referencia la oferta real de restauración del mercado y sus horarios de servicio."
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-promocion-comercial"
  },
  "identifier": {
    "type": "Property",
    "value": "EV-2025-CH-001"
  },
  "startDate": {
    "type": "Property",
    "value": "2025-06-06T12:30:00Z"
  },
  "endDate": {
    "type": "Property",
    "value": "2025-06-08T16:30:00Z"
  },
  "hasCommercialEventType": {
    "type": "Property",
    "value": "LocalEvent"
  },
  "locatedInZone": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RegulatedZone:ZONA-CHAMBERI-001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-promocion-comercial/models/CommercialEvent/context.jsonld"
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
