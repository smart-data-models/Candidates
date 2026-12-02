<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Journey
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/Journey. Trip that has been made by a waste collection vehicle in reality, following an itinerary, to collect waste from collection points and take it to a waste processing site. Subclass of saref:FeatureOfInterest directly (ETSI TS 103 410-2 clause 6.2.2.1.4); no location (not a geo:Feature, unlike Itinerary/RoadSegment).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Journey'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `followsItinerary[uri]`: A journey follows a defined itinerary. Links to an Itinerary entity. Model: [https://saref.etsi.org/saref4envi/followsItinerary](https://saref.etsi.org/saref4envi/followsItinerary)
- `isMadeBy[uri]`: A journey is made by one waste collection vehicle. Links to a WasteCollectionVehicle entity. Model: [https://saref.etsi.org/saref4envi/isMadeBy](https://saref.etsi.org/saref4envi/isMadeBy)
- `isMadeOn[date]`: A journey is made on a given date. (ontology restriction: maximum 1). Model: [https://saref.etsi.org/saref4envi/isMadeOn](https://saref.etsi.org/saref4envi/isMadeOn)
- `length[number]`: Length in distance of a journey or an itinerary. Unit: km. Model: [https://saref.etsi.org/saref4envi/Length](https://saref.etsi.org/saref4envi/Length)
- `duration[number]`: Duration in time of a journey. Unit: seconds; not fixed by the ontology. Model: [https://saref.etsi.org/saref4envi/Duration](https://saref.etsi.org/saref4envi/Duration)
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
Journey:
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
      - Journey
      description: NGSI-LD Entity type. It must be equal to 'Journey'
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
    followsItinerary:
      type: string
      format: uri
      description: A journey follows a defined itinerary. Links to an Itinerary entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/followsItinerary
    isMadeBy:
      type: string
      format: uri
      description: A journey is made by one waste collection vehicle. Links to a WasteCollectionVehicle entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isMadeBy
    isMadeOn:
      type: string
      format: date
      description: 'A journey is made on a given date. (ontology restriction: maximum 1).'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/isMadeOn
    length:
      type: number
      description: 'Length in distance of a journey or an itinerary. Unit: km.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Length
    duration:
      type: number
      description: 'Duration in time of a journey. Unit: seconds; not fixed by the ontology.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Duration
  type: object
  description: https://saref.etsi.org/saref4envi/Journey. Trip that has been made by a waste collection vehicle in reality, following an itinerary, to collect waste from collection points and take it to a waste processing site. Subclass of saref:FeatureOfInterest directly (ETSI TS 103 410-2 clause 6.2.2.1.4); no location (not a geo:Feature, unlike Itinerary/RoadSegment).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Journey/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Journey NGSI-v2 key-values Example

Here is an example of a Journey in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Journey:eixample-round-20261013",
  "type": "Journey",
  "dateCreated": "2026-10-13T05:00:00Z",
  "dateModified": "2026-10-13T11:00:00Z",
  "source": "https://example.org/waste-management/journeys/eixample-round-20261013",
  "dataProvider": "AjuntamentDeBarcelona",
  "followsItinerary": "urn:ngsi-ld:Itinerary:eixample-round-monday-am",
  "isMadeBy": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014",
  "isMadeOn": "2026-10-13",
  "length": 12.8,
  "duration": 5400
}
```

</details>

#### Journey NGSI-v2 normalized Example

Here is an example of a Journey in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Journey:eixample-round-20261013",
  "type": "Journey",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-13T05:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-13T11:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/journeys/eixample-round-20261013"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "followsItinerary": {
    "type": "URL",
    "value": "urn:ngsi-ld:Itinerary:eixample-round-monday-am"
  },
  "isMadeBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014"
  },
  "isMadeOn": {
    "type": "DateTime",
    "value": "2026-10-13"
  },
  "length": {
    "type": "Number",
    "value": 12.8
  },
  "duration": {
    "type": "Number",
    "value": 5400
  }
}
```

</details>

#### Journey NGSI-LD key-values Example

Here is an example of a Journey in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Journey:eixample-round-20261013",
  "type": "Journey",
  "dateCreated": "2026-10-13T05:00:00Z",
  "dateModified": "2026-10-13T11:00:00Z",
  "source": "https://example.org/waste-management/journeys/eixample-round-20261013",
  "dataProvider": "AjuntamentDeBarcelona",
  "followsItinerary": "urn:ngsi-ld:Itinerary:eixample-round-monday-am",
  "isMadeBy": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014",
  "isMadeOn": "2026-10-13",
  "length": 12.8,
  "duration": 5400,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Journey/context.jsonld"
  ]
}
```

</details>

#### Journey NGSI-LD normalized Example

Here is an example of a Journey in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Journey:eixample-round-20261013",
  "type": "Journey",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-13T05:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-13T11:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/journeys/eixample-round-20261013"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "followsItinerary": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Itinerary:eixample-round-monday-am"
  },
  "isMadeBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014"
  },
  "isMadeOn": {
    "type": "Property",
    "value": "2026-10-13"
  },
  "length": {
    "type": "Property",
    "value": 12.8
  },
  "duration": {
    "type": "Property",
    "value": 5400
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Journey/context.jsonld"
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
