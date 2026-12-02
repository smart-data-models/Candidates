<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TrackingRecord
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Tracking records allow the tracking of modifications on the problem. The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records (TM Forum TMF628 Performance 4.0.0, Swagger definition TrackingRecord; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:TrackingRecord:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TrackingRecord'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TrackingRecord:&lt;tmfId&gt;. Identifier of the TrackingRecord. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/id](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/id)
- `description[string]`: Describes the action being done, such as: ack, clear. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/description](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/description)
- `systemId[string]`: Describes the system Id from which the action was done. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/systemId](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/systemId)
- `time[date-time]`: Describes the time at which the action was done. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/time](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/time)
- `user[string]`: Describes the user doing the action. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/user](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/user)
- `characteristic[array]`: A generic list of any type of elements. Used for vendor Extensions or loose element encapsulation from other namespaces. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/characteristic](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/characteristic)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@baseType](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@schemaLocation](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'TrackingRecord' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@type](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@type)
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
TrackingRecord:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:TrackingRecord:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - TrackingRecord
      description: NGSI-LD Entity type. It must be equal to 'TrackingRecord'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TrackingRecord:<tmfId>. Identifier of the TrackingRecord
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/id
    description:
      examples:
      - - acknowledge
        - clear
      type: string
      description: 'Describes the action being done, such as: ack, clear'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/description
    systemId:
      type: string
      description: Describes the system Id from which the action was done
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/systemId
    time:
      type: string
      format: date-time
      description: Describes the time at which the action was done
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/time
    user:
      type: string
      description: Describes the user doing the action
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/user
    characteristic:
      type: array
      items:
        type: object
        description: Describes a given characteristic of an object or entity through a name/value pair.
        required:
        - name
        - value
        properties:
          id:
            type: string
            description: Unique identifier of the characteristic
          name:
            type: string
            description: Name of the characteristic
          valueType:
            type: string
            description: Data type of the value of the characteristic
          characteristicRelationship:
            type: array
            items:
              type: object
              description: Another Characteristic that is related to the current Characteristic;
              properties:
                id:
                  type: string
                  description: Unique identifier of the characteristic
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                relationshipType:
                  type: string
                  description: The type of relationship
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
          value:
            description: The value of the characteristic
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
      description: A generic list of any type of elements. Used for vendor Extensions or loose element encapsulation from other namespaces
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/characteristic
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''TrackingRecord'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/TrackingRecord/properties/@type
  type: object
  description: Tracking records allow the tracking of modifications on the problem. The tracking records should not be embedded in the problem to allow retrieving the problem without the tracking records (TM Forum TMF628 Performance 4.0.0, Swagger definition TrackingRecord; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TrackingRecord/schema.json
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

#### TrackingRecord NGSI-v2 key-values Example

Here is an example of a TrackingRecord in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrackingRecord:17eb7b0c-0000-4000-8000-9b4d2f9833a3",
  "type": "TrackingRecord",
  "tmfId": "17eb7b0c-0000-4000-8000-9b4d2f9833a3",
  "tmfType": "TrackingRecord",
  "description": "Illustrative TrackingRecord (synthetic example generated from the TMF628 schema).",
  "systemId": "example systemId",
  "time": "2026-01-15T10:00:00Z",
  "user": "example user",
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for TrackingRecord); values are placeholders, not real data."
}
```

</details>

#### TrackingRecord NGSI-v2 normalized Example

Here is an example of a TrackingRecord in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrackingRecord:17eb7b0c-0000-4000-8000-9b4d2f9833a3",
  "type": "TrackingRecord",
  "tmfId": {
    "type": "Text",
    "value": "17eb7b0c-0000-4000-8000-9b4d2f9833a3"
  },
  "tmfType": {
    "type": "Text",
    "value": "TrackingRecord"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative TrackingRecord (synthetic example generated from the TMF628 schema)."
  },
  "systemId": {
    "type": "Text",
    "value": "example systemId"
  },
  "time": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "user": {
    "type": "Text",
    "value": "example user"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for TrackingRecord); values are placeholders, not real data."
  }
}
```

</details>

#### TrackingRecord NGSI-LD key-values Example

Here is an example of a TrackingRecord in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrackingRecord:17eb7b0c-0000-4000-8000-9b4d2f9833a3",
  "type": "TrackingRecord",
  "tmfId": "17eb7b0c-0000-4000-8000-9b4d2f9833a3",
  "tmfType": "TrackingRecord",
  "description": "Illustrative TrackingRecord (synthetic example generated from the TMF628 schema).",
  "systemId": "example systemId",
  "time": "2026-01-15T10:00:00Z",
  "user": "example user",
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for TrackingRecord); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TrackingRecord/context.jsonld"
  ]
}
```

</details>

#### TrackingRecord NGSI-LD normalized Example

Here is an example of a TrackingRecord in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TrackingRecord:17eb7b0c-0000-4000-8000-9b4d2f9833a3",
  "type": "TrackingRecord",
  "tmfId": {
    "type": "Property",
    "value": "17eb7b0c-0000-4000-8000-9b4d2f9833a3"
  },
  "tmfType": {
    "type": "Property",
    "value": "TrackingRecord"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative TrackingRecord (synthetic example generated from the TMF628 schema)."
  },
  "systemId": {
    "type": "Property",
    "value": "example systemId"
  },
  "time": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "user": {
    "type": "Property",
    "value": "example user"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for TrackingRecord); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TrackingRecord/context.jsonld"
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
