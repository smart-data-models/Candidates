<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PerformanceIndicatorGroupSpecification
==============================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **PerformanceIndicatorGroupSpecification (TM Forum TMF628 Performance 4.0.0, Swagger definition PerformanceIndicatorGroupSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PerformanceIndicatorGroupSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PerformanceIndicatorGroupSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PerformanceIndicatorGroupSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/id](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/href](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/href)
- `name[string]`: Name of Group specification. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/name](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/name)
- `performanceIndicatorSpecification[array]`: PerformanceIndicatorSpecification reference: A PerformanceIndicatorSpecification is a detailed description of a tangible or intangible object made available externally in the form of a PerformanceIndicatorSpecification to customers or other parties playing a party role. In TMF this is an array of PerformanceIndicatorSpecificationRef objects; here the NGSI-LD ids of the referenced PerformanceIndicatorSpecification entities (urn:ngsi-ld:PerformanceIndicatorSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/performanceIndicatorSpecification](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/performanceIndicatorSpecification)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PerformanceIndicatorGroupSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@type](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
- `performanceIndicatorSpecification`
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
PerformanceIndicatorGroupSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PerformanceIndicatorGroupSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PerformanceIndicatorGroupSpecification
      description: NGSI-LD Entity type. It must be equal to 'PerformanceIndicatorGroupSpecification'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PerformanceIndicatorGroupSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/href
    name:
      type: string
      description: Name of Group specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/name
    performanceIndicatorSpecification:
      type: array
      items:
        type: string
        format: uri
      description: 'PerformanceIndicatorSpecification reference: A PerformanceIndicatorSpecification is a detailed description of a tangible or intangible object made available externally in the form of a PerformanceIndicatorSpecification to customers or other parties playing a party role. In TMF this is an array of PerformanceIndicatorSpecificationRef objects; here the NGSI-LD ids of the referenced PerformanceIndicatorSpecification entities (urn:ngsi-ld:PerformanceIndicatorSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/performanceIndicatorSpecification
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PerformanceIndicatorGroupSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorGroupSpecification/properties/@type
  type: object
  description: PerformanceIndicatorGroupSpecification (TM Forum TMF628 Performance 4.0.0, Swagger definition PerformanceIndicatorGroupSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - name
  - performanceIndicatorSpecification
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PerformanceIndicatorGroupSpecification/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### PerformanceIndicatorGroupSpecification NGSI-v2 key-values Example

Here is an example of a PerformanceIndicatorGroupSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorGroupSpecification:e9d1a30d-0000-4000-8000-443ebed1cfe0",
  "type": "PerformanceIndicatorGroupSpecification",
  "tmfId": "e9d1a30d-0000-4000-8000-443ebed1cfe0",
  "tmfType": "PerformanceIndicatorGroupSpecification",
  "name": "Example PerformanceIndicatorGroupSpecification",
  "performanceIndicatorSpecification": [
    "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
  ],
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorGroupSpecification); values are placeholders, not real data."
}
```

</details>

#### PerformanceIndicatorGroupSpecification NGSI-v2 normalized Example

Here is an example of a PerformanceIndicatorGroupSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorGroupSpecification:e9d1a30d-0000-4000-8000-443ebed1cfe0",
  "type": "PerformanceIndicatorGroupSpecification",
  "tmfId": {
    "type": "Text",
    "value": "e9d1a30d-0000-4000-8000-443ebed1cfe0"
  },
  "tmfType": {
    "type": "Text",
    "value": "PerformanceIndicatorGroupSpecification"
  },
  "name": {
    "type": "Text",
    "value": "Example PerformanceIndicatorGroupSpecification"
  },
  "performanceIndicatorSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorGroupSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### PerformanceIndicatorGroupSpecification NGSI-LD key-values Example

Here is an example of a PerformanceIndicatorGroupSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorGroupSpecification:e9d1a30d-0000-4000-8000-443ebed1cfe0",
  "type": "PerformanceIndicatorGroupSpecification",
  "tmfId": "e9d1a30d-0000-4000-8000-443ebed1cfe0",
  "tmfType": "PerformanceIndicatorGroupSpecification",
  "name": "Example PerformanceIndicatorGroupSpecification",
  "performanceIndicatorSpecification": [
    "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
  ],
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorGroupSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PerformanceIndicatorGroupSpecification/context.jsonld"
  ]
}
```

</details>

#### PerformanceIndicatorGroupSpecification NGSI-LD normalized Example

Here is an example of a PerformanceIndicatorGroupSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorGroupSpecification:e9d1a30d-0000-4000-8000-443ebed1cfe0",
  "type": "PerformanceIndicatorGroupSpecification",
  "tmfId": {
    "type": "Property",
    "value": "e9d1a30d-0000-4000-8000-443ebed1cfe0"
  },
  "tmfType": {
    "type": "Property",
    "value": "PerformanceIndicatorGroupSpecification"
  },
  "name": {
    "type": "Property",
    "value": "Example PerformanceIndicatorGroupSpecification"
  },
  "performanceIndicatorSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorGroupSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PerformanceIndicatorGroupSpecification/context.jsonld"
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
