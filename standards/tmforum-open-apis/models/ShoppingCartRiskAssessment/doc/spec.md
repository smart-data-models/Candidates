<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ShoppingCartRiskAssessment
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **This is a task resource allowing assessment of the risks associated with a shopping cart - presumably created by a party role and containing one or more product offerings (TM Forum TMF696 Risk Management 4.0.0, Swagger definition ShoppingCartRiskAssessment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ShoppingCartRiskAssessment:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ShoppingCartRiskAssessment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShoppingCartRiskAssessment:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/id](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/id)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/href](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/href)
- `status[string]`: The status of the risk assessment, such as Succeeded, In Progress, Failed, output from the task. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/status](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/status)
- `characteristic[array]`: Additional characteristics for which the risk might be assessed, optional input to the task. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/characteristic](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/characteristic)
- `place[object]`: The place for which the risk is assessed, this is optional input to the task. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/place](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `role[string]`: Role of the place, such as: [home delivery], [shop retrieval])
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `riskAssessmentResult[object]`: The result of the risk assessment, output from the task. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/riskAssessmentResult](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/riskAssessmentResult)
  - `overallScore[float]`: An overall assessment of the risk, composed from the individual scores
  - `score[array]`: Additional characteristics for which the risk might be assessed, optional input to the task
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `shoppingCart[uri]`: The shopping cart for which the assessment is to be carried out, must be supplied as input to the task, with the attribute id populated. In TMF this is a ShoppingCartRef object; here the NGSI-LD id of the referenced ShoppingCart entity (urn:ngsi-ld:ShoppingCart:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/shoppingCart](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/shoppingCart)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@baseType](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@schemaLocation](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ShoppingCartRiskAssessment' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@type](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `shoppingCart`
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
ShoppingCartRiskAssessment:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ShoppingCartRiskAssessment:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ShoppingCartRiskAssessment
      description: NGSI-LD Entity type. It must be equal to 'ShoppingCartRiskAssessment'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShoppingCartRiskAssessment:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/id
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/href
    status:
      type: string
      description: The status of the risk assessment, such as Succeeded, In Progress, Failed, output from the task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/status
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
                  description: When sub-classing, this defines the sub-class entity name
          value:
            description: The value of the characteristic
          '@baseType':
            examples:
            - ResourceSpecification
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            examples:
            - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            examples:
            - LogicalResourceSpecification
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
      description: Additional characteristics for which the risk might be assessed, optional input to the task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/characteristic
    place:
      type: object
      description: The place for which the risk is assessed, this is optional input to the task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/place
      properties:
        id:
          type: string
          description: Unique identifier of the place
        href:
          type: string
          description: Unique reference of the place
        name:
          type: string
          description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
        role:
          type: string
          description: 'Role of the place, such as: [home delivery], [shop retrieval])'
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
    riskAssessmentResult:
      type: object
      description: The result of the risk assessment, output from the task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/riskAssessmentResult
      properties:
        overallScore:
          type: number
          format: float
          description: An overall assessment of the risk, composed from the individual scores
        score:
          type: array
          items:
            type: object
            description: This resource reflects a score for a specific risk
            properties:
              score:
                type: number
                format: float
                description: The risk score
              riskName:
                type: string
                description: The name of the risk
                enum:
                - FraudRisk
                - BadPaymentRisk
                - CreditGamingRisk
                - IDConfidenceRisk
                - PaymentMethodRisk
              '@baseType':
                examples:
                - ResourceSpecification
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                examples:
                - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                examples:
                - LogicalResourceSpecification
                type: string
                description: When sub-classing, this defines the sub-class Extensible name
          description: Additional characteristics for which the risk might be assessed, optional input to the task
        '@baseType':
          examples:
          - ResourceSpecification
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          examples:
          - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          examples:
          - LogicalResourceSpecification
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
    shoppingCart:
      type: string
      format: uri
      description: The shopping cart for which the assessment is to be carried out, must be supplied as input to the task, with the attribute id populated. In TMF this is a ShoppingCartRef object; here the NGSI-LD id of the referenced ShoppingCart entity (urn:ngsi-ld:ShoppingCart:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/shoppingCart
    tmfBaseType:
      examples:
      - ResourceSpecification
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@baseType
    tmfSchemaLocation:
      examples:
      - https://mycsp.com:8080/tmf-api/schema/Resource/LogicalResourceSpecification.schema.json
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@schemaLocation
    tmfType:
      examples:
      - LogicalResourceSpecification
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ShoppingCartRiskAssessment'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ShoppingCartRiskAssessment/properties/@type
  type: object
  description: This is a task resource allowing assessment of the risks associated with a shopping cart - presumably created by a party role and containing one or more product offerings (TM Forum TMF696 Risk Management 4.0.0, Swagger definition ShoppingCartRiskAssessment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - shoppingCart
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShoppingCartRiskAssessment/schema.json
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

#### ShoppingCartRiskAssessment NGSI-v2 key-values Example

Here is an example of a ShoppingCartRiskAssessment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCartRiskAssessment:5639454c-0000-4000-8000-a3fa24741402",
  "type": "ShoppingCartRiskAssessment",
  "tmfId": "5639454c-0000-4000-8000-a3fa24741402",
  "tmfType": "ShoppingCartRiskAssessment",
  "status": "example status",
  "shoppingCart": "urn:ngsi-ld:ShoppingCart:1203",
  "source": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ShoppingCartRiskAssessment); values are placeholders, not real data."
}
```

</details>

#### ShoppingCartRiskAssessment NGSI-v2 normalized Example

Here is an example of a ShoppingCartRiskAssessment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCartRiskAssessment:5639454c-0000-4000-8000-a3fa24741402",
  "type": "ShoppingCartRiskAssessment",
  "tmfId": {
    "type": "Text",
    "value": "5639454c-0000-4000-8000-a3fa24741402"
  },
  "tmfType": {
    "type": "Text",
    "value": "ShoppingCartRiskAssessment"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "shoppingCart": {
    "type": "URL",
    "value": "urn:ngsi-ld:ShoppingCart:1203"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ShoppingCartRiskAssessment); values are placeholders, not real data."
  }
}
```

</details>

#### ShoppingCartRiskAssessment NGSI-LD key-values Example

Here is an example of a ShoppingCartRiskAssessment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCartRiskAssessment:5639454c-0000-4000-8000-a3fa24741402",
  "type": "ShoppingCartRiskAssessment",
  "tmfId": "5639454c-0000-4000-8000-a3fa24741402",
  "tmfType": "ShoppingCartRiskAssessment",
  "status": "example status",
  "shoppingCart": "urn:ngsi-ld:ShoppingCart:1203",
  "source": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ShoppingCartRiskAssessment); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShoppingCartRiskAssessment/context.jsonld"
  ]
}
```

</details>

#### ShoppingCartRiskAssessment NGSI-LD normalized Example

Here is an example of a ShoppingCartRiskAssessment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShoppingCartRiskAssessment:5639454c-0000-4000-8000-a3fa24741402",
  "type": "ShoppingCartRiskAssessment",
  "tmfId": {
    "type": "Property",
    "value": "5639454c-0000-4000-8000-a3fa24741402"
  },
  "tmfType": {
    "type": "Property",
    "value": "ShoppingCartRiskAssessment"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "shoppingCart": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ShoppingCart:1203"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ShoppingCartRiskAssessment); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShoppingCartRiskAssessment/context.jsonld"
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
