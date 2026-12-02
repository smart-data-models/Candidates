<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartnershipSpecification
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A partnership specification contains all the information for the setup of a partnership of a given kind. This includes the list of identified role types for the partnership with the corresponding agreement specifications. (TM Forum TMF668 Partnership Management 4.0, Swagger definition PartnershipSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartnershipSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartnershipSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartnershipSpecification:&lt;tmfId&gt;. The identifier of the partnership specification. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/id](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/id)
- `href[string]`: The reference url for this partnership specification. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/href](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/href)
- `description[string]`: An explanatory text regarding this partnership specification. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/description](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/description)
- `name[string]`: An identifying name for the partnership specification. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/name](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/name)
- `roleSpecification[array]`: The list of roles specifications a engaged party will be able to play for this kind of partnership. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/roleSpecification](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/roleSpecification)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartnershipSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@type](https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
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
PartnershipSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartnershipSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartnershipSpecification
      description: NGSI-LD Entity type. It must be equal to 'PartnershipSpecification'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartnershipSpecification:<tmfId>. The identifier of the partnership specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/id
    href:
      type: string
      description: The reference url for this partnership specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/href
    description:
      type: string
      description: An explanatory text regarding this partnership specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/description
    name:
      type: string
      description: An identifying name for the partnership specification.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/name
    roleSpecification:
      type: array
      items:
        type: object
        description: A PartnershipRoleSpecification represents a specification of a role defined in the context of a given type of partnership (PartnershipSpecification), such as Buyer, Seller.
        required:
        - name
        properties:
          description:
            type: string
            description: An explanatory text documenting the role specification
          name:
            type: string
            description: The name of the role specification. This name uniquely identifies the role specification within the partnership
          requiresBilling:
            type: boolean
            description: Indicates whether billing operations will be associated to parties playing the role
          requiresSettlement:
            type: boolean
            description: Indicates whether settlement operations will be associated to parties playing the role
          agreementSpecification:
            type: array
            items:
              type: object
              description: AgreementSpecification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships.
              properties:
                id:
                  type: string
                  description: Unique identifier of a related entity.
                href:
                  type: string
                  description: Reference of the related entity.
                description:
                  type: string
                  description: A narrative that explains in detail what the agreement specification is about.
                name:
                  type: string
                  description: Name of the agreement specification
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  format: uri
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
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
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
            format: uri
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: The list of roles specifications a engaged party will be able to play for this kind of partnership
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/roleSpecification
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartnershipSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF668_PartnershipType/blob/v4.0.0/TMF668-PartnershipType-v4.0.0.swagger.json#/definitions/PartnershipSpecification/properties/@type
  type: object
  description: A partnership specification contains all the information for the setup of a partnership of a given kind. This includes the list of identified role types for the partnership with the corresponding agreement specifications. (TM Forum TMF668 Partnership Management 4.0, Swagger definition PartnershipSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartnershipSpecification/schema.json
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

#### PartnershipSpecification NGSI-v2 key-values Example

Here is an example of a PartnershipSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab",
  "type": "PartnershipSpecification",
  "tmfId": "d110ae6c-0000-4000-8000-20f111aa92ab",
  "tmfType": "PartnershipSpecification",
  "description": "Illustrative PartnershipSpecification (synthetic example generated from the TMF668 schema).",
  "name": "Example PartnershipSpecification",
  "source": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for PartnershipSpecification); values are placeholders, not real data."
}
```

</details>

#### PartnershipSpecification NGSI-v2 normalized Example

Here is an example of a PartnershipSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab",
  "type": "PartnershipSpecification",
  "tmfId": {
    "type": "Text",
    "value": "d110ae6c-0000-4000-8000-20f111aa92ab"
  },
  "tmfType": {
    "type": "Text",
    "value": "PartnershipSpecification"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative PartnershipSpecification (synthetic example generated from the TMF668 schema)."
  },
  "name": {
    "type": "Text",
    "value": "Example PartnershipSpecification"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for PartnershipSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### PartnershipSpecification NGSI-LD key-values Example

Here is an example of a PartnershipSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab",
  "type": "PartnershipSpecification",
  "tmfId": "d110ae6c-0000-4000-8000-20f111aa92ab",
  "tmfType": "PartnershipSpecification",
  "description": "Illustrative PartnershipSpecification (synthetic example generated from the TMF668 schema).",
  "name": "Example PartnershipSpecification",
  "source": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for PartnershipSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartnershipSpecification/context.jsonld"
  ]
}
```

</details>

#### PartnershipSpecification NGSI-LD normalized Example

Here is an example of a PartnershipSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartnershipSpecification:d110ae6c-0000-4000-8000-20f111aa92ab",
  "type": "PartnershipSpecification",
  "tmfId": {
    "type": "Property",
    "value": "d110ae6c-0000-4000-8000-20f111aa92ab"
  },
  "tmfType": {
    "type": "Property",
    "value": "PartnershipSpecification"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative PartnershipSpecification (synthetic example generated from the TMF668 schema)."
  },
  "name": {
    "type": "Property",
    "value": "Example PartnershipSpecification"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF668 Partnership Management 4.0 Swagger schema (the specification has no example payload for PartnershipSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartnershipSpecification/context.jsonld"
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
