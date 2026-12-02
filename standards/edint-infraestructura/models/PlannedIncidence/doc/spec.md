<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PlannedIncidence
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Planned traffic incidence, can be recurrent or not (edinttrafico:PlannedIncidence, subclass of edinttrafico:Incidence and geosparql:Feature). Carries Incidence's own base properties (incidenceInSection, incidenceType, startDate, endDate, incidenceAttachment, numDirections) plus its own (expectedEndDate, isRecurrent, recurrence). Formerly excluded as part of an external-ontology traffic branch; now natively defined as of source ontology v0.2.1.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PlannedIncidence'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. Point providing the geographical position of the entity.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `incidenceInSection[uri]`: The StreetSection where the incidence takes place (edinttrafico:incidenceInSection).
- `incidenceType[uri]`: Type of incidence. The source ontology does not publish a controlled vocabulary for this yet (unlike e.g. Facility.infrastructureType); kept as a generic Relationship.
- `startDate[date-time]`: The start date and time of the incidence (edinttrafico:startDate, schema:startDate). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `endDate[date-time]`: The end date and time of the incidence (edinttrafico:endDate, schema:endDate). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `incidenceAttachment[uri]`: A document where more information about the incidence can be found (edinttrafico:incidenceAttachment).
- `numDirections[integer]`: Number of directions of traffic affected (edinttrafico:numDirections).
- `expectedEndDate[date-time]`: The expected end date and time of a planned incidence (edinttrafico:expectedEndDate).
- `isRecurrent[boolean]`: Whether the planned incidence is recurrent or not (edinttrafico:isRecurrent).
- `recurrence[string]`: Description of the recurrence pattern, e.g. an iCalendar RRULE or free text (edinttrafico:recurrence). The source ontology does not constrain the format.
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
PlannedIncidence:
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
      - PlannedIncidence
      description: NGSI-LD Entity type. It must be equal to 'PlannedIncidence'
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
    location:
      type: object
      description: Geojson reference to the item. Point providing the geographical position of the entity.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
          description: Coordinates of the Point, in WGS84 [longitude, latitude] order.
          x-ngsi:
            type: Property
      required:
      - type
      - coordinates
    incidenceInSection:
      type: string
      format: uri
      description: The StreetSection where the incidence takes place (edinttrafico:incidenceInSection).
      x-ngsi:
        type: Relationship
    incidenceType:
      type: string
      format: uri
      description: Type of incidence. The source ontology does not publish a controlled vocabulary for this yet (unlike e.g. Facility.infrastructureType); kept as a generic Relationship.
      x-ngsi:
        type: Relationship
    startDate:
      type: string
      format: date-time
      description: The start date and time of the incidence (edinttrafico:startDate, schema:startDate).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    endDate:
      type: string
      format: date-time
      description: The end date and time of the incidence (edinttrafico:endDate, schema:endDate).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    incidenceAttachment:
      type: string
      format: uri
      description: A document where more information about the incidence can be found (edinttrafico:incidenceAttachment).
      x-ngsi:
        type: Property
    numDirections:
      type: integer
      description: Number of directions of traffic affected (edinttrafico:numDirections).
      x-ngsi:
        type: Property
    expectedEndDate:
      type: string
      format: date-time
      description: The expected end date and time of a planned incidence (edinttrafico:expectedEndDate).
      x-ngsi:
        type: Property
    isRecurrent:
      type: boolean
      description: Whether the planned incidence is recurrent or not (edinttrafico:isRecurrent).
      x-ngsi:
        type: Property
    recurrence:
      type: string
      description: Description of the recurrence pattern, e.g. an iCalendar RRULE or free text (edinttrafico:recurrence). The source ontology does not constrain the format.
      x-ngsi:
        type: Property
  type: object
  description: Planned traffic incidence, can be recurrent or not (edinttrafico:PlannedIncidence, subclass of edinttrafico:Incidence and geosparql:Feature). Carries Incidence's own base properties (incidenceInSection, incidenceType, startDate, endDate, incidenceAttachment, numDirections) plus its own (expectedEndDate, isRecurrent, recurrence). Formerly excluded as part of an external-ontology traffic branch; now natively defined as of source ontology v0.2.1.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Traffic
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/PlannedIncidence/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-SA-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PlannedIncidence NGSI-v2 key-values Example

Here is an example of a PlannedIncidence in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedIncidence:2026-0142",
  "type": "PlannedIncidence",
  "incidenceInSection": "urn:ngsi-ld:StreetSection:M30-12500",
  "startDate": "2026-06-01T08:00:00Z",
  "numDirections": 1,
  "name": "Obras de repavimentación - Calle de Alcalá",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura",
  "endDate": "2026-06-15T18:00:00Z",
  "expectedEndDate": "2026-06-15T18:00:00Z",
  "isRecurrent": false
}
```

</details>

#### PlannedIncidence NGSI-v2 normalized Example

Here is an example of a PlannedIncidence in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedIncidence:2026-0142",
  "type": "PlannedIncidence",
  "incidenceInSection": {
    "type": "URL",
    "value": "urn:ngsi-ld:StreetSection:M30-12500"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-06-01T08:00:00Z"
  },
  "numDirections": {
    "type": "Number",
    "value": 1
  },
  "name": {
    "type": "Text",
    "value": "Obras de repavimentación - Calle de Alcalá"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura"
  },
  "endDate": {
    "type": "DateTime",
    "value": "2026-06-15T18:00:00Z"
  },
  "expectedEndDate": {
    "type": "DateTime",
    "value": "2026-06-15T18:00:00Z"
  },
  "isRecurrent": {
    "type": "Boolean",
    "value": false
  }
}
```

</details>

#### PlannedIncidence NGSI-LD key-values Example

Here is an example of a PlannedIncidence in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedIncidence:2026-0142",
  "type": "PlannedIncidence",
  "incidenceInSection": "urn:ngsi-ld:StreetSection:M30-12500",
  "startDate": "2026-06-01T08:00:00Z",
  "numDirections": 1,
  "name": "Obras de repavimentación - Calle de Alcalá",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura",
  "endDate": "2026-06-15T18:00:00Z",
  "expectedEndDate": "2026-06-15T18:00:00Z",
  "isRecurrent": false,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/PlannedIncidence/context.jsonld"
  ]
}
```

</details>

#### PlannedIncidence NGSI-LD normalized Example

Here is an example of a PlannedIncidence in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedIncidence:2026-0142",
  "type": "PlannedIncidence",
  "incidenceInSection": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:StreetSection:M30-12500"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-06-01T08:00:00Z"
  },
  "numDirections": {
    "type": "Property",
    "value": 1
  },
  "name": {
    "type": "Property",
    "value": "Obras de repavimentación - Calle de Alcalá"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-infraestructura"
  },
  "endDate": {
    "type": "Property",
    "value": "2026-06-15T18:00:00Z"
  },
  "expectedEndDate": {
    "type": "Property",
    "value": "2026-06-15T18:00:00Z"
  },
  "isRecurrent": {
    "type": "Property",
    "value": false
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/PlannedIncidence/context.jsonld"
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
