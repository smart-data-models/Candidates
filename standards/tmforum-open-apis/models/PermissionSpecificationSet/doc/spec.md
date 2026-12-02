<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PermissionSpecificationSet
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role. (TM Forum TMF672 User Role Permission Management API 5.1.0, OpenAPI component PermissionSpecificationSet; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PermissionSpecificationSet:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PermissionSpecificationSet'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PermissionSpecificationSet' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PermissionSpecificationSet:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A descriptive name of the permission specification set, should summarize to a human user what the purpose is of this set. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/name](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/name)
- `description[string]`: A fuller description of the permission specification set, should describe to a human user what the purpose is of this set. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/description](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/description)
- `involvementRole[string]`: Indication of the part that a user plays in its involvement with a manageable asset (product, service or resource). Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/involvementRole](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/involvementRole)
- `permissionSpecification[array]`: List of permission specifications in this set. In TMF this is an array of PermissionSpecificationRefOrValue objects; here the NGSI-LD ids of the referenced PermissionSpecification entities (urn:ngsi-ld:PermissionSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/permissionSpecification](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/permissionSpecification)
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
PermissionSpecificationSet:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PermissionSpecificationSet:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PermissionSpecificationSet
      description: NGSI-LD Entity type. It must be equal to 'PermissionSpecificationSet'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PermissionSpecificationSet'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PermissionSpecificationSet:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      examples:
      - Product Offering Editing
      description: A descriptive name of the permission specification set, should summarize to a human user what the purpose is of this set
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/name
    description:
      type: string
      examples:
      - User with this permission set can create and edit Product Offerings and Product Offering Prices
      description: A fuller description of the permission specification set, should describe to a human user what the purpose is of this set
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/description
    involvementRole:
      type: string
      description: Indication of the part that a user plays in its involvement with a manageable asset (product, service or resource)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/involvementRole
    permissionSpecification:
      type: array
      items:
        type: string
        format: uri
      description: List of permission specifications in this set. In TMF this is an array of PermissionSpecificationRefOrValue objects; here the NGSI-LD ids of the referenced PermissionSpecification entities (urn:ngsi-ld:PermissionSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecificationSet/properties/permissionSpecification
  type: object
  description: A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role. (TM Forum TMF672 User Role Permission Management API 5.1.0, OpenAPI component PermissionSpecificationSet; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSpecificationSet/schema.json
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

#### PermissionSpecificationSet NGSI-v2 key-values Example

Here is an example of a PermissionSpecificationSet in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecificationSet:pss-8f1a5628",
  "type": "PermissionSpecificationSet",
  "tmfType": "PermissionSpecificationSet",
  "tmfId": "pss-8f1a5628",
  "name": "Customer.OTT.Primary.User",
  "involvementRole": "Customer.OTT.Primary.User",
  "permissionSpecification": [
    "urn:ngsi-ld:PermissionSpecification:ps-a99c47c6",
    "urn:ngsi-ld:PermissionSpecification:ps-5ea0f3cc",
    "urn:ngsi-ld:PermissionSpecification:ps-b4b3601a"
  ],
  "source": "Adapted from the example payload 'permissionSpecificationSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PermissionSpecificationSet NGSI-v2 normalized Example

Here is an example of a PermissionSpecificationSet in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecificationSet:pss-8f1a5628",
  "type": "PermissionSpecificationSet",
  "tmfType": {
    "type": "Text",
    "value": "PermissionSpecificationSet"
  },
  "tmfId": {
    "type": "Text",
    "value": "pss-8f1a5628"
  },
  "name": {
    "type": "Text",
    "value": "Customer.OTT.Primary.User"
  },
  "involvementRole": {
    "type": "Text",
    "value": "Customer.OTT.Primary.User"
  },
  "permissionSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PermissionSpecification:ps-a99c47c6",
      "urn:ngsi-ld:PermissionSpecification:ps-5ea0f3cc",
      "urn:ngsi-ld:PermissionSpecification:ps-b4b3601a"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'permissionSpecificationSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PermissionSpecificationSet NGSI-LD key-values Example

Here is an example of a PermissionSpecificationSet in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecificationSet:pss-8f1a5628",
  "type": "PermissionSpecificationSet",
  "tmfType": "PermissionSpecificationSet",
  "tmfId": "pss-8f1a5628",
  "name": "Customer.OTT.Primary.User",
  "involvementRole": "Customer.OTT.Primary.User",
  "permissionSpecification": [
    "urn:ngsi-ld:PermissionSpecification:ps-a99c47c6",
    "urn:ngsi-ld:PermissionSpecification:ps-5ea0f3cc",
    "urn:ngsi-ld:PermissionSpecification:ps-b4b3601a"
  ],
  "source": "Adapted from the example payload 'permissionSpecificationSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSpecificationSet/context.jsonld"
  ]
}
```

</details>

#### PermissionSpecificationSet NGSI-LD normalized Example

Here is an example of a PermissionSpecificationSet in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecificationSet:pss-8f1a5628",
  "type": "PermissionSpecificationSet",
  "tmfType": {
    "type": "Property",
    "value": "PermissionSpecificationSet"
  },
  "tmfId": {
    "type": "Property",
    "value": "pss-8f1a5628"
  },
  "name": {
    "type": "Property",
    "value": "Customer.OTT.Primary.User"
  },
  "involvementRole": {
    "type": "Property",
    "value": "Customer.OTT.Primary.User"
  },
  "permissionSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PermissionSpecification:ps-a99c47c6",
      "urn:ngsi-ld:PermissionSpecification:ps-5ea0f3cc",
      "urn:ngsi-ld:PermissionSpecification:ps-b4b3601a"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'permissionSpecificationSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSpecificationSet/context.jsonld"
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
