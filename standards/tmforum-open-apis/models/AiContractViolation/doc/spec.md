<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AiContractViolation
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **AiContractViolation (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiContractViolation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AiContractViolation:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AiContractViolation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiContractViolation:&lt;tmfId&gt;. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/id](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/id)
- `href[string]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/href.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/href.)
- `date[date-time]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/date.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/date.)
- `aiContract[object]`: Entity reference schema to be use for all entityRef class. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/aiContract](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/aiContract)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the related entity.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/relatedParty](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/relatedParty)
- `violation[object]`: . Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/violation.](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/violation.)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `actualValue[string]`
  - `comment[string]`
  - `consequence[string]`
  - `operator[string]`
  - `referenceValue[string]`
  - `tolerance[string]`
  - `unit[string]`
  - `violationAverage[string]`
  - `attachment[object]`: Attachment reference. An attachment complements the description of an element (for instance a product) through video, pictures
  - `rule[object]`: Rule reference. Rule is a common pattern or Template for the SLA parameters, metrics, and thresholds
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@baseType](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@schemaLocation](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AiContractViolation' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@type](https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@type)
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
AiContractViolation:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AiContractViolation:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AiContractViolation
      description: NGSI-LD Entity type. It must be equal to 'AiContractViolation'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AiContractViolation:<tmfId>.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/id
    href:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/href.
    date:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/date.
    aiContract:
      type: object
      description: Entity reference schema to be use for all entityRef class.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/aiContract
      required:
      - id
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        name:
          type: string
          description: Name of the related entity.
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
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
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
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/relatedParty
    violation:
      type: object
      required:
      - actualValue
      - consequence
      - operator
      - referenceValue
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        actualValue:
          type: string
        comment:
          type: string
        consequence:
          type: string
        operator:
          type: string
        referenceValue:
          type: string
        tolerance:
          type: string
        unit:
          type: string
        violationAverage:
          type: string
        attachment:
          type: object
          description: Attachment reference. An attachment complements the description of an element (for instance a product) through video, pictures
          properties:
            id:
              type: string
              description: Unique-Identifier for this attachment
            href:
              type: string
              format: uri
              description: URL serving as reference for the attachment resource
            description:
              type: string
              description: A narrative text describing the content of the attachment
            name:
              type: string
              description: Name of the related entity.
            url:
              type: string
              format: uri
              description: Link to the attachment media/content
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
            '@referredType':
              type: string
              description: The actual type of the target instance when needed for disambiguation.
          required:
          - id
        rule:
          type: object
          description: Rule reference. Rule is a common pattern or Template for the SLA parameters, metrics, and thresholds
          properties:
            id:
              type: string
              description: unique identifier
            href:
              type: string
              format: uri
              description: Hyperlink reference
            name:
              type: string
              description: Name of the related entity.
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
            '@referredType':
              type: string
              description: The actual type of the target instance when needed for disambiguation.
          required:
          - id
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
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/violation.
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AiContractViolation'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF915_AIManagementSuite/blob/v4.0.0/TMF915-AIManagement-v4.0.0.swagger.json#/definitions/AiContractViolation/properties/@type
  type: object
  description: AiContractViolation (TM Forum TMF915 Ai Management 4.0.0, Swagger definition AiContractViolation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiContractViolation/schema.json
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

#### AiContractViolation NGSI-v2 key-values Example

Here is an example of a AiContractViolation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContractViolation:db7629d8-0000-4000-8000-a805cfa3f6e2",
  "type": "AiContractViolation",
  "tmfId": "db7629d8-0000-4000-8000-a805cfa3f6e2",
  "tmfType": "AiContractViolation",
  "date": "2026-01-15T10:00:00Z",
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContractViolation); values are placeholders, not real data."
}
```

</details>

#### AiContractViolation NGSI-v2 normalized Example

Here is an example of a AiContractViolation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContractViolation:db7629d8-0000-4000-8000-a805cfa3f6e2",
  "type": "AiContractViolation",
  "tmfId": {
    "type": "Text",
    "value": "db7629d8-0000-4000-8000-a805cfa3f6e2"
  },
  "tmfType": {
    "type": "Text",
    "value": "AiContractViolation"
  },
  "date": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContractViolation); values are placeholders, not real data."
  }
}
```

</details>

#### AiContractViolation NGSI-LD key-values Example

Here is an example of a AiContractViolation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContractViolation:db7629d8-0000-4000-8000-a805cfa3f6e2",
  "type": "AiContractViolation",
  "tmfId": "db7629d8-0000-4000-8000-a805cfa3f6e2",
  "tmfType": "AiContractViolation",
  "date": "2026-01-15T10:00:00Z",
  "source": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContractViolation); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiContractViolation/context.jsonld"
  ]
}
```

</details>

#### AiContractViolation NGSI-LD normalized Example

Here is an example of a AiContractViolation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AiContractViolation:db7629d8-0000-4000-8000-a805cfa3f6e2",
  "type": "AiContractViolation",
  "tmfId": {
    "type": "Property",
    "value": "db7629d8-0000-4000-8000-a805cfa3f6e2"
  },
  "tmfType": {
    "type": "Property",
    "value": "AiContractViolation"
  },
  "date": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF915 Ai Management 4.0.0 Swagger schema (the specification has no example payload for AiContractViolation); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AiContractViolation/context.jsonld"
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
