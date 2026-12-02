<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourceCatalog
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The root entity for resource catalog management. A resource catalog is a group of resource specifications made available through resource candidates that an organization provides to the consumers (internal consumers like its employees or B2B customers or B2C customers). (TM Forum TMF634 Resource Catalog Management 5.0.0, OpenAPI component ResourceCatalog; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourceCatalog:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourceCatalog'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourceCatalog' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceCatalog:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of this catalog. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/description](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/description)
- `catalogType[string]`: Type of this Catalog, like Product, Service, Resource etc. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/catalogType](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/catalogType)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/validFor](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `version[string]`: Catalog version. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/version](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/version)
- `relatedParty[array]`: List of parties involved in this catalog. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/relatedParty](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/relatedParty)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lastUpdate](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lifecycleStatus)
- `name[string]`: Name of the catalog. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/name](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/name)
- `category[array]`: List of root categories contained in this catalog. In TMF this is an array of ResourceCategoryRef objects; here the NGSI-LD ids of the referenced ResourceCategory entities (urn:ngsi-ld:ResourceCategory:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceCatalog/properties/category](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceCatalog/properties/category)
- `externalIdentifier[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceCatalog/properties/externalIdentifier](https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceCatalog/properties/externalIdentifier)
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
ResourceCatalog:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourceCatalog:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourceCatalog
      description: NGSI-LD Entity type. It must be equal to 'ResourceCatalog'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourceCatalog'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceCatalog:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of this catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/description
    catalogType:
      type: string
      description: Type of this Catalog, like Product, Service, Resource etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/catalogType
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
    version:
      type: string
      description: Catalog version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/version
    relatedParty:
      type: array
      items:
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
        - role:
            description: Role played by the related party or party role in the context of the specific entity it is linked to. Such as 'initiator', 'customer', 'salesAgent', 'user'
            type: string
          partyOrPartyRole:
            type: object
            description: ''
            anyOf:
            - type: object
              description: A Party reference
              allOf:
              - $ref: '#/$defs/EntityRef'
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
      description: List of parties involved in this catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/relatedParty
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lifecycleStatus
    name:
      type: string
      description: Name of the catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/name
    category:
      type: array
      items:
        type: string
        format: uri
      description: List of root categories contained in this catalog. In TMF this is an array of ResourceCategoryRef objects; here the NGSI-LD ids of the referenced ResourceCategory entities (urn:ngsi-ld:ResourceCategory:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceCatalog/properties/category
    externalIdentifier:
      type: array
      items:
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
        - owner:
            type: string
            description: Name of the external system that owns the entity.
            examples:
            - MagentoCommerce
          externalIdentifierType:
            type: string
            description: Type of the identification, typically would be the type of the entity within the external system
            examples:
            - ProductOrder
          id:
            type: string
            description: identification of the entity within the external system.
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF634_ResourceCatalog/blob/v5.0.0/TMF634-Resource_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ResourceCatalog/properties/externalIdentifier
  type: object
  description: The root entity for resource catalog management. A resource catalog is a group of resource specifications made available through resource candidates that an organization provides to the consumers (internal consumers like its employees or B2B customers or B2C customers). (TM Forum TMF634 Resource Catalog Management 5.0.0, OpenAPI component ResourceCatalog; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceCatalog/schema.json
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

#### ResourceCatalog NGSI-v2 key-values Example

Here is an example of a ResourceCatalog in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceCatalog:5574",
  "type": "ResourceCatalog",
  "tmfId": "5574",
  "name": "Cloud Resource Catalog",
  "description": "This resource catalog points to entities in the area of cloud management",
  "tmfType": "ResourceCatalog",
  "version": "1.0",
  "validFor": {
    "startDateTime": "2022-08-10T00:00:00.000Z",
    "endDateTime": "2023-03-07T00:00:00.000Z"
  },
  "lastUpdate": "2021-08-09T00:00:00.000Z",
  "lifecycleStatus": "Active",
  "relatedParty": [
    {
      "role": "Supplier",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "5858",
        "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
        "name": "Jane Doe",
        "@referredType": "Supplier",
        "@type": "PartyRoleRef"
      }
    }
  ],
  "category": [
    "urn:ngsi-ld:ResourceCategory:8121"
  ],
  "source": "Adapted from the example payload 'ResourceCatalog_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ResourceCatalog NGSI-v2 normalized Example

Here is an example of a ResourceCatalog in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceCatalog:5574",
  "type": "ResourceCatalog",
  "tmfId": {
    "type": "Text",
    "value": "5574"
  },
  "name": {
    "type": "Text",
    "value": "Cloud Resource Catalog"
  },
  "description": {
    "type": "Text",
    "value": "This resource catalog points to entities in the area of cloud management"
  },
  "tmfType": {
    "type": "Text",
    "value": "ResourceCatalog"
  },
  "version": {
    "type": "Text",
    "value": "1.0"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2022-08-10T00:00:00.000Z",
      "endDateTime": "2023-03-07T00:00:00.000Z"
    }
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2021-08-09T00:00:00.000Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Active"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Supplier",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "5858",
          "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
          "name": "Jane Doe",
          "@referredType": "Supplier",
          "@type": "PartyRoleRef"
        }
      }
    ]
  },
  "category": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ResourceCategory:8121"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ResourceCatalog_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ResourceCatalog NGSI-LD key-values Example

Here is an example of a ResourceCatalog in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceCatalog:5574",
  "type": "ResourceCatalog",
  "tmfId": "5574",
  "name": "Cloud Resource Catalog",
  "description": "This resource catalog points to entities in the area of cloud management",
  "tmfType": "ResourceCatalog",
  "version": "1.0",
  "validFor": {
    "startDateTime": "2022-08-10T00:00:00.000Z",
    "endDateTime": "2023-03-07T00:00:00.000Z"
  },
  "lastUpdate": "2021-08-09T00:00:00.000Z",
  "lifecycleStatus": "Active",
  "relatedParty": [
    {
      "role": "Supplier",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "5858",
        "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
        "name": "Jane Doe",
        "@referredType": "Supplier",
        "@type": "PartyRoleRef"
      }
    }
  ],
  "category": [
    "urn:ngsi-ld:ResourceCategory:8121"
  ],
  "source": "Adapted from the example payload 'ResourceCatalog_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceCatalog/context.jsonld"
  ]
}
```

</details>

#### ResourceCatalog NGSI-LD normalized Example

Here is an example of a ResourceCatalog in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceCatalog:5574",
  "type": "ResourceCatalog",
  "tmfId": {
    "type": "Property",
    "value": "5574"
  },
  "name": {
    "type": "Property",
    "value": "Cloud Resource Catalog"
  },
  "description": {
    "type": "Property",
    "value": "This resource catalog points to entities in the area of cloud management"
  },
  "tmfType": {
    "type": "Property",
    "value": "ResourceCatalog"
  },
  "version": {
    "type": "Property",
    "value": "1.0"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2022-08-10T00:00:00.000Z",
      "endDateTime": "2023-03-07T00:00:00.000Z"
    }
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2021-08-09T00:00:00.000Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Active"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Supplier",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "5858",
          "href": "https://mycsp.com:8080/tmf-api/partyRole/v5/supplier/5858",
          "name": "Jane Doe",
          "@referredType": "Supplier",
          "@type": "PartyRoleRef"
        }
      }
    ]
  },
  "category": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ResourceCategory:8121"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ResourceCatalog_retrieve_example_response' of the TMF634 Resource Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceCatalog/context.jsonld"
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
