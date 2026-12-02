<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GeographicLocation
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute. (TM Forum TMF675 API GeographicLocation 4.0.0, Swagger definition GeographicLocation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:GeographicLocation:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GeographicLocation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:GeographicLocation:&lt;tmfId&gt;. Unique identifier of the geographic location. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/id](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/id)
- `href[string]`: An URI used to access to the geographic location resource. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/href](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/href)
- `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/name](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/name)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/@baseType](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/@schemaLocation](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'GeographicLocation' or a sub-class / extension name. The name of the GeoJSON structure used in the geometry attribute. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/@type](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/@type)
- `bbox[array]`: A bounding box array that contains the geometry. The axes order follows the axes order of the geometry. Model: [https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/bbox](https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/bbox)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfType`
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
GeographicLocation:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:GeographicLocation:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - GeographicLocation
      description: NGSI-LD Entity type. It must be equal to 'GeographicLocation'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:GeographicLocation:<tmfId>. Unique identifier of the geographic location
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/id
    href:
      type: string
      description: An URI used to access to the geographic location resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/href
    name:
      type: string
      description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/name
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/Place/properties/@schemaLocation
    tmfType:
      type: string
      enum:
      - GeoJsonPoint
      - GeoJsonMultiPoint
      - GeoJsonLineString
      - GeoJsonMultiLineString
      - GeoJsonPolygon
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''GeographicLocation'' or a sub-class / extension name. The name of the GeoJSON structure used in the geometry attribute'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/@type
    bbox:
      type: array
      items:
        type: number
      description: A bounding box array that contains the geometry. The axes order follows the axes order of the geometry
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF675_GeographicLocation/blob/fed0239d350d8080e0e9dfe8e488b01981d151f9/TMF675-GeographicLocation-v4.0.0.swagger.json#/definitions/GeographicLocation/properties/bbox
  type: object
  description: A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute. (TM Forum TMF675 API GeographicLocation 4.0.0, Swagger definition GeographicLocation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicLocation/schema.json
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

#### GeographicLocation NGSI-v2 key-values Example

Here is an example of a GeographicLocation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23",
  "type": "GeographicLocation",
  "tmfId": "6406d034-0000-4000-8000-9f32fc915b23",
  "tmfType": "GeoJsonPoint",
  "name": "Example GeographicLocation",
  "source": "Synthetic example generated from the TMF675 API GeographicLocation 4.0.0 Swagger schema (the specification has no example payload for GeographicLocation); values are placeholders, not real data."
}
```

</details>

#### GeographicLocation NGSI-v2 normalized Example

Here is an example of a GeographicLocation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23",
  "type": "GeographicLocation",
  "tmfId": {
    "type": "Text",
    "value": "6406d034-0000-4000-8000-9f32fc915b23"
  },
  "tmfType": {
    "type": "Text",
    "value": "GeoJsonPoint"
  },
  "name": {
    "type": "Text",
    "value": "Example GeographicLocation"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF675 API GeographicLocation 4.0.0 Swagger schema (the specification has no example payload for GeographicLocation); values are placeholders, not real data."
  }
}
```

</details>

#### GeographicLocation NGSI-LD key-values Example

Here is an example of a GeographicLocation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23",
  "type": "GeographicLocation",
  "tmfId": "6406d034-0000-4000-8000-9f32fc915b23",
  "tmfType": "GeoJsonPoint",
  "name": "Example GeographicLocation",
  "source": "Synthetic example generated from the TMF675 API GeographicLocation 4.0.0 Swagger schema (the specification has no example payload for GeographicLocation); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicLocation/context.jsonld"
  ]
}
```

</details>

#### GeographicLocation NGSI-LD normalized Example

Here is an example of a GeographicLocation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23",
  "type": "GeographicLocation",
  "tmfId": {
    "type": "Property",
    "value": "6406d034-0000-4000-8000-9f32fc915b23"
  },
  "tmfType": {
    "type": "Property",
    "value": "GeoJsonPoint"
  },
  "name": {
    "type": "Property",
    "value": "Example GeographicLocation"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF675 API GeographicLocation 4.0.0 Swagger schema (the specification has no example payload for GeographicLocation); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicLocation/context.jsonld"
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
