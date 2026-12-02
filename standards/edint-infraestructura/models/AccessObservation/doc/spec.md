<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AccessObservation
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Observation carried out at any entrance to a municipal facility. This includes pedestrian or vehicle access (edintinf:AccessObservation, subclass of sosa:Observation).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AccessObservation'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `madeBySensor[uri]`: The AccessSensor that made this observation (sosa:madeBySensor).
- `featureOfInterest[uri]`: The entity whose quality was observed, typically the InfrastructureElement being accessed (sosa:hasFeatureOfInterest).
- `observedProperty[uri]`: The property that was observed (sosa:observedProperty).
- `result[*]`: The simple value of the observation (sosa:hasSimpleResult). The source ontology does not constrain its datatype; left permissive.
- `resultTime[date-time]`: Instant when the observation result was generated (sosa:resultTime). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `phenomenonTime[date-time]`: Instant or interval when the observed situation occurred (sosa:phenomenonTime, inherited from the SOSA vocabulary). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `vehicle[uri]`: The vehicle involved in this access observation, if any (edintinf:includesVehicle). 'Vehicle' is referenced but not defined by the source ontology.
- `violation[uri]`: The Violation this observation proves, if any (edintinf:provesViolation).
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
AccessObservation:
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
      - AccessObservation
      description: NGSI-LD Entity type. It must be equal to 'AccessObservation'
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
    madeBySensor:
      type: string
      format: uri
      description: The AccessSensor that made this observation (sosa:madeBySensor).
      x-ngsi:
        type: Relationship
    featureOfInterest:
      type: string
      format: uri
      description: The entity whose quality was observed, typically the InfrastructureElement being accessed (sosa:hasFeatureOfInterest).
      x-ngsi:
        type: Relationship
    observedProperty:
      type: string
      format: uri
      description: The property that was observed (sosa:observedProperty).
      x-ngsi:
        type: Relationship
    result:
      type:
      - string
      - number
      - boolean
      description: The simple value of the observation (sosa:hasSimpleResult). The source ontology does not constrain its datatype; left permissive.
      x-ngsi:
        type: Property
    resultTime:
      type: string
      description: Instant when the observation result was generated (sosa:resultTime).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
      format: date-time
    phenomenonTime:
      type: string
      description: Instant or interval when the observed situation occurred (sosa:phenomenonTime, inherited from the SOSA vocabulary).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
      format: date-time
    vehicle:
      type: string
      format: uri
      description: The vehicle involved in this access observation, if any (edintinf:includesVehicle). 'Vehicle' is referenced but not defined by the source ontology.
      x-ngsi:
        type: Relationship
    violation:
      type: string
      format: uri
      description: The Violation this observation proves, if any (edintinf:provesViolation).
      x-ngsi:
        type: Relationship
  type: object
  description: Observation carried out at any entrance to a municipal facility. This includes pedestrian or vehicle access (edintinf:AccessObservation, subclass of sosa:Observation).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/AccessObservation/schema.json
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

#### AccessObservation NGSI-v2 key-values Example

Here is an example of a AccessObservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessObservation:1398-20260130T091500",
  "type": "AccessObservation",
  "madeBySensor": "urn:ngsi-ld:AccessSensor:LPR-1398-01",
  "featureOfInterest": "urn:ngsi-ld:Facility:10047540",
  "observedProperty": "urn:ngsi-ld:ObservableProperty:VehicleAccessGranted",
  "result": true,
  "resultTime": "2026-01-30T09:15:00Z",
  "phenomenonTime": "2026-01-30T09:15:00Z",
  "vehicle": "urn:ngsi-ld:Vehicle:1234ABC"
}
```

</details>

#### AccessObservation NGSI-v2 normalized Example

Here is an example of a AccessObservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessObservation:1398-20260130T091500",
  "type": "AccessObservation",
  "madeBySensor": {
    "type": "URL",
    "value": "urn:ngsi-ld:AccessSensor:LPR-1398-01"
  },
  "featureOfInterest": {
    "type": "URL",
    "value": "urn:ngsi-ld:Facility:10047540"
  },
  "observedProperty": {
    "type": "URL",
    "value": "urn:ngsi-ld:ObservableProperty:VehicleAccessGranted"
  },
  "result": {
    "type": "Boolean",
    "value": true
  },
  "resultTime": {
    "type": "DateTime",
    "value": "2026-01-30T09:15:00Z"
  },
  "phenomenonTime": {
    "type": "DateTime",
    "value": "2026-01-30T09:15:00Z"
  },
  "vehicle": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:1234ABC"
  }
}
```

</details>

#### AccessObservation NGSI-LD key-values Example

Here is an example of a AccessObservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessObservation:1398-20260130T091500",
  "type": "AccessObservation",
  "madeBySensor": "urn:ngsi-ld:AccessSensor:LPR-1398-01",
  "featureOfInterest": "urn:ngsi-ld:Facility:10047540",
  "observedProperty": "urn:ngsi-ld:ObservableProperty:VehicleAccessGranted",
  "result": true,
  "resultTime": "2026-01-30T09:15:00Z",
  "phenomenonTime": "2026-01-30T09:15:00Z",
  "vehicle": "urn:ngsi-ld:Vehicle:1234ABC",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/AccessObservation/context.jsonld"
  ]
}
```

</details>

#### AccessObservation NGSI-LD normalized Example

Here is an example of a AccessObservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AccessObservation:1398-20260130T091500",
  "type": "AccessObservation",
  "madeBySensor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AccessSensor:LPR-1398-01"
  },
  "featureOfInterest": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Facility:10047540"
  },
  "observedProperty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ObservableProperty:VehicleAccessGranted"
  },
  "result": {
    "type": "Property",
    "value": true
  },
  "resultTime": {
    "type": "Property",
    "value": "2026-01-30T09:15:00Z"
  },
  "phenomenonTime": {
    "type": "Property",
    "value": "2026-01-30T09:15:00Z"
  },
  "vehicle": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:1234ABC"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/AccessObservation/context.jsonld"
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
