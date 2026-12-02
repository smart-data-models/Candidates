<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: TestEnvironmentProvisioningExecution
============================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **REST resource for test environment provisioning lifecycle (TM Forum TMF708 Test Execution 4.0.0, Swagger definition TestEnvironmentProvisioningExecution; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:TestEnvironmentProvisioningExecution:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'TestEnvironmentProvisioningExecution'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TestEnvironmentProvisioningExecution:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/id](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/href](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/href)
- `dataCorrelationId[string]`: Data correlation ID passed in by the API consumer. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/dataCorrelationId](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/dataCorrelationId)
- `generalTestArtifact[array]`: A reference to a managed general test artifact resource. In TMF this is an array of GeneralTestArtifactRef objects; here the NGSI-LD ids of the referenced GeneralTestArtifact entities (urn:ngsi-ld:GeneralTestArtifact:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/generalTestArtifact](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/generalTestArtifact)
- `provisioningArtifact[array]`: A reference to a managed provisioning artifact resource. In TMF this is an array of ProvisioningArtifactRef objects; here the NGSI-LD ids of the referenced ProvisioningArtifact entities (urn:ngsi-ld:ProvisioningArtifact:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/provisioningArtifact](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/provisioningArtifact)
- `state[string]`: Possible values for the state of the execution. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/state](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/state)
- `testEnvironmentAllocationExecution[object]`: REST resource for test environment allocation lifecycle. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/testEnvironmentAllocationExecution](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/testEnvironmentAllocationExecution)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `dataCorrelationId[string]`: Data correlation ID passed in by the API consumer
  - `resourceManagerUrl[uri]`
  - `abstractEnvironment[object]`: A reference to a managed test abstract environment resource
  - `concreteResourceMapping[array]`
  - `generalTestArtifact[array]`
  - `state[string]`: Possible values for the state of the execution
  - `testScenario[object]`: A reference to a managed test scenario resource
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@baseType](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@schemaLocation](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'TestEnvironmentProvisioningExecution' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@type](https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `testEnvironmentAllocationExecution`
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
TestEnvironmentProvisioningExecution:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:TestEnvironmentProvisioningExecution:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - TestEnvironmentProvisioningExecution
      description: NGSI-LD Entity type. It must be equal to 'TestEnvironmentProvisioningExecution'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:TestEnvironmentProvisioningExecution:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/href
    dataCorrelationId:
      examples:
      - aac9969d-219d-4ff1-b256-1765dcf9b342
      type: string
      description: Data correlation ID passed in by the API consumer
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/dataCorrelationId
    generalTestArtifact:
      type: array
      items:
        type: string
        format: uri
      description: A reference to a managed general test artifact resource. In TMF this is an array of GeneralTestArtifactRef objects; here the NGSI-LD ids of the referenced GeneralTestArtifact entities (urn:ngsi-ld:GeneralTestArtifact:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/generalTestArtifact
    provisioningArtifact:
      type: array
      items:
        type: string
        format: uri
      description: A reference to a managed provisioning artifact resource. In TMF this is an array of ProvisioningArtifactRef objects; here the NGSI-LD ids of the referenced ProvisioningArtifact entities (urn:ngsi-ld:ProvisioningArtifact:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/provisioningArtifact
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
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/state
    testEnvironmentAllocationExecution:
      type: object
      description: REST resource for test environment allocation lifecycle
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/testEnvironmentAllocationExecution
      required:
      - resourceManagerUrl
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        dataCorrelationId:
          examples:
          - aac9969d-219d-4ff1-b256-1765dcf9b342
          type: string
          description: Data correlation ID passed in by the API consumer
        resourceManagerUrl:
          examples:
          - https://myserver.com/resourceManager
          type: string
          format: uri
        abstractEnvironment:
          type: object
          description: A reference to a managed test abstract environment resource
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
        generalTestArtifact:
          type: array
          items:
            type: object
            description: A reference to a managed general test artifact resource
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
        state:
          type: string
          description: Possible values for the state of the execution
          enum:
          - acknowledged
          - rejected
          - pending
          - inProgress
          - cancelled
          - completed
          - failed
        testScenario:
          type: object
          description: A reference to a managed test scenario resource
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''TestEnvironmentProvisioningExecution'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF708_TestExecution/blob/v4.0.0/TMF708-TestExecution-v4.0.0.swagger.json#/definitions/TestEnvironmentProvisioningExecution/properties/@type
  type: object
  description: REST resource for test environment provisioning lifecycle (TM Forum TMF708 Test Execution 4.0.0, Swagger definition TestEnvironmentProvisioningExecution; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - testEnvironmentAllocationExecution
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TestEnvironmentProvisioningExecution/schema.json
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

#### TestEnvironmentProvisioningExecution NGSI-v2 key-values Example

Here is an example of a TestEnvironmentProvisioningExecution in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentProvisioningExecution:32d1a1a8-0000-4000-8000-02a68dca1e4c",
  "type": "TestEnvironmentProvisioningExecution",
  "tmfId": "32d1a1a8-0000-4000-8000-02a68dca1e4c",
  "tmfType": "TestEnvironmentProvisioningExecution",
  "dataCorrelationId": "aac9969d-219d-4ff1-b256-1765dcf9b342",
  "generalTestArtifact": [
    "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
  ],
  "provisioningArtifact": [
    "urn:ngsi-ld:ProvisioningArtifact:01655d44-0000-4000-8000-afa39623018c"
  ],
  "state": "acknowledged",
  "testEnvironmentAllocationExecution": {
    "id": "1",
    "resourceManagerUrl": "https://example.com/resourceManager",
    "@type": "TestEnvironmentAllocationExecution"
  },
  "source": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentProvisioningExecution); values are placeholders, not real data."
}
```

</details>

#### TestEnvironmentProvisioningExecution NGSI-v2 normalized Example

Here is an example of a TestEnvironmentProvisioningExecution in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentProvisioningExecution:32d1a1a8-0000-4000-8000-02a68dca1e4c",
  "type": "TestEnvironmentProvisioningExecution",
  "tmfId": {
    "type": "Text",
    "value": "32d1a1a8-0000-4000-8000-02a68dca1e4c"
  },
  "tmfType": {
    "type": "Text",
    "value": "TestEnvironmentProvisioningExecution"
  },
  "dataCorrelationId": {
    "type": "Text",
    "value": "aac9969d-219d-4ff1-b256-1765dcf9b342"
  },
  "generalTestArtifact": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
    ]
  },
  "provisioningArtifact": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProvisioningArtifact:01655d44-0000-4000-8000-afa39623018c"
    ]
  },
  "state": {
    "type": "Text",
    "value": "acknowledged"
  },
  "testEnvironmentAllocationExecution": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "resourceManagerUrl": "https://example.com/resourceManager",
      "@type": "TestEnvironmentAllocationExecution"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentProvisioningExecution); values are placeholders, not real data."
  }
}
```

</details>

#### TestEnvironmentProvisioningExecution NGSI-LD key-values Example

Here is an example of a TestEnvironmentProvisioningExecution in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentProvisioningExecution:32d1a1a8-0000-4000-8000-02a68dca1e4c",
  "type": "TestEnvironmentProvisioningExecution",
  "tmfId": "32d1a1a8-0000-4000-8000-02a68dca1e4c",
  "tmfType": "TestEnvironmentProvisioningExecution",
  "dataCorrelationId": "aac9969d-219d-4ff1-b256-1765dcf9b342",
  "generalTestArtifact": [
    "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
  ],
  "provisioningArtifact": [
    "urn:ngsi-ld:ProvisioningArtifact:01655d44-0000-4000-8000-afa39623018c"
  ],
  "state": "acknowledged",
  "testEnvironmentAllocationExecution": {
    "id": "1",
    "resourceManagerUrl": "https://example.com/resourceManager",
    "@type": "TestEnvironmentAllocationExecution"
  },
  "source": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentProvisioningExecution); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TestEnvironmentProvisioningExecution/context.jsonld"
  ]
}
```

</details>

#### TestEnvironmentProvisioningExecution NGSI-LD normalized Example

Here is an example of a TestEnvironmentProvisioningExecution in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:TestEnvironmentProvisioningExecution:32d1a1a8-0000-4000-8000-02a68dca1e4c",
  "type": "TestEnvironmentProvisioningExecution",
  "tmfId": {
    "type": "Property",
    "value": "32d1a1a8-0000-4000-8000-02a68dca1e4c"
  },
  "tmfType": {
    "type": "Property",
    "value": "TestEnvironmentProvisioningExecution"
  },
  "dataCorrelationId": {
    "type": "Property",
    "value": "aac9969d-219d-4ff1-b256-1765dcf9b342"
  },
  "generalTestArtifact": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:GeneralTestArtifact:9af0fbcb-0000-4000-8000-0050072e0173"
    ]
  },
  "provisioningArtifact": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProvisioningArtifact:01655d44-0000-4000-8000-afa39623018c"
    ]
  },
  "state": {
    "type": "Property",
    "value": "acknowledged"
  },
  "testEnvironmentAllocationExecution": {
    "type": "Property",
    "value": {
      "id": "1",
      "resourceManagerUrl": "https://example.com/resourceManager",
      "@type": "TestEnvironmentAllocationExecution"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF708 Test Execution 4.0.0 Swagger schema (the specification has no example payload for TestEnvironmentProvisioningExecution); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/TestEnvironmentProvisioningExecution/context.jsonld"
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
