<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Occurrence
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4wear/Occurrence. The fact of something existing or being found in a place, detectable by wearables (ETSI TS 103 410-9 clause 4.2.5), e.g. a queue detected by a crowd-control wearable (TS 103 410-9 Figure 9's ex:ToiletsQueue). Kept as its own standalone entity -- unlike the WearableProperty/WearerProperty/BiometricProperty/ElectricalProperty/ElectricalSafetyProperty/EmissionProperty/EnvironmentProperty/EnvironmentalProperty/CrowdProperty grouping classes, which were flattened into attributes of WearableDevice/Wearer -- because an Occurrence has real identity and structure of its own (a detecting device, a place, a time) rather than being merely the domain of a named measurement-kind individual; SAREF4CITY's s4city:Event is a documented subclass of this same class for city-scale occurrences. A 'name' attribute (not itself declared by the ontology) is added for readability, mirroring the descriptive individual names used in the ontology's own examples (ex:ToiletsQueue).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Occurrence'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Short descriptive label for the occurrence, mirroring the ontology's own example individual names (e.g. ex:ToiletsQueue). Not itself an ontology-declared property.
- `isDetectedBy[array]`: Device(s) detecting this occurrence (s4wear:isDetectedBy). Links to one or more WearableDevice entities.
- `takesPlaceAt[object]`: The place where the occurrence takes place (s4wear:takesPlaceAt, range geosp:Feature). Model: [https://purl.org/geojson/vocab#Point](https://purl.org/geojson/vocab#Point)
  - `type[string]`
  - `coordinates[array]`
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
Occurrence:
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
      - Occurrence
      description: NGSI-LD Entity type. It must be equal to 'Occurrence'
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
    name:
      type: string
      description: Short descriptive label for the occurrence, mirroring the ontology's own example individual names (e.g. ex:ToiletsQueue). Not itself an ontology-declared property.
      x-ngsi:
        type: Property
    isDetectedBy:
      type: array
      items:
        type: string
        format: uri
      description: Device(s) detecting this occurrence (s4wear:isDetectedBy). Links to one or more WearableDevice entities.
      x-ngsi:
        type: Relationship
    takesPlaceAt:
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
      description: The place where the occurrence takes place (s4wear:takesPlaceAt, range geosp:Feature).
      x-ngsi:
        type: GeoProperty
        model: https://purl.org/geojson/vocab#Point
  type: object
  description: https://saref.etsi.org/saref4wear/Occurrence. The fact of something existing or being found in a place, detectable by wearables (ETSI TS 103 410-9 clause 4.2.5), e.g. a queue detected by a crowd-control wearable (TS 103 410-9 Figure 9's ex:ToiletsQueue). Kept as its own standalone entity -- unlike the WearableProperty/WearerProperty/BiometricProperty/ElectricalProperty/ElectricalSafetyProperty/EmissionProperty/EnvironmentProperty/EnvironmentalProperty/CrowdProperty grouping classes, which were flattened into attributes of WearableDevice/Wearer -- because an Occurrence has real identity and structure of its own (a detecting device, a place, a time) rather than being merely the domain of a named measurement-kind individual; SAREF4CITY's s4city:Event is a documented subclass of this same class for city-scale occurrences. A 'name' attribute (not itself declared by the ontology) is added for readability, mirroring the descriptive individual names used in the ontology's own examples (ex:ToiletsQueue).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WEAR,Wearables,Events
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/Occurrence/schema.json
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

#### Occurrence NGSI-v2 key-values Example

Here is an example of a Occurrence in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Occurrence:ToiletsQueue",
  "type": "Occurrence",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "name": "ToiletsQueue",
  "isDetectedBy": [
    "urn:ngsi-ld:WearableDevice:Receiver1"
  ],
  "takesPlaceAt": {
    "type": "Point",
    "coordinates": [
      13.405,
      52.52
    ]
  }
}
```

</details>

#### Occurrence NGSI-v2 normalized Example

Here is an example of a Occurrence in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Occurrence:ToiletsQueue",
  "type": "Occurrence",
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
  "name": {
    "type": "Text",
    "value": "ToiletsQueue"
  },
  "isDetectedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:WearableDevice:Receiver1"
    ]
  },
  "takesPlaceAt": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        13.405,
        52.52
      ]
    }
  }
}
```

</details>

#### Occurrence NGSI-LD key-values Example

Here is an example of a Occurrence in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Occurrence:ToiletsQueue",
  "type": "Occurrence",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "name": "ToiletsQueue",
  "isDetectedBy": [
    "urn:ngsi-ld:WearableDevice:Receiver1"
  ],
  "takesPlaceAt": {
    "type": "Point",
    "coordinates": [
      13.405,
      52.52
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/Occurrence/context.jsonld"
  ]
}
```

</details>

#### Occurrence NGSI-LD normalized Example

Here is an example of a Occurrence in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Occurrence:ToiletsQueue",
  "type": "Occurrence",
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
  "name": {
    "type": "Property",
    "value": "ToiletsQueue"
  },
  "isDetectedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:WearableDevice:Receiver1"
    ]
  },
  "takesPlaceAt": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        13.405,
        52.52
      ]
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/Occurrence/context.jsonld"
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
