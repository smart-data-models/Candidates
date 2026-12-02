<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TrafficEventCause
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Class of concepts describing traffic event causes (s4auto:TrafficEventCause, subclass of skos:Concept; adapted from ETSI TS 102 894-2 CauseCodeChoice/SubCauseCode). The vocabulary is large (161 named individuals in the v2.1.1 ontology: 20 top-level causes, each with several narrower sub-causes) and open-ended, so it is modeled here as an open/enumerated string rather than as ~160 separate data models (see translation notes). The 20 top-level causes are: TrafficCondition, Accident, Roadworks, Impassability, Aquaplaning, HumanPresenceOnTheRoad, WrongWayDriving, RescueAndRecoveryWorkInProgress, Violence, SlowVehicle, DangerousEndOfQueue, VehicleBreakdown, PostCrash, HumanProblem, StationaryVehicle, EmergencyVehicleApproaching, CollisionRisk, SignalViolation, DangerousSituation, RailwayLevelCrossing. Narrower causes follow the naming pattern '&lt;TopLevelCause&gt;_&lt;narrowerCause&gt;', e.g. 'Accident_accidentInvolvingBus' or 'TrafficCondition_trafficJamIncreasing'; see the full ETSI TS 103 410-7 / TS 102 894-2 specification for the exhaustive list.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TrafficEventCause'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `category[string]`: The top-level traffic event cause category this concept belongs to (or equals, if this is itself a top-level cause).
- `causeCode[string]`: The specific (possibly narrower) traffic event cause term, e.g. 'Accident' or 'Accident_accidentInvolvingBus'. Open vocabulary; not exhaustively enumerated here (161 named individuals in the source ontology).
- `broaderCause[uri]`: The broader/parent TrafficEventCause concept, if this is a narrower cause (skos:broader).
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
TrafficEventCause:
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
      - TrafficEventCause
      description: NGSI-LD Entity type. It must be equal to 'TrafficEventCause'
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
    category:
      type: string
      enum:
      - TrafficCondition
      - Accident
      - Roadworks
      - Impassability
      - Aquaplaning
      - HumanPresenceOnTheRoad
      - WrongWayDriving
      - RescueAndRecoveryWorkInProgress
      - Violence
      - SlowVehicle
      - DangerousEndOfQueue
      - VehicleBreakdown
      - PostCrash
      - HumanProblem
      - StationaryVehicle
      - EmergencyVehicleApproaching
      - CollisionRisk
      - SignalViolation
      - DangerousSituation
      - RailwayLevelCrossing
      description: The top-level traffic event cause category this concept belongs to (or equals, if this is itself a top-level cause).
      x-ngsi:
        type: Property
    causeCode:
      type: string
      description: The specific (possibly narrower) traffic event cause term, e.g. 'Accident' or 'Accident_accidentInvolvingBus'. Open vocabulary; not exhaustively enumerated here (161 named individuals in the source ontology).
      x-ngsi:
        type: Property
    broaderCause:
      type: string
      format: uri
      description: The broader/parent TrafficEventCause concept, if this is a narrower cause (skos:broader).
      x-ngsi:
        type: Relationship
  type: object
  description: 'Class of concepts describing traffic event causes (s4auto:TrafficEventCause, subclass of skos:Concept; adapted from ETSI TS 102 894-2 CauseCodeChoice/SubCauseCode). The vocabulary is large (161 named individuals in the v2.1.1 ontology: 20 top-level causes, each with several narrower sub-causes) and open-ended, so it is modeled here as an open/enumerated string rather than as ~160 separate data models (see translation notes). The 20 top-level causes are: TrafficCondition, Accident, Roadworks, Impassability, Aquaplaning, HumanPresenceOnTheRoad, WrongWayDriving, RescueAndRecoveryWorkInProgress, Violence, SlowVehicle, DangerousEndOfQueue, VehicleBreakdown, PostCrash, HumanProblem, StationaryVehicle, EmergencyVehicleApproaching, CollisionRisk, SignalViolation, DangerousSituation, RailwayLevelCrossing. Narrower causes follow the naming pattern ''<TopLevelCause>_<narrowerCause>'', e.g. ''Accident_accidentInvolvingBus'' or ''TrafficCondition_trafficJamIncreasing''; see the full ETSI TS 103 410-7 / TS 102 894-2 specification for the exhaustive list.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/TrafficEventCause/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### TrafficEventCause NGSI-v2 key-values Example

Here is an example of a TrafficEventCause in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventCause:example001",
  "type": "TrafficEventCause",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "name": "Accident",
  "category": "Accident",
  "causeCode": "Accident",
  "description": "In case the type of event is a road accident."
}
```

</details>

#### TrafficEventCause NGSI-v2 normalized Example

Here is an example of a TrafficEventCause in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventCause:example001",
  "type": "TrafficEventCause",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "name": {
    "type": "Text",
    "value": "Accident"
  },
  "category": {
    "type": "Text",
    "value": "Accident"
  },
  "causeCode": {
    "type": "Text",
    "value": "Accident"
  },
  "description": {
    "type": "Text",
    "value": "In case the type of event is a road accident."
  }
}
```

</details>

#### TrafficEventCause NGSI-LD key-values Example

Here is an example of a TrafficEventCause in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventCause:example001",
  "type": "TrafficEventCause",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "name": "Accident",
  "category": "Accident",
  "causeCode": "Accident",
  "description": "In case the type of event is a road accident.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/TrafficEventCause/context.jsonld"
  ]
}
```

</details>

#### TrafficEventCause NGSI-LD normalized Example

Here is an example of a TrafficEventCause in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrafficEventCause:example001",
  "type": "TrafficEventCause",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "name": {
    "type": "Property",
    "value": "Accident"
  },
  "category": {
    "type": "Property",
    "value": "Accident"
  },
  "causeCode": {
    "type": "Property",
    "value": "Accident"
  },
  "description": {
    "type": "Property",
    "value": "In case the type of event is a road accident."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/TrafficEventCause/context.jsonld"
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
