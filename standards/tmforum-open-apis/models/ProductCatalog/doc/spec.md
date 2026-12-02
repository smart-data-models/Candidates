<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ProductCatalog
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A collection of Product Offerings, intended for a specific DistributionChannel, enhanced with additional information such as SLA parameters, invoicing and shipping details (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductCatalog; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ProductCatalog:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ProductCatalog'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ProductCatalog' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductCatalog:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of this catalog. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/description](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/description)
- `catalogType[string]`: Type of this Catalog, like Product, Service, Resource etc. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/catalogType](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/catalogType)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/validFor](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `version[string]`: Catalog version. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/version](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/version)
- `relatedParty[array]`: List of parties involved in this catalog. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/relatedParty](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/relatedParty)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lastUpdate](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lastUpdate)
- `lifecycleStatus[string]`: Used to indicate the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lifecycleStatus)
- `name[string]`: Name of the catalog. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/name](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/name)
- `category[array]`: List of root categories contained in this catalog. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductCatalog/properties/category](https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductCatalog/properties/category)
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
ProductCatalog:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ProductCatalog:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ProductCatalog
      description: NGSI-LD Entity type. It must be equal to 'ProductCatalog'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ProductCatalog'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ProductCatalog:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of this catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/description
    catalogType:
      type: string
      description: Type of this Catalog, like Product, Service, Resource etc.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/catalogType
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/version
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
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/relatedParty
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Used to indicate the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/lifecycleStatus
    name:
      type: string
      description: Name of the catalog
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/Catalog/properties/name
    category:
      type: array
      items:
        type: string
        format: uri
      description: List of root categories contained in this catalog. In TMF this is an array of CategoryRef objects; here the NGSI-LD ids of the referenced Category entities (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF620_ProductCatalog/blob/v5.0.0/TMF620-Product_Catalog_Management-v5.0.0.oas.yaml#/components/schemas/ProductCatalog/properties/category
  type: object
  description: A collection of Product Offerings, intended for a specific DistributionChannel, enhanced with additional information such as SLA parameters, invoicing and shipping details (TM Forum TMF620 Product Catalog Management 5.0.0, OpenAPI component ProductCatalog; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductCatalog/schema.json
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

#### ProductCatalog NGSI-v2 key-values Example

Here is an example of a ProductCatalog in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductCatalog:3830",
  "type": "ProductCatalog",
  "tmfId": "3830",
  "name": "Catalog Wholesale Business",
  "description": "This catalog describes Product Offerings and technical specifications intended to address the wholesale business segment.",
  "catalogType": "ProductCatalog",
  "version": "1.0",
  "validFor": {
    "startDateTime": "2020-08-29T00:00:00Z",
    "endDateTime": "2024-03-25T00:00:00Z"
  },
  "lastUpdate": "2020-08-27T00:00:00Z",
  "lifecycleStatus": "Active",
  "relatedParty": [
    {
      "role": "vendor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "3426",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/3426",
        "name": "Broadly Broad Ltd",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    },
    {
      "role": "Reviser",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "115566",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/115566",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "category": [
    "urn:ngsi-ld:Category:7757"
  ],
  "tmfType": "Catalog",
  "source": "Adapted from the example payload 'ProductCatalog_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ProductCatalog NGSI-v2 normalized Example

Here is an example of a ProductCatalog in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductCatalog:3830",
  "type": "ProductCatalog",
  "tmfId": {
    "type": "Text",
    "value": "3830"
  },
  "name": {
    "type": "Text",
    "value": "Catalog Wholesale Business"
  },
  "description": {
    "type": "Text",
    "value": "This catalog describes Product Offerings and technical specifications intended to address the wholesale business segment."
  },
  "catalogType": {
    "type": "Text",
    "value": "ProductCatalog"
  },
  "version": {
    "type": "Text",
    "value": "1.0"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2020-08-29T00:00:00Z",
      "endDateTime": "2024-03-25T00:00:00Z"
    }
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2020-08-27T00:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "Active"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "vendor",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "3426",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/3426",
          "name": "Broadly Broad Ltd",
          "@type": "PartyRef",
          "@referredType": "Organization"
        }
      },
      {
        "role": "Reviser",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "115566",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/115566",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "category": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Category:7757"
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "Catalog"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ProductCatalog_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ProductCatalog NGSI-LD key-values Example

Here is an example of a ProductCatalog in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductCatalog:3830",
  "type": "ProductCatalog",
  "tmfId": "3830",
  "name": "Catalog Wholesale Business",
  "description": "This catalog describes Product Offerings and technical specifications intended to address the wholesale business segment.",
  "catalogType": "ProductCatalog",
  "version": "1.0",
  "validFor": {
    "startDateTime": "2020-08-29T00:00:00Z",
    "endDateTime": "2024-03-25T00:00:00Z"
  },
  "lastUpdate": "2020-08-27T00:00:00Z",
  "lifecycleStatus": "Active",
  "relatedParty": [
    {
      "role": "vendor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "3426",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/3426",
        "name": "Broadly Broad Ltd",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    },
    {
      "role": "Reviser",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "115566",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/115566",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "category": [
    "urn:ngsi-ld:Category:7757"
  ],
  "tmfType": "Catalog",
  "source": "Adapted from the example payload 'ProductCatalog_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductCatalog/context.jsonld"
  ]
}
```

</details>

#### ProductCatalog NGSI-LD normalized Example

Here is an example of a ProductCatalog in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ProductCatalog:3830",
  "type": "ProductCatalog",
  "tmfId": {
    "type": "Property",
    "value": "3830"
  },
  "name": {
    "type": "Property",
    "value": "Catalog Wholesale Business"
  },
  "description": {
    "type": "Property",
    "value": "This catalog describes Product Offerings and technical specifications intended to address the wholesale business segment."
  },
  "catalogType": {
    "type": "Property",
    "value": "ProductCatalog"
  },
  "version": {
    "type": "Property",
    "value": "1.0"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2020-08-29T00:00:00Z",
      "endDateTime": "2024-03-25T00:00:00Z"
    }
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2020-08-27T00:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "Active"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "vendor",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "3426",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/3426",
          "name": "Broadly Broad Ltd",
          "@type": "PartyRef",
          "@referredType": "Organization"
        }
      },
      {
        "role": "Reviser",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "115566",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/115566",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "category": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Category:7757"
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "Catalog"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ProductCatalog_retrieve_example_response' of the TMF620 Product Catalog Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ProductCatalog/context.jsonld"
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
