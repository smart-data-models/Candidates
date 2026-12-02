<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Wearer
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4wear/Wearer. Any living organism that is sensed by a wearable device. Subclass of geo:SpatialObject and (LivingOrganism and isSensedBy some WearableDevice) per the SAREF4WEAR ontology (ETSI TS 103 410-9 clause 4.2.2). The ontology's WearerProperty/BiometricProperty grouping classes are not modelled as separate top-level entities: per explicit translation instruction, their named-individual measurement kinds (HeartRate, WearerTemperature) become directly-named open-vocabulary attributes on this entity instead -- see standard-metadata.yaml for the full rationale. The ontology itself notes (clause 4.2.6) that its list of named Property individuals 'does not aim to be exhaustive but to reflect the potential use of the ontology' (e.g. TS 103 410-9 Figure 8 instantiates an ad hoc ex:OxygenSaturation BiometricProperty not in the fixed individuals list), confirming this is meant as an open, extensible vocabulary rather than a closed enumeration.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Wearer'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Current geolocation of the wearer (it is a geo:SpatialObject). Model: [https://purl.org/geojson/vocab#Point](https://purl.org/geojson/vocab#Point)
  - `type[string]`
  - `coordinates[array]`
- `isSensedBy[array]`: Wearable device(s) sensing this wearer; definitional for the Wearer class (s4wear:isSensedBy). Links to one or more WearableDevice entities.
- `isActedBy[array]`: Device(s) that can act upon this wearer, e.g. a haptic/vibration actuator (s4wear:isActedBy; declared in TS 103 410-9 Table 2, not yet in the published ttl). Links to one or more WearableDevice entities.
- `meansOfTransport[string]`: Means of transport the wearer is currently using, if the wearable is placed on one (s4wear:meansOfTransport), e.g. 'bicycle', 'car', 'on foot'.
- `wearerAgeRange[string]`: Age range of the wearer (s4wear:wearerAgeRange in the published ontology; the normative text's Table 3 calls the same property 'wearerRangeAge' -- both names are documented here as a known source inconsistency), e.g. '18-25', '65+'.
- `wearerStatus[string]`: Status of the wearer (s4wear:wearerStatus). The ontology notes this 'could be a value extracted from a closed list of alternatives' without specifying one; treated here as an open vocabulary string, e.g. 'active', 'resting', 'alert'.
- `heartRate[number]`: Heart rate of the wearer, in beats per minute. Open-vocabulary value standing in for the s4wear:HeartRate (BiometricProperty) named individual.
- `wearerTemperature[number]`: Body temperature of the wearer, in degrees Celsius. Open-vocabulary value standing in for the s4wear:WearerTemperature (BiometricProperty) named individual.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `isSensedBy`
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
Wearer:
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
      - Wearer
      description: NGSI-LD Entity type. It must be equal to 'Wearer'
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
    location:
      type: object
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
      description: Current geolocation of the wearer (it is a geo:SpatialObject).
      x-ngsi:
        type: GeoProperty
        model: https://purl.org/geojson/vocab#Point
    isSensedBy:
      type: array
      items:
        type: string
        format: uri
      description: Wearable device(s) sensing this wearer; definitional for the Wearer class (s4wear:isSensedBy). Links to one or more WearableDevice entities.
      x-ngsi:
        type: Relationship
    isActedBy:
      type: array
      items:
        type: string
        format: uri
      description: Device(s) that can act upon this wearer, e.g. a haptic/vibration actuator (s4wear:isActedBy; declared in TS 103 410-9 Table 2, not yet in the published ttl). Links to one or more WearableDevice entities.
      x-ngsi:
        type: Relationship
    meansOfTransport:
      type: string
      description: Means of transport the wearer is currently using, if the wearable is placed on one (s4wear:meansOfTransport), e.g. 'bicycle', 'car', 'on foot'.
      x-ngsi:
        type: Property
    wearerAgeRange:
      type: string
      description: Age range of the wearer (s4wear:wearerAgeRange in the published ontology; the normative text's Table 3 calls the same property 'wearerRangeAge' -- both names are documented here as a known source inconsistency), e.g. '18-25', '65+'.
      x-ngsi:
        type: Property
    wearerStatus:
      type: string
      description: Status of the wearer (s4wear:wearerStatus). The ontology notes this 'could be a value extracted from a closed list of alternatives' without specifying one; treated here as an open vocabulary string, e.g. 'active', 'resting', 'alert'.
      x-ngsi:
        type: Property
    heartRate:
      type: number
      description: Heart rate of the wearer, in beats per minute. Open-vocabulary value standing in for the s4wear:HeartRate (BiometricProperty) named individual.
      x-ngsi:
        type: Property
    wearerTemperature:
      type: number
      description: Body temperature of the wearer, in degrees Celsius. Open-vocabulary value standing in for the s4wear:WearerTemperature (BiometricProperty) named individual.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4wear/Wearer. Any living organism that is sensed by a wearable device. Subclass of geo:SpatialObject and (LivingOrganism and isSensedBy some WearableDevice) per the SAREF4WEAR ontology (ETSI TS 103 410-9 clause 4.2.2). The ontology''s WearerProperty/BiometricProperty grouping classes are not modelled as separate top-level entities: per explicit translation instruction, their named-individual measurement kinds (HeartRate, WearerTemperature) become directly-named open-vocabulary attributes on this entity instead -- see standard-metadata.yaml for the full rationale. The ontology itself notes (clause 4.2.6) that its list of named Property individuals ''does not aim to be exhaustive but to reflect the potential use of the ontology'' (e.g. TS 103 410-9 Figure 8 instantiates an ad hoc ex:OxygenSaturation BiometricProperty not in the fixed individuals list), confirming this is meant as an open, extensible vocabulary rather than a closed enumeration.'
  required:
  - id
  - type
  - isSensedBy
  x-version: 0.0.1
  x-model-tags: SAREF4WEAR,Wearables,eHealth
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/Wearer/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Wearer NGSI-v2 key-values Example

Here is an example of a Wearer in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wearer:Runner1",
  "type": "Wearer",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "location": {
    "type": "Point",
    "coordinates": [
      9.195,
      45.47
    ]
  },
  "isSensedBy": [
    "urn:ngsi-ld:WearableDevice:Garmin745XT"
  ],
  "meansOfTransport": "on foot",
  "wearerAgeRange": "26-35",
  "wearerStatus": "active",
  "heartRate": 145,
  "wearerTemperature": 37.1
}
```

</details>

#### Wearer NGSI-v2 normalized Example

Here is an example of a Wearer in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wearer:Runner1",
  "type": "Wearer",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4wear/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4WEAR"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        9.195,
        45.47
      ]
    }
  },
  "isSensedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:WearableDevice:Garmin745XT"
    ]
  },
  "meansOfTransport": {
    "type": "Text",
    "value": "on foot"
  },
  "wearerAgeRange": {
    "type": "Text",
    "value": "26-35"
  },
  "wearerStatus": {
    "type": "Text",
    "value": "active"
  },
  "heartRate": {
    "type": "Number",
    "value": 145
  },
  "wearerTemperature": {
    "type": "Number",
    "value": 37.1
  }
}
```

</details>

#### Wearer NGSI-LD key-values Example

Here is an example of a Wearer in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wearer:Runner1",
  "type": "Wearer",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "location": {
    "type": "Point",
    "coordinates": [
      9.195,
      45.47
    ]
  },
  "isSensedBy": [
    "urn:ngsi-ld:WearableDevice:Garmin745XT"
  ],
  "meansOfTransport": "on foot",
  "wearerAgeRange": "26-35",
  "wearerStatus": "active",
  "heartRate": 145,
  "wearerTemperature": 37.1,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/Wearer/context.jsonld"
  ]
}
```

</details>

#### Wearer NGSI-LD normalized Example

Here is an example of a Wearer in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wearer:Runner1",
  "type": "Wearer",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4wear/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4WEAR"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        9.195,
        45.47
      ]
    }
  },
  "isSensedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:WearableDevice:Garmin745XT"
    ]
  },
  "meansOfTransport": {
    "type": "Property",
    "value": "on foot"
  },
  "wearerAgeRange": {
    "type": "Property",
    "value": "26-35"
  },
  "wearerStatus": {
    "type": "Property",
    "value": "active"
  },
  "heartRate": {
    "type": "Property",
    "value": 145
  },
  "wearerTemperature": {
    "type": "Property",
    "value": 37.1
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/Wearer/context.jsonld"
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
