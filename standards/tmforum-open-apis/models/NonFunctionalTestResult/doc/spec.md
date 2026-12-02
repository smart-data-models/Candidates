<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: NonFunctionalTestResult
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A managed non-functional test result resource (TM Forum TMF707 Test Result 4.0.0, Swagger definition NonFunctionalTestResult; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:NonFunctionalTestResult:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'NonFunctionalTestResult'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:NonFunctionalTestResult:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/id](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/href](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/href)
- `nonFunctionalTestResultDefinition[object]`: Non-functional test result definition. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/nonFunctionalTestResultDefinition](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/nonFunctionalTestResultDefinition)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `attachmentType[string]`: Attachment type such as video, picture
  - `content[base64]`: The actual contents of the attachment object, if embedded, encoded as base64
  - `description[string]`: A narrative text describing the content of the attachment
  - `mimeType[string]`: Attachment mime type such as extension file for video, picture and document
  - `name[string]`: The name of the attachment
  - `url[uri]`: Uniform Resource Locator, is a web page address (a subset of URI)
  - `size[object]`: The size of the attachment.
  - `validFor[object]`: The period of time for which the attachment is valid
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `testExecution[uri]`: In TMF this is a NonFunctionalTestExecutionRefOrValue object; here the NGSI-LD id of the referenced NonFunctionalTestExecution entity (urn:ngsi-ld:NonFunctionalTestExecution:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/testExecution](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/testExecution)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@baseType](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@schemaLocation](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'NonFunctionalTestResult' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@type](https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `nonFunctionalTestResultDefinition`
- `testExecution`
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
NonFunctionalTestResult:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:NonFunctionalTestResult:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - NonFunctionalTestResult
      description: NGSI-LD Entity type. It must be equal to 'NonFunctionalTestResult'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:NonFunctionalTestResult:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/href
    nonFunctionalTestResultDefinition:
      type: object
      description: Non-functional test result definition
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/nonFunctionalTestResultDefinition
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        attachmentType:
          examples:
          - video
          type: string
          description: Attachment type such as video, picture
        content:
          type: string
          format: base64
          description: The actual contents of the attachment object, if embedded, encoded as base64
        description:
          examples:
          - Photograph of the Product
          type: string
          description: A narrative text describing the content of the attachment
        mimeType:
          type: string
          description: Attachment mime type such as extension file for video, picture and document
        name:
          type: string
          description: The name of the attachment
        url:
          examples:
          - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
          type: string
          format: uri
          description: Uniform Resource Locator, is a web page address (a subset of URI)
        size:
          type: object
          description: The size of the attachment.
          properties:
            amount:
              default: 1
              type: number
              format: float
              description: Numeric value in a given unit
            units:
              type: string
              description: Unit
        validFor:
          type: object
          description: The period of time for which the attachment is valid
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
    testExecution:
      type: string
      format: uri
      description: In TMF this is a NonFunctionalTestExecutionRefOrValue object; here the NGSI-LD id of the referenced NonFunctionalTestExecution entity (urn:ngsi-ld:NonFunctionalTestExecution:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/testExecution
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''NonFunctionalTestResult'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF707_TestResult/blob/v4.0.0/TMF707-TestResult-v4.0.0.swagger.json#/definitions/NonFunctionalTestResult/properties/@type
  type: object
  description: A managed non-functional test result resource (TM Forum TMF707 Test Result 4.0.0, Swagger definition NonFunctionalTestResult; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - nonFunctionalTestResultDefinition
  - testExecution
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/NonFunctionalTestResult/schema.json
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

#### NonFunctionalTestResult NGSI-v2 key-values Example

Here is an example of a NonFunctionalTestResult in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NonFunctionalTestResult:5de8f47c-0000-4000-8000-f3ff615ec4ae",
  "type": "NonFunctionalTestResult",
  "tmfId": "5de8f47c-0000-4000-8000-f3ff615ec4ae",
  "tmfType": "NonFunctionalTestResult",
  "nonFunctionalTestResultDefinition": {
    "id": "1",
    "name": "example name",
    "validFor": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    },
    "@type": "NonFunctionalTestResultDefinition"
  },
  "testExecution": "urn:ngsi-ld:NonFunctionalTestExecution:aa57798c-0000-4000-8000-8e31b22dbd7c",
  "source": "Synthetic example generated from the TMF707 Test Result 4.0.0 Swagger schema (the specification has no example payload for NonFunctionalTestResult); values are placeholders, not real data."
}
```

</details>

#### NonFunctionalTestResult NGSI-v2 normalized Example

Here is an example of a NonFunctionalTestResult in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NonFunctionalTestResult:5de8f47c-0000-4000-8000-f3ff615ec4ae",
  "type": "NonFunctionalTestResult",
  "tmfId": {
    "type": "Text",
    "value": "5de8f47c-0000-4000-8000-f3ff615ec4ae"
  },
  "tmfType": {
    "type": "Text",
    "value": "NonFunctionalTestResult"
  },
  "nonFunctionalTestResultDefinition": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "name": "example name",
      "validFor": {
        "endDateTime": "1985-04-12T23:20:50.52Z",
        "startDateTime": "1985-04-12T23:20:50.52Z"
      },
      "@type": "NonFunctionalTestResultDefinition"
    }
  },
  "testExecution": {
    "type": "URL",
    "value": "urn:ngsi-ld:NonFunctionalTestExecution:aa57798c-0000-4000-8000-8e31b22dbd7c"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF707 Test Result 4.0.0 Swagger schema (the specification has no example payload for NonFunctionalTestResult); values are placeholders, not real data."
  }
}
```

</details>

#### NonFunctionalTestResult NGSI-LD key-values Example

Here is an example of a NonFunctionalTestResult in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NonFunctionalTestResult:5de8f47c-0000-4000-8000-f3ff615ec4ae",
  "type": "NonFunctionalTestResult",
  "tmfId": "5de8f47c-0000-4000-8000-f3ff615ec4ae",
  "tmfType": "NonFunctionalTestResult",
  "nonFunctionalTestResultDefinition": {
    "id": "1",
    "name": "example name",
    "validFor": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    },
    "@type": "NonFunctionalTestResultDefinition"
  },
  "testExecution": "urn:ngsi-ld:NonFunctionalTestExecution:aa57798c-0000-4000-8000-8e31b22dbd7c",
  "source": "Synthetic example generated from the TMF707 Test Result 4.0.0 Swagger schema (the specification has no example payload for NonFunctionalTestResult); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/NonFunctionalTestResult/context.jsonld"
  ]
}
```

</details>

#### NonFunctionalTestResult NGSI-LD normalized Example

Here is an example of a NonFunctionalTestResult in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NonFunctionalTestResult:5de8f47c-0000-4000-8000-f3ff615ec4ae",
  "type": "NonFunctionalTestResult",
  "tmfId": {
    "type": "Property",
    "value": "5de8f47c-0000-4000-8000-f3ff615ec4ae"
  },
  "tmfType": {
    "type": "Property",
    "value": "NonFunctionalTestResult"
  },
  "nonFunctionalTestResultDefinition": {
    "type": "Property",
    "value": {
      "id": "1",
      "name": "example name",
      "validFor": {
        "endDateTime": "1985-04-12T23:20:50.52Z",
        "startDateTime": "1985-04-12T23:20:50.52Z"
      },
      "@type": "NonFunctionalTestResultDefinition"
    }
  },
  "testExecution": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NonFunctionalTestExecution:aa57798c-0000-4000-8000-8e31b22dbd7c"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF707 Test Result 4.0.0 Swagger schema (the specification has no example payload for NonFunctionalTestResult); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/NonFunctionalTestResult/context.jsonld"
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
