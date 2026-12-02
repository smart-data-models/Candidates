<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductOfferingRiskAssessment
=====================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **This is a task resource allowing assessment of the risks associated with a product offering. For example, the risk associated with iPhone X will probably be higher than the risk for a battery (TM Forum TMF696 Risk Management 4.0.0, Swagger definition ProductOfferingRiskAssessment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductOfferingRiskAssessment:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductOfferingRiskAssessment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `productOffering[uri]`: The product offering for which the assessment is to be carried out, must be supplied as input to the task, with the attribute id populated. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/productOffering](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/productOffering)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@baseType](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@schemaLocation](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductOfferingRiskAssessment' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@type](https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `productOffering`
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
ProductOfferingRiskAssessment:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductOfferingRiskAssessment:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductOfferingRiskAssessment
      description: NGSI-LD Entity type. It must be equal to 'ProductOfferingRiskAssessment'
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
    productOffering:
      type: string
      format: uri
      description: The product offering for which the assessment is to be carried out, must be supplied as input to the task, with the attribute id populated. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/productOffering
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductOfferingRiskAssessment'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF696_RiskManagement/blob/v4.0.0/TMF696-RiskManagement-v4.0.0.swagger.json#/definitions/ProductOfferingRiskAssessment/properties/@type
  type: object
  description: This is a task resource allowing assessment of the risks associated with a product offering. For example, the risk associated with iPhone X will probably be higher than the risk for a battery (TM Forum TMF696 Risk Management 4.0.0, Swagger definition ProductOfferingRiskAssessment; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - productOffering
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOfferingRiskAssessment/schema.json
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

#### ProductOfferingRiskAssessment NGSI-v2 key-values Example

Here is an example of a ProductOfferingRiskAssessment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingRiskAssessment:64e0acaa-0000-4000-8000-62562da244b1",
  "type": "ProductOfferingRiskAssessment",
  "tmfType": "ProductOfferingRiskAssessment",
  "productOffering": "urn:ngsi-ld:ProductOffering:7655",
  "source": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ProductOfferingRiskAssessment); values are placeholders, not real data."
}
```

</details>

#### ProductOfferingRiskAssessment NGSI-v2 normalized Example

Here is an example of a ProductOfferingRiskAssessment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingRiskAssessment:64e0acaa-0000-4000-8000-62562da244b1",
  "type": "ProductOfferingRiskAssessment",
  "tmfType": {
    "type": "Text",
    "value": "ProductOfferingRiskAssessment"
  },
  "productOffering": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductOffering:7655"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ProductOfferingRiskAssessment); values are placeholders, not real data."
  }
}
```

</details>

#### ProductOfferingRiskAssessment NGSI-LD key-values Example

Here is an example of a ProductOfferingRiskAssessment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingRiskAssessment:64e0acaa-0000-4000-8000-62562da244b1",
  "type": "ProductOfferingRiskAssessment",
  "tmfType": "ProductOfferingRiskAssessment",
  "productOffering": "urn:ngsi-ld:ProductOffering:7655",
  "source": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ProductOfferingRiskAssessment); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOfferingRiskAssessment/context.jsonld"
  ]
}
```

</details>

#### ProductOfferingRiskAssessment NGSI-LD normalized Example

Here is an example of a ProductOfferingRiskAssessment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductOfferingRiskAssessment:64e0acaa-0000-4000-8000-62562da244b1",
  "type": "ProductOfferingRiskAssessment",
  "tmfType": {
    "type": "Property",
    "value": "ProductOfferingRiskAssessment"
  },
  "productOffering": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductOffering:7655"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF696 Risk Management 4.0.0 Swagger schema (the specification has no example payload for ProductOfferingRiskAssessment); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductOfferingRiskAssessment/context.jsonld"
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
