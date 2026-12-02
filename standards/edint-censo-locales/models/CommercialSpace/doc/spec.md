<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommercialSpace
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A physical place prepared for selling products, providing services, or serving customers, such as a shop, premises or office (edintcom:CommercialSpace, subclass of edint-infraestructura's Facility).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommercialSpace'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the space in the source data (dct:identifier), e.g. 'COM-0001'.
- `belongsToCommercialAggregation[uri]`: The CommercialAggregation this space belongs to, if any, e.g. a shopping center or market (edintcom:belongsToCommercialAggregation).
- `hasTerrace[array]`: Terrace(s) this commercial space has (edintcom:hasTerrace).
- `hasCommercialSpaceStatus[string]`: The space's current status, from the CommercialSpaceStatus controlled vocabulary (edintcom:hasCommercialSpaceStatus).
- `hasAccessType[string]`: How the space is accessed, from the AccessType controlled vocabulary (edintcom:hasAccessType). NOTE: not declared as a formal property in the source's own ontology.ttl (only its KOS concept scheme is published), but is used in the source's own real example data; included per that real usage.
- `locatedInZone[uri]`: The zone this commercial space is located in (edintcom:locatedInZone).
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
CommercialSpace:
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
      - CommercialSpace
      description: NGSI-LD Entity type. It must be equal to 'CommercialSpace'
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
      description: A human-readable code identifying the space in the source data (dct:identifier), e.g. 'COM-0001'.
      x-ngsi:
        type: Property
    belongsToCommercialAggregation:
      type: string
      format: uri
      description: The CommercialAggregation this space belongs to, if any, e.g. a shopping center or market (edintcom:belongsToCommercialAggregation).
      x-ngsi:
        type: Relationship
    hasTerrace:
      type: array
      items:
        type: string
        format: uri
      description: Terrace(s) this commercial space has (edintcom:hasTerrace).
      x-ngsi:
        type: Relationship
    hasCommercialSpaceStatus:
      type: string
      enum:
      - Active
      - Closed
      - ShutDown
      - Free
      - Taken
      - UnderConstruction
      description: The space's current status, from the CommercialSpaceStatus controlled vocabulary (edintcom:hasCommercialSpaceStatus).
      x-ngsi:
        type: Property
    hasAccessType:
      type: string
      enum:
      - StreetDoor
      - Indoor
      - Floor
      description: 'How the space is accessed, from the AccessType controlled vocabulary (edintcom:hasAccessType). NOTE: not declared as a formal property in the source''s own ontology.ttl (only its KOS concept scheme is published), but is used in the source''s own real example data; included per that real usage.'
      x-ngsi:
        type: Property
    locatedInZone:
      type: string
      format: uri
      description: The zone this commercial space is located in (edintcom:locatedInZone).
      x-ngsi:
        type: Relationship
  type: object
  description: A physical place prepared for selling products, providing services, or serving customers, such as a shop, premises or office (edintcom:CommercialSpace, subclass of edint-infraestructura's Facility).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/CommercialSpace/schema.json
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

#### CommercialSpace NGSI-v2 key-values Example

Here is an example of a CommercialSpace in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "type": "CommercialSpace",
  "name": "Cafetería Chamberí",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "COM-0001",
  "belongsToCommercialAggregation": "urn:ngsi-ld:CommercialAggregation:AGR-0001",
  "hasAccessType": "Indoor",
  "hasCommercialSpaceStatus": "Active",
  "hasTerrace": [
    "urn:ngsi-ld:Terrace:TER-0001"
  ]
}
```

</details>

#### CommercialSpace NGSI-v2 normalized Example

Here is an example of a CommercialSpace in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "type": "CommercialSpace",
  "name": {
    "type": "Text",
    "value": "Cafetería Chamberí"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Text",
    "value": "COM-0001"
  },
  "belongsToCommercialAggregation": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommercialAggregation:AGR-0001"
  },
  "hasAccessType": {
    "type": "Text",
    "value": "Indoor"
  },
  "hasCommercialSpaceStatus": {
    "type": "Text",
    "value": "Active"
  },
  "hasTerrace": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Terrace:TER-0001"
    ]
  }
}
```

</details>

#### CommercialSpace NGSI-LD key-values Example

Here is an example of a CommercialSpace in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "type": "CommercialSpace",
  "name": "Cafetería Chamberí",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "COM-0001",
  "belongsToCommercialAggregation": "urn:ngsi-ld:CommercialAggregation:AGR-0001",
  "hasAccessType": "Indoor",
  "hasCommercialSpaceStatus": "Active",
  "hasTerrace": [
    "urn:ngsi-ld:Terrace:TER-0001"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/CommercialSpace/context.jsonld"
  ]
}
```

</details>

#### CommercialSpace NGSI-LD normalized Example

Here is an example of a CommercialSpace in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "type": "CommercialSpace",
  "name": {
    "type": "Property",
    "value": "Cafetería Chamberí"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Property",
    "value": "COM-0001"
  },
  "belongsToCommercialAggregation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommercialAggregation:AGR-0001"
  },
  "hasAccessType": {
    "type": "Property",
    "value": "Indoor"
  },
  "hasCommercialSpaceStatus": {
    "type": "Property",
    "value": "Active"
  },
  "hasTerrace": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Terrace:TER-0001"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/CommercialSpace/context.jsonld"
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
