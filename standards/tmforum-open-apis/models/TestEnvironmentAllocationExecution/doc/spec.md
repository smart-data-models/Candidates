<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TestEnvironmentAllocationExecution
==========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **REST resource for test environment allocation lifecycle (TM Forum TMF708 Test Execution 4.0.0, Swagger definition TestEnvironmentAllocationExecution; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:TestEnvironmentAllocationExecution:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TestEnvironmentAllocationExecution'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TestEnvironmentAllocationExecution:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/id](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/href](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/href)
- `dataCorrelationId[string]`: Data correlation ID passed in by the API consumer. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/dataCorrelationId](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/dataCorrelationId)
- `resourceManagerUrl[uri]`: . Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/resourceManagerUrl.](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/resourceManagerUrl.)
- `abstractEnvironment[uri]`: A reference to a managed test abstract environment resource. In TMF this is a AbstractEnvironmentRef object; here the NGSI-LD id of the referenced AbstractEnvironment entity (urn:ngsi-ld:AbstractEnvironment:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/abstractEnvironment](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/abstractEnvironment)
- `concreteResourceMapping[array]`: Individual mapping from an abstract resource to a list of concrete resources. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/concreteResourceMapping](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/concreteResourceMapping)
- `generalTestArtifact[array]`: A reference to a managed general test artifact resource. In TMF this is an array of GeneralTestArtifactRef objects; here the NGSI-LD ids of the referenced GeneralTestArtifact entities (urn:ngsi-ld:GeneralTestArtifact:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/generalTestArtifact](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/generalTestArtifact)
- `state[string]`: Possible values for the state of the execution. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/state](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/state)
- `testScenario[uri]`: A reference to a managed test scenario resource. In TMF this is a TestScenarioRef object; here the NGSI-LD id of the referenced TestScenario entity (urn:ngsi-ld:TestScenario:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/testScenario](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/testScenario)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@baseType](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@schemaLocation](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'TestEnvironmentAllocationExecution' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@type](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `resourceManagerUrl`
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
TestEnvironmentAllocationExecution:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:TestEnvironmentAllocationExecution:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - TestEnvironmentAllocationExecution
      description: NGSI-LD Entity type. It must be equal to 'TestEnvironmentAllocationExecution'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TestEnvironmentAllocationExecution:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/href
    dataCorrelationId:
      examples:
      - aac9969d-219d-4ff1-b256-1765dcf9b342
      type: string
      description: Data correlation ID passed in by the API consumer
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/dataCorrelationId
    resourceManagerUrl:
      examples:
      - https://myserver.com/resourceManager
      type: string
      format: uri
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/resourceManagerUrl.
    abstractEnvironment:
      type: string
      format: uri
      description: A reference to a managed test abstract environment resource. In TMF this is a AbstractEnvironmentRef object; here the NGSI-LD id of the referenced AbstractEnvironment entity (urn:ngsi-ld:AbstractEnvironment:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/abstractEnvironment
    concreteResourceMapping:
      type: array
      items:
        type: object
        description: Individual mapping from an abstract resource to a list of concrete resources
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          abstractResource:
            examples:
            - phone
            type: string
          concreteResource:
            type: array
            items:
              type: object
              required:
              - name
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
                name:
                  examples:
                  - iPhone_1289
                  type: string
                  description: Concrete resource name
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
      description: Individual mapping from an abstract resource to a list of concrete resources
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/concreteResourceMapping
    generalTestArtifact:
      type: array
      items:
        type: string
        format: uri
      description: A reference to a managed general test artifact resource. In TMF this is an array of GeneralTestArtifactRef objects; here the NGSI-LD ids of the referenced GeneralTestArtifact entities (urn:ngsi-ld:GeneralTestArtifact:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/generalTestArtifact
    state:
      type: string
      enum:
      - acknowledged
      - rejected
      - pending
      - inProgress
      - cancelled
      - completed
      - failed
      description: Possible values for the state of the execution
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/state
    testScenario:
      type: string
      format: uri
      description: A reference to a managed test scenario resource. In TMF this is a TestScenarioRef object; here the NGSI-LD id of the referenced TestScenario entity (urn:ngsi-ld:TestScenario:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/testScenario
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''TestEnvironmentAllocationExecution'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentAllocationExecution/properties/@type
  type: object
  description: REST resource for test environment allocation lifecycle (TM Forum TMF708 Test Execution 4.0.0, Swagger definition TestEnvironmentAllocationExecution; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - resourceManagerUrl
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TestEnvironmentAllocationExecution/schema.json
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

#### TestEnvironmentAllocationExecution NGSI-v2 key-values Example

Here is an example of a TestEnvironmentAllocationExecution in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentAllocationExecution:e74f4fce-0000-4000-8000-1e3714b23de1",
  "type": "TestEnvironmentAllocationExecution",
  "tmfId": "e74f4fce-0000-4000-8000-1e3714b23de1",
  "tmfType": "TestEnvironmentAllocationExecution",
  "dataCorrelationId": "aac9969d-219d-4ff1-b256-1765dcf9b342",
  "resourceManagerUrl": "https://example.com/resourceManager",
  "abstractEnvironment": "urn:ngsi-ld:AbstractEnvironment:5c8d8bad-0000-4000-8000-dd231d6e2a44",
  "generalTestArtifact": [
    "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
  ],
  "state": "acknowledged",
  "testScenario": "urn:ngsi-ld:TestScenario:1c6ee207-0000-4000-8000-c12f6ebb3734",
  "source": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentAllocationExecution); values are placeholders, not real data."
}
```

</details>

#### TestEnvironmentAllocationExecution NGSI-v2 normalized Example

Here is an example of a TestEnvironmentAllocationExecution in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentAllocationExecution:e74f4fce-0000-4000-8000-1e3714b23de1",
  "type": "TestEnvironmentAllocationExecution",
  "tmfId": {
    "type": "Text",
    "value": "e74f4fce-0000-4000-8000-1e3714b23de1"
  },
  "tmfType": {
    "type": "Text",
    "value": "TestEnvironmentAllocationExecution"
  },
  "dataCorrelationId": {
    "type": "Text",
    "value": "aac9969d-219d-4ff1-b256-1765dcf9b342"
  },
  "resourceManagerUrl": {
    "type": "URL",
    "value": "https://example.com/resourceManager"
  },
  "abstractEnvironment": {
    "type": "URL",
    "value": "urn:ngsi-ld:AbstractEnvironment:5c8d8bad-0000-4000-8000-dd231d6e2a44"
  },
  "generalTestArtifact": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
    ]
  },
  "state": {
    "type": "Text",
    "value": "acknowledged"
  },
  "testScenario": {
    "type": "URL",
    "value": "urn:ngsi-ld:TestScenario:1c6ee207-0000-4000-8000-c12f6ebb3734"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentAllocationExecution); values are placeholders, not real data."
  }
}
```

</details>

#### TestEnvironmentAllocationExecution NGSI-LD key-values Example

Here is an example of a TestEnvironmentAllocationExecution in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentAllocationExecution:e74f4fce-0000-4000-8000-1e3714b23de1",
  "type": "TestEnvironmentAllocationExecution",
  "tmfId": "e74f4fce-0000-4000-8000-1e3714b23de1",
  "tmfType": "TestEnvironmentAllocationExecution",
  "dataCorrelationId": "aac9969d-219d-4ff1-b256-1765dcf9b342",
  "resourceManagerUrl": "https://example.com/resourceManager",
  "abstractEnvironment": "urn:ngsi-ld:AbstractEnvironment:5c8d8bad-0000-4000-8000-dd231d6e2a44",
  "generalTestArtifact": [
    "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
  ],
  "state": "acknowledged",
  "testScenario": "urn:ngsi-ld:TestScenario:1c6ee207-0000-4000-8000-c12f6ebb3734",
  "source": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentAllocationExecution); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TestEnvironmentAllocationExecution/context.jsonld"
  ]
}
```

</details>

#### TestEnvironmentAllocationExecution NGSI-LD normalized Example

Here is an example of a TestEnvironmentAllocationExecution in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentAllocationExecution:e74f4fce-0000-4000-8000-1e3714b23de1",
  "type": "TestEnvironmentAllocationExecution",
  "tmfId": {
    "type": "Property",
    "value": "e74f4fce-0000-4000-8000-1e3714b23de1"
  },
  "tmfType": {
    "type": "Property",
    "value": "TestEnvironmentAllocationExecution"
  },
  "dataCorrelationId": {
    "type": "Property",
    "value": "aac9969d-219d-4ff1-b256-1765dcf9b342"
  },
  "resourceManagerUrl": {
    "type": "Property",
    "value": "https://example.com/resourceManager"
  },
  "abstractEnvironment": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AbstractEnvironment:5c8d8bad-0000-4000-8000-dd231d6e2a44"
  },
  "generalTestArtifact": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
    ]
  },
  "state": {
    "type": "Property",
    "value": "acknowledged"
  },
  "testScenario": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TestScenario:1c6ee207-0000-4000-8000-c12f6ebb3734"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentAllocationExecution); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TestEnvironmentAllocationExecution/context.jsonld"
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
