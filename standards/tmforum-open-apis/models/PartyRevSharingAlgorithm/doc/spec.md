<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyRevSharingAlgorithm
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The PartyRevSharingAlgorithm resource is policy type of algorithm to calculate revenue share (TM Forum TMF736 Revenue Sharing Algorithm Management 5.0.0, OpenAPI component PartyRevSharingAlgorithm; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyRevSharingAlgorithm:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyRevSharingAlgorithm'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyRevSharingAlgorithm' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRevSharingAlgorithm:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: The name of party revenue sharing algorithm. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/name](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/name)
- `description[string]`: The description of party revenue sharing algorithm. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/description](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/description)
- `policy[array]`: The policy type algorithm to calculate revenue share. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/policy](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/policy)
- `conditionVariable[array]`: The policy condition variables of the policy to calculate revenue share. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/conditionVariable](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/conditionVariable)
- `actionVariable[array]`: The policy action variables of the policy to calculate revenue share. Model: [https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/actionVariable](https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/actionVariable)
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
PartyRevSharingAlgorithm:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyRevSharingAlgorithm:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyRevSharingAlgorithm
      description: NGSI-LD Entity type. It must be equal to 'PartyRevSharingAlgorithm'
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
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyRevSharingAlgorithm'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRevSharingAlgorithm:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: The name of party revenue sharing algorithm
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/name
    description:
      type: string
      description: The description of party revenue sharing algorithm
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/description
    policy:
      type: array
      items:
        allOf:
        - allOf:
          - '@type':
              type: string
              description: When sub-classing, this defines the sub-class Extensible name
            '@baseType':
              type: string
              description: When sub-classing, this defines the super-class
            '@schemaLocation':
              type: string
              description: A URI to a JSON-Schema file that defines additional attributes and relationships
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
          - id:
              type: string
              description: The identifier of the referred entity.
            href:
              type: string
              description: The URI of the referred entity.
            name:
              type: string
              description: Name of the referred entity.
            '@referredType':
              type: string
              description: The actual type of the target instance when needed for disambiguation.
        - id:
            type: string
            description: unique identifier
          href:
            type: string
            description: Hyperlink reference
          version:
            type: string
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
      minItems: 1
      description: The policy type algorithm to calculate revenue share
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/policy
    conditionVariable:
      type: array
      items:
        allOf:
        - type: object
          description: Base entity schema for use in TMForum Open-APIs
          x-ngsi:
            type: Property
          allOf:
          - '@type':
              type: string
              description: When sub-classing, this defines the sub-class Extensible name
            '@baseType':
              type: string
              description: When sub-classing, this defines the super-class
            '@schemaLocation':
              type: string
              description: A URI to a JSON-Schema file that defines additional attributes and relationships
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
        - value:
            description: The value of variable
            type: string
          policyCondition:
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
              - id:
                  type: string
                  description: The identifier of the referred entity.
                href:
                  type: string
                  description: The URI of the referred entity.
                name:
                  type: string
                  description: Name of the referred entity.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            - type: object
              description: Reference to managed PolicyCondition object
              properties:
                '@type':
                  type: string
          policyConditionVariable:
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
              - id:
                  type: string
                  description: The identifier of the referred entity.
                href:
                  type: string
                  description: The URI of the referred entity.
                name:
                  type: string
                  description: Name of the referred entity.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            - type: object
              description: Reference to PolicyVariable object
              properties:
                '@type':
                  type: string
      description: The policy condition variables of the policy to calculate revenue share
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/conditionVariable
    actionVariable:
      type: array
      items:
        allOf:
        - type: object
          description: Base entity schema for use in TMForum Open-APIs
          x-ngsi:
            type: Property
          allOf:
          - '@type':
              type: string
              description: When sub-classing, this defines the sub-class Extensible name
            '@baseType':
              type: string
              description: When sub-classing, this defines the super-class
            '@schemaLocation':
              type: string
              description: A URI to a JSON-Schema file that defines additional attributes and relationships
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
        - value:
            description: The value of variable
            type: string
          policyAction:
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
              - id:
                  type: string
                  description: The identifier of the referred entity.
                href:
                  type: string
                  description: The URI of the referred entity.
                name:
                  type: string
                  description: Name of the referred entity.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            - type: object
              description: Reference to PolicyAction object
              properties:
                '@type':
                  type: string
          policyActionVariable:
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
              - id:
                  type: string
                  description: The identifier of the referred entity.
                href:
                  type: string
                  description: The URI of the referred entity.
                name:
                  type: string
                  description: Name of the referred entity.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            - type: object
              description: Reference to PolicyVariable object
              properties:
                '@type':
                  type: string
      description: The policy action variables of the policy to calculate revenue share
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF736_RevenueSharingAlgorithmManagement/blob/v5.0.0/TMF736-Revenue_Sharing_Algorithm_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingAlgorithm/properties/actionVariable
  type: object
  description: The PartyRevSharingAlgorithm resource is policy type of algorithm to calculate revenue share (TM Forum TMF736 Revenue Sharing Algorithm Management 5.0.0, OpenAPI component PartyRevSharingAlgorithm; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingAlgorithm/schema.json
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

#### PartyRevSharingAlgorithm NGSI-v2 key-values Example

Here is an example of a PartyRevSharingAlgorithm in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingAlgorithm:4840",
  "type": "PartyRevSharingAlgorithm",
  "tmfType": "PartyRevSharingAlgorithm",
  "tmfId": "4840",
  "name": "revenue share calculate policy for Mobile handset 2023 distribution price",
  "description": "revenue share calculate policy for Mobile handset 2023 distribution price",
  "policy": [
    {
      "@type": "PolicyRef",
      "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/Policy/5840",
      "id": "5840",
      "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price",
      "@referredType": "PolicySet",
      "version": "1.0"
    }
  ],
  "conditionVariable": [
    {
      "@type": "PartyRevSharingPolicyConditionVariable",
      "id": "5010",
      "value": "300",
      "policyCondition": {
        "@type": "PolicyConditionRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyCondition/5020",
        "id": "5020",
        "name": "The sold price of single handset more than 300$",
        "@referredType": "PolicyCondition"
      },
      "policyConditionVariable": {
        "@type": "PolicyVariableRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5040",
        "id": "5040",
        "name": "sold price",
        "@referredType": "PolicyVariable"
      }
    }
  ],
  "actionVariable": [
    {
      "@type": "PartyRevSharingPolicyActionVariable",
      "id": "5011",
      "value": "5%",
      "policyAction": {
        "@type": "PolicyActionRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyAction/5021",
        "id": "5021",
        "name": "The revenue share percentage of sold price is 5%",
        "@referredType": "PolicyAction"
      },
      "policyActionVariable": {
        "@type": "PolicyVariableRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5041",
        "id": "5041",
        "name": "The revenue share percentage of sold price",
        "@referredType": "PolicyVariable"
      }
    }
  ],
  "source": "Adapted from the example payload 'PartyRevSharingAlgorithm_partial_update_application_json_examples_response' of the TMF736 Revenue Sharing Algorithm Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyRevSharingAlgorithm NGSI-v2 normalized Example

Here is an example of a PartyRevSharingAlgorithm in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingAlgorithm:4840",
  "type": "PartyRevSharingAlgorithm",
  "tmfType": {
    "type": "Text",
    "value": "PartyRevSharingAlgorithm"
  },
  "tmfId": {
    "type": "Text",
    "value": "4840"
  },
  "name": {
    "type": "Text",
    "value": "revenue share calculate policy for Mobile handset 2023 distribution price"
  },
  "description": {
    "type": "Text",
    "value": "revenue share calculate policy for Mobile handset 2023 distribution price"
  },
  "policy": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PolicyRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/Policy/5840",
        "id": "5840",
        "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price",
        "@referredType": "PolicySet",
        "version": "1.0"
      }
    ]
  },
  "conditionVariable": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PartyRevSharingPolicyConditionVariable",
        "id": "5010",
        "value": "300",
        "policyCondition": {
          "@type": "PolicyConditionRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyCondition/5020",
          "id": "5020",
          "name": "The sold price of single handset more than 300$",
          "@referredType": "PolicyCondition"
        },
        "policyConditionVariable": {
          "@type": "PolicyVariableRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5040",
          "id": "5040",
          "name": "sold price",
          "@referredType": "PolicyVariable"
        }
      }
    ]
  },
  "actionVariable": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PartyRevSharingPolicyActionVariable",
        "id": "5011",
        "value": "5%",
        "policyAction": {
          "@type": "PolicyActionRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyAction/5021",
          "id": "5021",
          "name": "The revenue share percentage of sold price is 5%",
          "@referredType": "PolicyAction"
        },
        "policyActionVariable": {
          "@type": "PolicyVariableRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5041",
          "id": "5041",
          "name": "The revenue share percentage of sold price",
          "@referredType": "PolicyVariable"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyRevSharingAlgorithm_partial_update_application_json_examples_response' of the TMF736 Revenue Sharing Algorithm Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyRevSharingAlgorithm NGSI-LD key-values Example

Here is an example of a PartyRevSharingAlgorithm in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingAlgorithm:4840",
  "type": "PartyRevSharingAlgorithm",
  "tmfType": "PartyRevSharingAlgorithm",
  "tmfId": "4840",
  "name": "revenue share calculate policy for Mobile handset 2023 distribution price",
  "description": "revenue share calculate policy for Mobile handset 2023 distribution price",
  "policy": [
    {
      "@type": "PolicyRef",
      "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/Policy/5840",
      "id": "5840",
      "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price",
      "@referredType": "PolicySet",
      "version": "1.0"
    }
  ],
  "conditionVariable": [
    {
      "@type": "PartyRevSharingPolicyConditionVariable",
      "id": "5010",
      "value": "300",
      "policyCondition": {
        "@type": "PolicyConditionRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyCondition/5020",
        "id": "5020",
        "name": "The sold price of single handset more than 300$",
        "@referredType": "PolicyCondition"
      },
      "policyConditionVariable": {
        "@type": "PolicyVariableRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5040",
        "id": "5040",
        "name": "sold price",
        "@referredType": "PolicyVariable"
      }
    }
  ],
  "actionVariable": [
    {
      "@type": "PartyRevSharingPolicyActionVariable",
      "id": "5011",
      "value": "5%",
      "policyAction": {
        "@type": "PolicyActionRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyAction/5021",
        "id": "5021",
        "name": "The revenue share percentage of sold price is 5%",
        "@referredType": "PolicyAction"
      },
      "policyActionVariable": {
        "@type": "PolicyVariableRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5041",
        "id": "5041",
        "name": "The revenue share percentage of sold price",
        "@referredType": "PolicyVariable"
      }
    }
  ],
  "source": "Adapted from the example payload 'PartyRevSharingAlgorithm_partial_update_application_json_examples_response' of the TMF736 Revenue Sharing Algorithm Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingAlgorithm/context.jsonld"
  ]
}
```

</details>

#### PartyRevSharingAlgorithm NGSI-LD normalized Example

Here is an example of a PartyRevSharingAlgorithm in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingAlgorithm:4840",
  "type": "PartyRevSharingAlgorithm",
  "tmfType": {
    "type": "Property",
    "value": "PartyRevSharingAlgorithm"
  },
  "tmfId": {
    "type": "Property",
    "value": "4840"
  },
  "name": {
    "type": "Property",
    "value": "revenue share calculate policy for Mobile handset 2023 distribution price"
  },
  "description": {
    "type": "Property",
    "value": "revenue share calculate policy for Mobile handset 2023 distribution price"
  },
  "policy": {
    "type": "Property",
    "value": [
      {
        "@type": "PolicyRef",
        "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/Policy/5840",
        "id": "5840",
        "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price",
        "@referredType": "PolicySet",
        "version": "1.0"
      }
    ]
  },
  "conditionVariable": {
    "type": "Property",
    "value": [
      {
        "@type": "PartyRevSharingPolicyConditionVariable",
        "id": "5010",
        "value": "300",
        "policyCondition": {
          "@type": "PolicyConditionRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyCondition/5020",
          "id": "5020",
          "name": "The sold price of single handset more than 300$",
          "@referredType": "PolicyCondition"
        },
        "policyConditionVariable": {
          "@type": "PolicyVariableRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5040",
          "id": "5040",
          "name": "sold price",
          "@referredType": "PolicyVariable"
        }
      }
    ]
  },
  "actionVariable": {
    "type": "Property",
    "value": [
      {
        "@type": "PartyRevSharingPolicyActionVariable",
        "id": "5011",
        "value": "5%",
        "policyAction": {
          "@type": "PolicyActionRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyAction/5021",
          "id": "5021",
          "name": "The revenue share percentage of sold price is 5%",
          "@referredType": "PolicyAction"
        },
        "policyActionVariable": {
          "@type": "PolicyVariableRef",
          "href": "https://mycsp.com:8080/tmf-api/PolicyManagement/v5/PolicyVariable/5041",
          "id": "5041",
          "name": "The revenue share percentage of sold price",
          "@referredType": "PolicyVariable"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyRevSharingAlgorithm_partial_update_application_json_examples_response' of the TMF736 Revenue Sharing Algorithm Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingAlgorithm/context.jsonld"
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
