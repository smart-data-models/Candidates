<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ClusterLeave
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Describes the act of a VRU cluster participant carrying out a procedure to leave a VRU cluster (s4auto:ClusterLeave, subclass of saref:ProcedureExecution). Linked to the cluster via saref:targets; saref:resultTime indicates the time of leaving and saref:hasResult the reason.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ClusterLeave'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. WGS84 position, modeling s4auto:Position / s4auto:GeoPosition.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `vru[uri]`: The VulnerableRoadUser that left the cluster (saref:madeBy).
- `cluster[uri]`: The VRUCluster that was left (saref:targets).
- `dateLeft[date-time]`: Time at which the VRU left the cluster (saref:resultTime). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `reason[string]`: Reason why the participant left the cluster (saref:hasResult, s4auto:ClusterLeaveReason_*).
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
ClusterLeave:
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
      - ClusterLeave
      description: NGSI-LD Entity type. It must be equal to 'ClusterLeave'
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
      description: Geojson reference to the item. WGS84 position, modeling s4auto:Position / s4auto:GeoPosition.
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
    vru:
      type: string
      format: uri
      description: The VulnerableRoadUser that left the cluster (saref:madeBy).
      x-ngsi:
        type: Relationship
    cluster:
      type: string
      format: uri
      description: The VRUCluster that was left (saref:targets).
      x-ngsi:
        type: Relationship
    dateLeft:
      type: string
      format: date-time
      description: Time at which the VRU left the cluster (saref:resultTime).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    reason:
      type: string
      enum:
      - clusterLeaderLost
      - clusterDisbandedByLeader
      - outOfClusterBoundingBox
      - outOfClusterSpeedRange
      - joiningAnotherCluster
      - cancelledJoin
      - failedJoin
      - safetyCondition
      description: Reason why the participant left the cluster (saref:hasResult, s4auto:ClusterLeaveReason_*).
      x-ngsi:
        type: Property
  type: object
  description: Describes the act of a VRU cluster participant carrying out a procedure to leave a VRU cluster (s4auto:ClusterLeave, subclass of saref:ProcedureExecution). Linked to the cluster via saref:targets; saref:resultTime indicates the time of leaving and saref:hasResult the reason.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/ClusterLeave/schema.json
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

#### ClusterLeave NGSI-v2 key-values Example

Here is an example of a ClusterLeave in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ClusterLeave:example001",
  "type": "ClusterLeave",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1746,
      41.3857
    ]
  },
  "vru": "urn:ngsi-ld:VulnerableRoadUser:cyclist-group-02",
  "cluster": "urn:ngsi-ld:VRUCluster:c001",
  "dateLeft": "2026-10-14T08:50:00Z",
  "reason": "outOfClusterSpeedRange"
}
```

</details>

#### ClusterLeave NGSI-v2 normalized Example

Here is an example of a ClusterLeave in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ClusterLeave:example001",
  "type": "ClusterLeave",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1746,
        41.3857
      ]
    }
  },
  "vru": {
    "type": "URL",
    "value": "urn:ngsi-ld:VulnerableRoadUser:cyclist-group-02"
  },
  "cluster": {
    "type": "URL",
    "value": "urn:ngsi-ld:VRUCluster:c001"
  },
  "dateLeft": {
    "type": "DateTime",
    "value": "2026-10-14T08:50:00Z"
  },
  "reason": {
    "type": "Text",
    "value": "outOfClusterSpeedRange"
  }
}
```

</details>

#### ClusterLeave NGSI-LD key-values Example

Here is an example of a ClusterLeave in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ClusterLeave:example001",
  "type": "ClusterLeave",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1746,
      41.3857
    ]
  },
  "vru": "urn:ngsi-ld:VulnerableRoadUser:cyclist-group-02",
  "cluster": "urn:ngsi-ld:VRUCluster:c001",
  "dateLeft": "2026-10-14T08:50:00Z",
  "reason": "outOfClusterSpeedRange",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/ClusterLeave/context.jsonld"
  ]
}
```

</details>

#### ClusterLeave NGSI-LD normalized Example

Here is an example of a ClusterLeave in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ClusterLeave:example001",
  "type": "ClusterLeave",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1746,
        41.3857
      ]
    }
  },
  "vru": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VulnerableRoadUser:cyclist-group-02"
  },
  "cluster": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VRUCluster:c001"
  },
  "dateLeft": {
    "type": "Property",
    "value": "2026-10-14T08:50:00Z"
  },
  "reason": {
    "type": "Property",
    "value": "outOfClusterSpeedRange"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/ClusterLeave/context.jsonld"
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
