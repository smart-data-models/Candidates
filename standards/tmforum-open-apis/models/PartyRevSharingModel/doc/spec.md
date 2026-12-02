<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartyRevSharingModel
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The PartyRevSharingModel resource define how revenue is shared by an enterprise with one or more other parties (TM Forum TMF738 Revenue Sharing Model Management 5.0.0, OpenAPI component PartyRevSharingModel; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PartyRevSharingModel:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartyRevSharingModel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PartyRevSharingModel' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRevSharingModel:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: The name of party revenue sharing model. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/name](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/name)
- `description[string]`: The description of PartyRevSharingModel. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/description](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/description)
- `relatedParty[array]`: The PartyRevSharingModel associated party or partyRole. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/relatedParty](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/relatedParty)
- `partyRevSharingModelItem[array]`: The PartyRevSharingModel includes revenue share item related to specified party role. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/partyRevSharingModelItem](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/partyRevSharingModelItem)
- `productSpecification[array]`: The PartyRevSharingModel associated product specifications. In TMF this is an array of ProductSpecificationRef objects; here the NGSI-LD ids of the referenced ProductSpecification entities (urn:ngsi-ld:ProductSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/productSpecification](https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/productSpecification)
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
PartyRevSharingModel:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PartyRevSharingModel:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PartyRevSharingModel
      description: NGSI-LD Entity type. It must be equal to 'PartyRevSharingModel'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PartyRevSharingModel'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PartyRevSharingModel:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: The name of party revenue sharing model
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/name
    description:
      type: string
      description: The description of PartyRevSharingModel
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/description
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
      description: The PartyRevSharingModel associated party or partyRole
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/relatedParty
    partyRevSharingModelItem:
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
        - name:
            description: The name of party revenue sharing model
            type: string
          description:
            description: The description of PartyRevSharingModelItem
            type: string
          relatedParty:
            allOf:
            - type: object
              description: Base Extensible schema for use in TMForum Open-APIs - When used for in a schema it means that the Entity described by the schema MUST be extended with the @type
              properties:
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
              required:
              - '@type'
            - type: object
              description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
              properties:
                role:
                  description: Role played by the related party or party role in the context of the specific entity it is linked to. Such as 'initiator', 'customer', 'salesAgent', 'user'
                  type: string
                partyOrPartyRole:
                  type: object
                  description: ''
                  anyOf:
                  - $ref: '#/$defs/PartyRef'
                  - $ref: '#/$defs/PartyRoleRef'
          partyAccount:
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
              description: Base entity schema for use in TMForum Open-APIs
              x-ngsi:
                type: Property
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
            - type: object
              description: PartyAccount reference. A party account is an arrangement that a party has with an enterprise that provides products to the party.
              properties:
                description:
                  type: string
                  description: Detailed description of the party account
                status:
                  type: string
                  description: The condition of the account, such as due, paid, in arrears.
          sharingModelItemInvolvement:
            type: array
            items:
              allOf:
              - type: object
                description: Base entity schema for use in TMForum Open-APIs
                x-ngsi:
                  type: Property
                allOf:
                - {}
                - {}
              - name:
                  description: The name of party revenue sharing model involvement
                  type: string
                description:
                  description: The description of party revenue sharing model involvement
                  type: string
                productOffering:
                  type: array
                  items: {}
                  description: The PartyRevSharingModelItemInvolvement associated product offerings
                offeringPrice:
                  type: array
                  items: {}
                  description: The PartyRevSharingModelItemInvolvement associated offering price(s)
                agreementItem:
                  type: array
                  items: {}
                  description: The PartyRevSharingModelItemInvolvement associated agreement items
            minItems: 1
            description: The PartyRevSharingModelItem involvements revenue share item related to products, ProductOffings or productOffingPrices
          agreement:
            type: array
            items:
              type: object
              description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications.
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
              - allOf:
                - {}
                - {}
                - {}
            description: The PartyRevSharingModelItem associated agreements
      minItems: 1
      description: The PartyRevSharingModel includes revenue share item related to specified party role
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/partyRevSharingModelItem
    productSpecification:
      type: array
      items:
        type: string
        format: uri
      description: The PartyRevSharingModel associated product specifications. In TMF this is an array of ProductSpecificationRef objects; here the NGSI-LD ids of the referenced ProductSpecification entities (urn:ngsi-ld:ProductSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF738_RevenueSharingModelManagement/blob/v5.0.0/TMF738-Revenue_Sharing_Model_Management-v5.0.0.oas.yaml#/components/schemas/PartyRevSharingModel/properties/productSpecification
  type: object
  description: The PartyRevSharingModel resource define how revenue is shared by an enterprise with one or more other parties (TM Forum TMF738 Revenue Sharing Model Management 5.0.0, OpenAPI component PartyRevSharingModel; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingModel/schema.json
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

#### PartyRevSharingModel NGSI-v2 key-values Example

Here is an example of a PartyRevSharingModel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingModel:4810",
  "type": "PartyRevSharingModel",
  "tmfType": "PartyRevSharingModel",
  "tmfId": "4810",
  "name": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification",
  "description": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification",
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "distributor",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
        "id": "2777",
        "name": "MyFirstPartner",
        "@referredType": "Organization"
      }
    },
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "aggregator",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2778",
        "id": "2778",
        "name": "TES Aggregator",
        "@referredType": "Organization"
      }
    },
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "revenueSharingModelOwner",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
        "id": "2779",
        "name": "Mobi Service Providor",
        "@referredType": "Organization"
      }
    }
  ],
  "partyRevSharingModelItem": [
    {
      "@type": "PartyRevSharingModelItem",
      "id": "4811",
      "name": "Revenue Sharing Model of MyFirstPartner",
      "description": "Revenue Sharing Model definition of partner myFirstPartner",
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "distributor",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "name": "MyFirstPartner",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
        "id": "2788",
        "name": "MyFirstPartner Account",
        "@referredType": "PartyAccount",
        "description": "MyFirstPartner Account for revenue share",
        "status": "active"
      },
      "sharingModelItemInvolvement": [
        {
          "@type": "PartyRevSharingModelInvolvement",
          "id": "4820",
          "name": "Mobile handset 2023 distribution",
          "description": "Mobile handset 2023 distribution of MyFirstPartner ",
          "productOffering": [
            {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            }
          ],
          "offeringPrice": [
            {
              "@type": "PartyRevSharingModelInvolPrice",
              "id": "4830",
              "name": "Mobile handset 2023 distribution price of MyFirstPartner",
              "description": "Mobile handset 2023 distribution price of MyFirstPartner",
              "productOfferingPrice": {
                "@type": "ProductOfferingPriceRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                "id": "6820",
                "name": "Mobile handset 2023 distribution price",
                "@referredType": "ProductOfferingPrice"
              },
              "partyRevSharingAlgorithm": [
                {
                  "@type": "PartyRevSharingAlgorithmRef",
                  "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
                  "id": "4840",
                  "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
                  "@referredType": "PartyRevSharingAlgorithm"
                }
              ]
            }
          ],
          "agreementItem": [
            {
              "@type": "AgreementItemRef",
              "agreementName": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
              "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
              "@referredType": "AgreementItem",
              "agreementId": "8810",
              "agreementItemId": "88101"
            }
          ]
        },
        {
          "@type": "PartyRevSharingModelInvolvement",
          "id": "4823",
          "name": "smart speakers 2023 distribution",
          "description": "smart speakers 2023 distribution of MyFirstPartner ",
          "productOffering": [
            {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
              "id": "6812",
              "name": "smart speakers 2023",
              "@referredType": "ProductOffering"
            }
          ],
          "offeringPrice": [
            {
              "@type": "PartyRevSharingModelInvolPrice",
              "id": "4832",
              "name": "smart speakers 2023 distribution price",
              "description": "smart speakers 2023 distribution price",
              "productOfferingPrice": {
                "@type": "ProductOfferingPriceRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
                "id": "6822",
                "name": "smart speakers 2023 distribution price",
                "@referredType": "ProductOfferingPrice"
              },
              "partyRevSharingAlgorithm": [
                {
                  "@type": "PartyRevSharingAlgorithmRef",
                  "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
                  "id": "4842",
                  "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
                  "@referredType": "PartyRevSharingAlgorithm"
                }
              ]
            }
          ],
          "agreementItem": [
            {
              "@type": "AgreementItemRef",
              "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
              "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
              "@referredType": "AgreementItem",
              "agreementId": "8810",
              "agreementItemId": "88102"
            }
          ]
        }
      ],
      "agreement": [
        {
          "@type": "AgreementRef",
          "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
          "id": "8810",
          "name": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
          "@referredType": "Agreement"
        }
      ]
    },
    {
      "@type": "PartyRevSharingModelItem",
      "id": "4812",
      "name": "Revenue Sharing Model of Mobi Service Providor(Owner)",
      "description": "Revenue Sharing Model of Mobi Service Providor(Owner)",
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
        "id": "2789",
        "name": "Mobi Service Providor Account",
        "@referredType": "PartyAccount",
        "description": "Mobi Service Providor Account for revenue share",
        "status": "active"
      },
      "sharingModelItemInvolvement": [
        {
          "@type": "PartyRevSharingModelInvolvement",
          "id": "4821",
          "name": "Mobile handset 2023 revenue share of Mobi Service Providor",
          "description": "Mobile handset 2023 revenue share of Mobi Service Providor",
          "productOffering": [
            {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            }
          ],
          "offeringPrice": [
            {
              "@type": "PartyRevSharingModelInvolPrice",
              "id": "4831",
              "name": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
              "description": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
              "productOfferingPrice": {
                "@type": "ProductOfferingPriceRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                "id": "6820",
                "name": "Mobile handset 2023 distribution price",
                "@referredType": "ProductOfferingPrice"
              },
              "partyRevSharingAlgorithm": [
                {
                  "@type": "PartyRevSharingAlgorithmRef",
                  "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
                  "id": "4841",
                  "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
                  "@referredType": "PartyRevSharingAlgorithm"
                }
              ]
            }
          ],
          "agreementItem": [
            {
              "@type": "AgreementItemRef",
              "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
              "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
              "@referredType": "AgreementItem",
              "agreementId": "8811",
              "agreementItemId": "88111"
            }
          ]
        }
      ],
      "agreement": [
        {
          "@type": "AgreementRef",
          "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
          "id": "8811",
          "name": "Agreement of Mobile handset 2023 distribution with Mobi Service Providor",
          "@referredType": "Agreement"
        }
      ]
    }
  ],
  "productSpecification": [
    "urn:ngsi-ld:ProductSpecification:6830",
    "urn:ngsi-ld:ProductSpecification:6831"
  ],
  "source": "Adapted from the example payload 'PartyRevSharingModel_create_application_json_example_response' of the TMF738 Revenue Sharing Model Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PartyRevSharingModel NGSI-v2 normalized Example

Here is an example of a PartyRevSharingModel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingModel:4810",
  "type": "PartyRevSharingModel",
  "tmfType": {
    "type": "Text",
    "value": "PartyRevSharingModel"
  },
  "tmfId": {
    "type": "Text",
    "value": "4810"
  },
  "name": {
    "type": "Text",
    "value": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification"
  },
  "description": {
    "type": "Text",
    "value": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "distributor",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "name": "MyFirstPartner",
          "@referredType": "Organization"
        }
      },
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "aggregator",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2778",
          "id": "2778",
          "name": "TES Aggregator",
          "@referredType": "Organization"
        }
      },
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "partyRevSharingModelItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "PartyRevSharingModelItem",
        "id": "4811",
        "name": "Revenue Sharing Model of MyFirstPartner",
        "description": "Revenue Sharing Model definition of partner myFirstPartner",
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "distributor",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
            "id": "2777",
            "name": "MyFirstPartner",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
          "id": "2788",
          "name": "MyFirstPartner Account",
          "@referredType": "PartyAccount",
          "description": "MyFirstPartner Account for revenue share",
          "status": "active"
        },
        "sharingModelItemInvolvement": [
          {
            "@type": "PartyRevSharingModelInvolvement",
            "id": "4820",
            "name": "Mobile handset 2023 distribution",
            "description": "Mobile handset 2023 distribution of MyFirstPartner ",
            "productOffering": [
              {
                "@type": "ProductOfferingRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
                "id": "6810",
                "name": "Mobile handset 2023",
                "@referredType": "ProductOffering"
              }
            ],
            "offeringPrice": [
              {
                "@type": "PartyRevSharingModelInvolPrice",
                "id": "4830",
                "name": "Mobile handset 2023 distribution price of MyFirstPartner",
                "description": "Mobile handset 2023 distribution price of MyFirstPartner",
                "productOfferingPrice": {
                  "@type": "ProductOfferingPriceRef",
                  "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                  "id": "6820",
                  "name": "Mobile handset 2023 distribution price",
                  "@referredType": "ProductOfferingPrice"
                },
                "partyRevSharingAlgorithm": [
                  {
                    "@type": "PartyRevSharingAlgorithmRef",
                    "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
                    "id": "4840",
                    "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
                    "@referredType": "PartyRevSharingAlgorithm"
                  }
                ]
              }
            ],
            "agreementItem": [
              {
                "@type": "AgreementItemRef",
                "agreementName": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
                "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
                "@referredType": "AgreementItem",
                "agreementId": "8810",
                "agreementItemId": "88101"
              }
            ]
          },
          {
            "@type": "PartyRevSharingModelInvolvement",
            "id": "4823",
            "name": "smart speakers 2023 distribution",
            "description": "smart speakers 2023 distribution of MyFirstPartner ",
            "productOffering": [
              {
                "@type": "ProductOfferingRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
                "id": "6812",
                "name": "smart speakers 2023",
                "@referredType": "ProductOffering"
              }
            ],
            "offeringPrice": [
              {
                "@type": "PartyRevSharingModelInvolPrice",
                "id": "4832",
                "name": "smart speakers 2023 distribution price",
                "description": "smart speakers 2023 distribution price",
                "productOfferingPrice": {
                  "@type": "ProductOfferingPriceRef",
                  "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
                  "id": "6822",
                  "name": "smart speakers 2023 distribution price",
                  "@referredType": "ProductOfferingPrice"
                },
                "partyRevSharingAlgorithm": [
                  {
                    "@type": "PartyRevSharingAlgorithmRef",
                    "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
                    "id": "4842",
                    "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
                    "@referredType": "PartyRevSharingAlgorithm"
                  }
                ]
              }
            ],
            "agreementItem": [
              {
                "@type": "AgreementItemRef",
                "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
                "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
                "@referredType": "AgreementItem",
                "agreementId": "8810",
                "agreementItemId": "88102"
              }
            ]
          }
        ],
        "agreement": [
          {
            "@type": "AgreementRef",
            "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
            "id": "8810",
            "name": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
            "@referredType": "Agreement"
          }
        ]
      },
      {
        "@type": "PartyRevSharingModelItem",
        "id": "4812",
        "name": "Revenue Sharing Model of Mobi Service Providor(Owner)",
        "description": "Revenue Sharing Model of Mobi Service Providor(Owner)",
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "revenueSharingModelOwner",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
            "id": "2779",
            "name": "Mobi Service Providor",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
          "id": "2789",
          "name": "Mobi Service Providor Account",
          "@referredType": "PartyAccount",
          "description": "Mobi Service Providor Account for revenue share",
          "status": "active"
        },
        "sharingModelItemInvolvement": [
          {
            "@type": "PartyRevSharingModelInvolvement",
            "id": "4821",
            "name": "Mobile handset 2023 revenue share of Mobi Service Providor",
            "description": "Mobile handset 2023 revenue share of Mobi Service Providor",
            "productOffering": [
              {
                "@type": "ProductOfferingRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
                "id": "6810",
                "name": "Mobile handset 2023",
                "@referredType": "ProductOffering"
              }
            ],
            "offeringPrice": [
              {
                "@type": "PartyRevSharingModelInvolPrice",
                "id": "4831",
                "name": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
                "description": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
                "productOfferingPrice": {
                  "@type": "ProductOfferingPriceRef",
                  "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                  "id": "6820",
                  "name": "Mobile handset 2023 distribution price",
                  "@referredType": "ProductOfferingPrice"
                },
                "partyRevSharingAlgorithm": [
                  {
                    "@type": "PartyRevSharingAlgorithmRef",
                    "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
                    "id": "4841",
                    "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
                    "@referredType": "PartyRevSharingAlgorithm"
                  }
                ]
              }
            ],
            "agreementItem": [
              {
                "@type": "AgreementItemRef",
                "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
                "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
                "@referredType": "AgreementItem",
                "agreementId": "8811",
                "agreementItemId": "88111"
              }
            ]
          }
        ],
        "agreement": [
          {
            "@type": "AgreementRef",
            "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
            "id": "8811",
            "name": "Agreement of Mobile handset 2023 distribution with Mobi Service Providor",
            "@referredType": "Agreement"
          }
        ]
      }
    ]
  },
  "productSpecification": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductSpecification:6830",
      "urn:ngsi-ld:ProductSpecification:6831"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'PartyRevSharingModel_create_application_json_example_response' of the TMF738 Revenue Sharing Model Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PartyRevSharingModel NGSI-LD key-values Example

Here is an example of a PartyRevSharingModel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingModel:4810",
  "type": "PartyRevSharingModel",
  "tmfType": "PartyRevSharingModel",
  "tmfId": "4810",
  "name": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification",
  "description": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification",
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "distributor",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
        "id": "2777",
        "name": "MyFirstPartner",
        "@referredType": "Organization"
      }
    },
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "aggregator",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2778",
        "id": "2778",
        "name": "TES Aggregator",
        "@referredType": "Organization"
      }
    },
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "revenueSharingModelOwner",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
        "id": "2779",
        "name": "Mobi Service Providor",
        "@referredType": "Organization"
      }
    }
  ],
  "partyRevSharingModelItem": [
    {
      "@type": "PartyRevSharingModelItem",
      "id": "4811",
      "name": "Revenue Sharing Model of MyFirstPartner",
      "description": "Revenue Sharing Model definition of partner myFirstPartner",
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "distributor",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "name": "MyFirstPartner",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
        "id": "2788",
        "name": "MyFirstPartner Account",
        "@referredType": "PartyAccount",
        "description": "MyFirstPartner Account for revenue share",
        "status": "active"
      },
      "sharingModelItemInvolvement": [
        {
          "@type": "PartyRevSharingModelInvolvement",
          "id": "4820",
          "name": "Mobile handset 2023 distribution",
          "description": "Mobile handset 2023 distribution of MyFirstPartner ",
          "productOffering": [
            {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            }
          ],
          "offeringPrice": [
            {
              "@type": "PartyRevSharingModelInvolPrice",
              "id": "4830",
              "name": "Mobile handset 2023 distribution price of MyFirstPartner",
              "description": "Mobile handset 2023 distribution price of MyFirstPartner",
              "productOfferingPrice": {
                "@type": "ProductOfferingPriceRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                "id": "6820",
                "name": "Mobile handset 2023 distribution price",
                "@referredType": "ProductOfferingPrice"
              },
              "partyRevSharingAlgorithm": [
                {
                  "@type": "PartyRevSharingAlgorithmRef",
                  "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
                  "id": "4840",
                  "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
                  "@referredType": "PartyRevSharingAlgorithm"
                }
              ]
            }
          ],
          "agreementItem": [
            {
              "@type": "AgreementItemRef",
              "agreementName": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
              "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
              "@referredType": "AgreementItem",
              "agreementId": "8810",
              "agreementItemId": "88101"
            }
          ]
        },
        {
          "@type": "PartyRevSharingModelInvolvement",
          "id": "4823",
          "name": "smart speakers 2023 distribution",
          "description": "smart speakers 2023 distribution of MyFirstPartner ",
          "productOffering": [
            {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
              "id": "6812",
              "name": "smart speakers 2023",
              "@referredType": "ProductOffering"
            }
          ],
          "offeringPrice": [
            {
              "@type": "PartyRevSharingModelInvolPrice",
              "id": "4832",
              "name": "smart speakers 2023 distribution price",
              "description": "smart speakers 2023 distribution price",
              "productOfferingPrice": {
                "@type": "ProductOfferingPriceRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
                "id": "6822",
                "name": "smart speakers 2023 distribution price",
                "@referredType": "ProductOfferingPrice"
              },
              "partyRevSharingAlgorithm": [
                {
                  "@type": "PartyRevSharingAlgorithmRef",
                  "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
                  "id": "4842",
                  "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
                  "@referredType": "PartyRevSharingAlgorithm"
                }
              ]
            }
          ],
          "agreementItem": [
            {
              "@type": "AgreementItemRef",
              "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
              "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
              "@referredType": "AgreementItem",
              "agreementId": "8810",
              "agreementItemId": "88102"
            }
          ]
        }
      ],
      "agreement": [
        {
          "@type": "AgreementRef",
          "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
          "id": "8810",
          "name": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
          "@referredType": "Agreement"
        }
      ]
    },
    {
      "@type": "PartyRevSharingModelItem",
      "id": "4812",
      "name": "Revenue Sharing Model of Mobi Service Providor(Owner)",
      "description": "Revenue Sharing Model of Mobi Service Providor(Owner)",
      "relatedParty": {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      },
      "partyAccount": {
        "@type": "PartyAccountRef",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
        "id": "2789",
        "name": "Mobi Service Providor Account",
        "@referredType": "PartyAccount",
        "description": "Mobi Service Providor Account for revenue share",
        "status": "active"
      },
      "sharingModelItemInvolvement": [
        {
          "@type": "PartyRevSharingModelInvolvement",
          "id": "4821",
          "name": "Mobile handset 2023 revenue share of Mobi Service Providor",
          "description": "Mobile handset 2023 revenue share of Mobi Service Providor",
          "productOffering": [
            {
              "@type": "ProductOfferingRef",
              "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
              "id": "6810",
              "name": "Mobile handset 2023",
              "@referredType": "ProductOffering"
            }
          ],
          "offeringPrice": [
            {
              "@type": "PartyRevSharingModelInvolPrice",
              "id": "4831",
              "name": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
              "description": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
              "productOfferingPrice": {
                "@type": "ProductOfferingPriceRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                "id": "6820",
                "name": "Mobile handset 2023 distribution price",
                "@referredType": "ProductOfferingPrice"
              },
              "partyRevSharingAlgorithm": [
                {
                  "@type": "PartyRevSharingAlgorithmRef",
                  "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
                  "id": "4841",
                  "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
                  "@referredType": "PartyRevSharingAlgorithm"
                }
              ]
            }
          ],
          "agreementItem": [
            {
              "@type": "AgreementItemRef",
              "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
              "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
              "@referredType": "AgreementItem",
              "agreementId": "8811",
              "agreementItemId": "88111"
            }
          ]
        }
      ],
      "agreement": [
        {
          "@type": "AgreementRef",
          "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
          "id": "8811",
          "name": "Agreement of Mobile handset 2023 distribution with Mobi Service Providor",
          "@referredType": "Agreement"
        }
      ]
    }
  ],
  "productSpecification": [
    "urn:ngsi-ld:ProductSpecification:6830",
    "urn:ngsi-ld:ProductSpecification:6831"
  ],
  "source": "Adapted from the example payload 'PartyRevSharingModel_create_application_json_example_response' of the TMF738 Revenue Sharing Model Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingModel/context.jsonld"
  ]
}
```

</details>

#### PartyRevSharingModel NGSI-LD normalized Example

Here is an example of a PartyRevSharingModel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartyRevSharingModel:4810",
  "type": "PartyRevSharingModel",
  "tmfType": {
    "type": "Property",
    "value": "PartyRevSharingModel"
  },
  "tmfId": {
    "type": "Property",
    "value": "4810"
  },
  "name": {
    "type": "Property",
    "value": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification"
  },
  "description": {
    "type": "Property",
    "value": "Revenue Sharing Model of Mobile handset and smart speaker 2023 product specification"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "distributor",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
          "id": "2777",
          "name": "MyFirstPartner",
          "@referredType": "Organization"
        }
      },
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "aggregator",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2778",
          "id": "2778",
          "name": "TES Aggregator",
          "@referredType": "Organization"
        }
      },
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "revenueSharingModelOwner",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
          "id": "2779",
          "name": "Mobi Service Providor",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "partyRevSharingModelItem": {
    "type": "Property",
    "value": [
      {
        "@type": "PartyRevSharingModelItem",
        "id": "4811",
        "name": "Revenue Sharing Model of MyFirstPartner",
        "description": "Revenue Sharing Model definition of partner myFirstPartner",
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "distributor",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2777",
            "id": "2777",
            "name": "MyFirstPartner",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2788",
          "id": "2788",
          "name": "MyFirstPartner Account",
          "@referredType": "PartyAccount",
          "description": "MyFirstPartner Account for revenue share",
          "status": "active"
        },
        "sharingModelItemInvolvement": [
          {
            "@type": "PartyRevSharingModelInvolvement",
            "id": "4820",
            "name": "Mobile handset 2023 distribution",
            "description": "Mobile handset 2023 distribution of MyFirstPartner ",
            "productOffering": [
              {
                "@type": "ProductOfferingRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
                "id": "6810",
                "name": "Mobile handset 2023",
                "@referredType": "ProductOffering"
              }
            ],
            "offeringPrice": [
              {
                "@type": "PartyRevSharingModelInvolPrice",
                "id": "4830",
                "name": "Mobile handset 2023 distribution price of MyFirstPartner",
                "description": "Mobile handset 2023 distribution price of MyFirstPartner",
                "productOfferingPrice": {
                  "@type": "ProductOfferingPriceRef",
                  "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                  "id": "6820",
                  "name": "Mobile handset 2023 distribution price",
                  "@referredType": "ProductOfferingPrice"
                },
                "partyRevSharingAlgorithm": [
                  {
                    "@type": "PartyRevSharingAlgorithmRef",
                    "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4840",
                    "id": "4840",
                    "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price  of MyFirstPartner",
                    "@referredType": "PartyRevSharingAlgorithm"
                  }
                ]
              }
            ],
            "agreementItem": [
              {
                "@type": "AgreementItemRef",
                "agreementName": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
                "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
                "@referredType": "AgreementItem",
                "agreementId": "8810",
                "agreementItemId": "88101"
              }
            ]
          },
          {
            "@type": "PartyRevSharingModelInvolvement",
            "id": "4823",
            "name": "smart speakers 2023 distribution",
            "description": "smart speakers 2023 distribution of MyFirstPartner ",
            "productOffering": [
              {
                "@type": "ProductOfferingRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6812",
                "id": "6812",
                "name": "smart speakers 2023",
                "@referredType": "ProductOffering"
              }
            ],
            "offeringPrice": [
              {
                "@type": "PartyRevSharingModelInvolPrice",
                "id": "4832",
                "name": "smart speakers 2023 distribution price",
                "description": "smart speakers 2023 distribution price",
                "productOfferingPrice": {
                  "@type": "ProductOfferingPriceRef",
                  "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6822",
                  "id": "6822",
                  "name": "smart speakers 2023 distribution price",
                  "@referredType": "ProductOfferingPrice"
                },
                "partyRevSharingAlgorithm": [
                  {
                    "@type": "PartyRevSharingAlgorithmRef",
                    "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4842",
                    "id": "4842",
                    "name": "distribute charge revenue share calculate policy for smart speakers 2023 distribution price",
                    "@referredType": "PartyRevSharingAlgorithm"
                  }
                ]
              }
            ],
            "agreementItem": [
              {
                "@type": "AgreementItemRef",
                "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
                "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
                "@referredType": "AgreementItem",
                "agreementId": "8810",
                "agreementItemId": "88102"
              }
            ]
          }
        ],
        "agreement": [
          {
            "@type": "AgreementRef",
            "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8810",
            "id": "8810",
            "name": "Agreement of Mobile handset 2023 distribution with MyFirstPartner",
            "@referredType": "Agreement"
          }
        ]
      },
      {
        "@type": "PartyRevSharingModelItem",
        "id": "4812",
        "name": "Revenue Sharing Model of Mobi Service Providor(Owner)",
        "description": "Revenue Sharing Model of Mobi Service Providor(Owner)",
        "relatedParty": {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "revenueSharingModelOwner",
          "partyOrPartyRole": {
            "@type": "PartyRef",
            "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/organization/2779",
            "id": "2779",
            "name": "Mobi Service Providor",
            "@referredType": "Organization"
          }
        },
        "partyAccount": {
          "@type": "PartyAccountRef",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/PartyAccount/2789",
          "id": "2789",
          "name": "Mobi Service Providor Account",
          "@referredType": "PartyAccount",
          "description": "Mobi Service Providor Account for revenue share",
          "status": "active"
        },
        "sharingModelItemInvolvement": [
          {
            "@type": "PartyRevSharingModelInvolvement",
            "id": "4821",
            "name": "Mobile handset 2023 revenue share of Mobi Service Providor",
            "description": "Mobile handset 2023 revenue share of Mobi Service Providor",
            "productOffering": [
              {
                "@type": "ProductOfferingRef",
                "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOffering/6810",
                "id": "6810",
                "name": "Mobile handset 2023",
                "@referredType": "ProductOffering"
              }
            ],
            "offeringPrice": [
              {
                "@type": "PartyRevSharingModelInvolPrice",
                "id": "4831",
                "name": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
                "description": "Mobile handset 2023 distribution price for revenue share of Mobi Service Providor",
                "productOfferingPrice": {
                  "@type": "ProductOfferingPriceRef",
                  "href": "https://mycsp.com:8080/tmf-api/ProductManagement/v5/ProductOfferingPrice/6820",
                  "id": "6820",
                  "name": "Mobile handset 2023 distribution price",
                  "@referredType": "ProductOfferingPrice"
                },
                "partyRevSharingAlgorithm": [
                  {
                    "@type": "PartyRevSharingAlgorithmRef",
                    "href": "https://mycsp.com:8080/tmf-api/PartyRevSharingModelManagement/v5/PartyRevSharingAlgorithm/4841",
                    "id": "4841",
                    "name": "distribute charge revenue share calculate policy for Mobile handset 2023 distribution price of Mobi Service Providor",
                    "@referredType": "PartyRevSharingAlgorithm"
                  }
                ]
              }
            ],
            "agreementItem": [
              {
                "@type": "AgreementItemRef",
                "agreementName": "Agreement of smart speakers 2023 distribution with MyFirstPartner",
                "agreementHref": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
                "@referredType": "AgreementItem",
                "agreementId": "8811",
                "agreementItemId": "88111"
              }
            ]
          }
        ],
        "agreement": [
          {
            "@type": "AgreementRef",
            "href": "https://mycsp.com:8080/tmf-api/AgreementManagement/v5/Agreement/8811",
            "id": "8811",
            "name": "Agreement of Mobile handset 2023 distribution with Mobi Service Providor",
            "@referredType": "Agreement"
          }
        ]
      }
    ]
  },
  "productSpecification": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductSpecification:6830",
      "urn:ngsi-ld:ProductSpecification:6831"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'PartyRevSharingModel_create_application_json_example_response' of the TMF738 Revenue Sharing Model Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PartyRevSharingModel/context.jsonld"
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
