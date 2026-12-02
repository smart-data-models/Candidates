<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PerformanceIndicatorSpecification
=========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Holds the definition of the requested Performance indicator including: its name, value type, collection type, description and units. (TM Forum TMF628 Performance 4.0.0, Swagger definition PerformanceIndicatorSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PerformanceIndicatorSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PerformanceIndicatorSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PerformanceIndicatorSpecification:&lt;tmfId&gt;. A unique identifier for the PerformanceIndicatorSpecification. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/id](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/href](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/href)
- `derivationAlgorithm[string]`: A step-by-step procedure used to calculate the value of PerformanceIndicator. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/derivationAlgorithm](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/derivationAlgorithm)
- `derivationMethod[string]`: For simple calculations, the method used to calculate the value of a PerformanceIndicator, such as average, minimum, maximum, sum and so forth. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/derivationMethod](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/derivationMethod)
- `description[string]`: A narrative that explains in detail what the PerformanceIndicatorSpecification is. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/description](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/description)
- `indicatorCategory[string]`: A grouping or set of PerformanceIndicatorSpecifications that are classified together because of common characteristics, such as technology specific, service specific, or technology/service independent. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorCategory](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorCategory)
- `indicatorUnit[string]`: The unit by which the indicator is measured. For example, seconds, KBs, rate per second, etc. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorUnit](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorUnit)
- `name[string]`: A word, term, or phrase by which a PerformanceIndicatorSpecification is known and distinguished from other PerformanceIndicatorSpecifications. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/name](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/name)
- `perspective[string]`: The point of view for the PerformanceIndicatorSpecification, such as a single user instance or aggregation. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/perspective](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/perspective)
- `collectionType[string]`: The type of collection: gauge, cumulative,delta,discrete event,status inspection. Indicators can be produced using these methods. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/collectionType](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/collectionType)
- `indicatorType[string]`: A kind of value that the PerformanceIndicator can take; double float,int, string. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorType](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorType)
- `performanceIndicatorSpecRelationship[array]`: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/performanceIndicatorSpecRelationship](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/performanceIndicatorSpecRelationship)
- `validFor[object]`: The period of time during which the PerformanceIndicatorSpecification is applicable. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/validFor](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PerformanceIndicatorSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@type](https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@type)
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
PerformanceIndicatorSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PerformanceIndicatorSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PerformanceIndicatorSpecification
      description: NGSI-LD Entity type. It must be equal to 'PerformanceIndicatorSpecification'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PerformanceIndicatorSpecification:<tmfId>. A unique identifier for the PerformanceIndicatorSpecification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/href
    derivationAlgorithm:
      type: string
      description: A step-by-step procedure used to calculate the value of PerformanceIndicator.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/derivationAlgorithm
    derivationMethod:
      type: string
      description: For simple calculations, the method used to calculate the value of a PerformanceIndicator, such as average, minimum, maximum, sum and so forth.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/derivationMethod
    description:
      type: string
      description: A narrative that explains in detail what the PerformanceIndicatorSpecification is.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/description
    indicatorCategory:
      type: string
      description: A grouping or set of PerformanceIndicatorSpecifications that are classified together because of common characteristics, such as technology specific, service specific, or technology/service independent.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorCategory
    indicatorUnit:
      type: string
      description: The unit by which the indicator is measured. For example, seconds, KBs, rate per second, etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorUnit
    name:
      type: string
      description: A word, term, or phrase by which a PerformanceIndicatorSpecification is known and distinguished from other PerformanceIndicatorSpecifications.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/name
    perspective:
      type: string
      description: The point of view for the PerformanceIndicatorSpecification, such as a single user instance or aggregation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/perspective
    collectionType:
      type: string
      enum:
      - cumulative
      - delta
      - discrete_event
      - gauge
      - status_inspection
      description: 'The type of collection: gauge, cumulative,delta,discrete event,status inspection. Indicators can be produced using these methods.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/collectionType
    indicatorType:
      type: string
      enum:
      - string
      - int
      - float
      - double
      description: A kind of value that the PerformanceIndicator can take; double float,int, string.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/indicatorType
    performanceIndicatorSpecRelationship:
      type: array
      items:
        type: object
        description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
        required:
        - relationshipType
        - validFor
        properties:
          id:
            type: string
            description: Unique identifier of the target specification
          href:
            type: string
            description: Hyperlink reference to the target specification
          name:
            type: string
            description: Name of the targetcharacteristic
          relationshipType:
            type: string
          role:
            type: string
            description: The association role for this service specification
          validFor:
            type: object
            description: The period for which the performanceIndicatorSpecRelationship is valid
            properties:
              endDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format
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
      description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/performanceIndicatorSpecRelationship
    validFor:
      type: object
      description: The period of time during which the PerformanceIndicatorSpecification is applicable.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/validFor
      properties:
        endDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PerformanceIndicatorSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF628_Performance/blob/f958e5c2831aa61286e9356282cf451b16e7a5d2/TMF628-Performance-v4.0.0.swagger.json#/definitions/PerformanceIndicatorSpecification/properties/@type
  type: object
  description: 'Holds the definition of the requested Performance indicator including: its name, value type, collection type, description and units. (TM Forum TMF628 Performance 4.0.0, Swagger definition PerformanceIndicatorSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PerformanceIndicatorSpecification/schema.json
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

#### PerformanceIndicatorSpecification NGSI-v2 key-values Example

Here is an example of a PerformanceIndicatorSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b",
  "type": "PerformanceIndicatorSpecification",
  "tmfId": "f3581d98-0000-4000-8000-d841180e0d8b",
  "tmfType": "PerformanceIndicatorSpecification",
  "derivationAlgorithm": "example derivationAlgorithm",
  "derivationMethod": "example derivationMethod",
  "description": "Illustrative PerformanceIndicatorSpecification (synthetic example generated from the TMF628 schema).",
  "indicatorCategory": "example indicatorCategory",
  "indicatorUnit": "example indicatorUnit",
  "name": "Example PerformanceIndicatorSpecification",
  "perspective": "example perspective",
  "collectionType": "cumulative",
  "indicatorType": "string",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorSpecification); values are placeholders, not real data."
}
```

</details>

#### PerformanceIndicatorSpecification NGSI-v2 normalized Example

Here is an example of a PerformanceIndicatorSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b",
  "type": "PerformanceIndicatorSpecification",
  "tmfId": {
    "type": "Text",
    "value": "f3581d98-0000-4000-8000-d841180e0d8b"
  },
  "tmfType": {
    "type": "Text",
    "value": "PerformanceIndicatorSpecification"
  },
  "derivationAlgorithm": {
    "type": "Text",
    "value": "example derivationAlgorithm"
  },
  "derivationMethod": {
    "type": "Text",
    "value": "example derivationMethod"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative PerformanceIndicatorSpecification (synthetic example generated from the TMF628 schema)."
  },
  "indicatorCategory": {
    "type": "Text",
    "value": "example indicatorCategory"
  },
  "indicatorUnit": {
    "type": "Text",
    "value": "example indicatorUnit"
  },
  "name": {
    "type": "Text",
    "value": "Example PerformanceIndicatorSpecification"
  },
  "perspective": {
    "type": "Text",
    "value": "example perspective"
  },
  "collectionType": {
    "type": "Text",
    "value": "cumulative"
  },
  "indicatorType": {
    "type": "Text",
    "value": "string"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### PerformanceIndicatorSpecification NGSI-LD key-values Example

Here is an example of a PerformanceIndicatorSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b",
  "type": "PerformanceIndicatorSpecification",
  "tmfId": "f3581d98-0000-4000-8000-d841180e0d8b",
  "tmfType": "PerformanceIndicatorSpecification",
  "derivationAlgorithm": "example derivationAlgorithm",
  "derivationMethod": "example derivationMethod",
  "description": "Illustrative PerformanceIndicatorSpecification (synthetic example generated from the TMF628 schema).",
  "indicatorCategory": "example indicatorCategory",
  "indicatorUnit": "example indicatorUnit",
  "name": "Example PerformanceIndicatorSpecification",
  "perspective": "example perspective",
  "collectionType": "cumulative",
  "indicatorType": "string",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PerformanceIndicatorSpecification/context.jsonld"
  ]
}
```

</details>

#### PerformanceIndicatorSpecification NGSI-LD normalized Example

Here is an example of a PerformanceIndicatorSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PerformanceIndicatorSpecification:f3581d98-0000-4000-8000-d841180e0d8b",
  "type": "PerformanceIndicatorSpecification",
  "tmfId": {
    "type": "Property",
    "value": "f3581d98-0000-4000-8000-d841180e0d8b"
  },
  "tmfType": {
    "type": "Property",
    "value": "PerformanceIndicatorSpecification"
  },
  "derivationAlgorithm": {
    "type": "Property",
    "value": "example derivationAlgorithm"
  },
  "derivationMethod": {
    "type": "Property",
    "value": "example derivationMethod"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative PerformanceIndicatorSpecification (synthetic example generated from the TMF628 schema)."
  },
  "indicatorCategory": {
    "type": "Property",
    "value": "example indicatorCategory"
  },
  "indicatorUnit": {
    "type": "Property",
    "value": "example indicatorUnit"
  },
  "name": {
    "type": "Property",
    "value": "Example PerformanceIndicatorSpecification"
  },
  "perspective": {
    "type": "Property",
    "value": "example perspective"
  },
  "collectionType": {
    "type": "Property",
    "value": "cumulative"
  },
  "indicatorType": {
    "type": "Property",
    "value": "string"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF628 Performance 4.0.0 Swagger schema (the specification has no example payload for PerformanceIndicatorSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PerformanceIndicatorSpecification/context.jsonld"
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
