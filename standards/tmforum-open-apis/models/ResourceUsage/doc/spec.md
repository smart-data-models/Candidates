<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourceUsage
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An occurrence of usage on a Resource,derived from various Service usages. It is comprised of characteristics, which represent attributes of service usage. (TM Forum TMF771 Resource Usage Management 5.0.0, OpenAPI component ResourceUsage; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourceUsage:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourceUsage'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourceUsage' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceUsage:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `usageDate[date-time]`: Date of usage. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageDate](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageDate)
- `description[string]`: Description of resource usage. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/description](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/description)
- `usageType[string]`: Type of usage. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageType](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageType)
- `isBundle[boolean]`: isBundle determines whether usage represents a single usage (false), or a bundle of usages specifications (true). Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/isBundle](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/isBundle)
- `usageCharacteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageCharacteristic](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageCharacteristic)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/relatedParty](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/relatedParty)
- `resource[uri]`: Resource reference, for when Resource is used by other entities. In TMF this is a ResourceRef object; here the NGSI-LD id of the referenced Resource entity (urn:ngsi-ld:Resource:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/resource](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/resource)
- `usageSpecification[uri]`: ResourceUsageSpecification reference. ResourceUsageSpecification is a detailed description of a usage event that are of interest to the business and can have charges applied to it. It is comprised of characteristics, which define all attributes known for a particular type of usage. In TMF this is a ResourceUsageSpecificationRef object; here the NGSI-LD id of the referenced ResourceUsageSpecification entity (urn:ngsi-ld:ResourceUsageSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageSpecification](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageSpecification)
- `bundledResourceUsage[array]`: Relationship to Resource Usage in bundle. In TMF this is an array of ResourceUsageRef objects; here the NGSI-LD ids of the referenced ResourceUsage entities (urn:ngsi-ld:ResourceUsage:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/bundledResourceUsage](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/bundledResourceUsage)
- `externalIdentifier[array]`: A list of external identifiers assoicated with this resource usage. Model: [https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/externalIdentifier](https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/externalIdentifier)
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
ResourceUsage:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourceUsage:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourceUsage
      description: NGSI-LD Entity type. It must be equal to 'ResourceUsage'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourceUsage'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceUsage:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    usageDate:
      type: string
      format: date-time
      examples:
      - '2020-09-21T09:13:16-07:00'
      description: Date of usage
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageDate
    description:
      type: string
      examples:
      - Voicemail Retrieval
      description: Description of resource usage
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/description
    usageType:
      type: string
      description: Type of usage
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageType
    isBundle:
      type: boolean
      description: isBundle determines whether usage represents a single usage (false), or a bundle of usages specifications (true).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/isBundle
    usageCharacteristic:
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
        - id:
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
            description: Collection of characteristic relationships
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
              - id:
                  type: string
                  description: Unique identifier of the characteristic
                relationshipType:
                  type: string
                  description: The type of relationship
      description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageCharacteristic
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
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/relatedParty
    resource:
      type: string
      format: uri
      description: Resource reference, for when Resource is used by other entities. In TMF this is a ResourceRef object; here the NGSI-LD id of the referenced Resource entity (urn:ngsi-ld:Resource:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/resource
    usageSpecification:
      type: string
      format: uri
      description: ResourceUsageSpecification reference. ResourceUsageSpecification is a detailed description of a usage event that are of interest to the business and can have charges applied to it. It is comprised of characteristics, which define all attributes known for a particular type of usage. In TMF this is a ResourceUsageSpecificationRef object; here the NGSI-LD id of the referenced ResourceUsageSpecification entity (urn:ngsi-ld:ResourceUsageSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/usageSpecification
    bundledResourceUsage:
      type: array
      items:
        type: string
        format: uri
      description: Relationship to Resource Usage in bundle. In TMF this is an array of ResourceUsageRef objects; here the NGSI-LD ids of the referenced ResourceUsage entities (urn:ngsi-ld:ResourceUsage:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/bundledResourceUsage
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
      description: A list of external identifiers assoicated with this resource usage
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF771_ResourceUsage/blob/v5.0.0/TMF771-Resource_Usage_Management-v5.0.0.oas.yaml#/components/schemas/ResourceUsage/properties/externalIdentifier
  type: object
  description: An occurrence of usage on a Resource,derived from various Service usages. It is comprised of characteristics, which represent attributes of service usage. (TM Forum TMF771 Resource Usage Management 5.0.0, OpenAPI component ResourceUsage; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceUsage/schema.json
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

#### ResourceUsage NGSI-v2 key-values Example

Here is an example of a ResourceUsage in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceUsage:5130d5131a23",
  "type": "ResourceUsage",
  "tmfType": "ResourceUsage",
  "tmfId": "5130d5131a23",
  "usageDate": "2024-08-25T12:19:14Z",
  "usageType": "DATA",
  "usageCharacteristic": [
    {
      "@type": "StringCharacteristic",
      "name": "direction",
      "valueType": "string",
      "value": "download"
    },
    {
      "@type": "StringCharacteristic",
      "name": "dataTransfered",
      "valueType": "string",
      "value": "20"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "Organization",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "http://api.csp.com/tmf-api/partyManagement/organization/8a41-d6451fe98963",
        "id": "8a41-d6451fe98963"
      }
    }
  ],
  "resource": "urn:ngsi-ld:Resource:qerr-475",
  "usageSpecification": "urn:ngsi-ld:ResourceUsageSpecification:af59-b504c742900e",
  "source": "Adapted from the example payload 'Resource_Usage_retrieve_example_response' of the TMF771 Resource Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ResourceUsage NGSI-v2 normalized Example

Here is an example of a ResourceUsage in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceUsage:5130d5131a23",
  "type": "ResourceUsage",
  "tmfType": {
    "type": "Text",
    "value": "ResourceUsage"
  },
  "tmfId": {
    "type": "Text",
    "value": "5130d5131a23"
  },
  "usageDate": {
    "type": "DateTime",
    "value": "2024-08-25T12:19:14Z"
  },
  "usageType": {
    "type": "Text",
    "value": "DATA"
  },
  "usageCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "StringCharacteristic",
        "name": "direction",
        "valueType": "string",
        "value": "download"
      },
      {
        "@type": "StringCharacteristic",
        "name": "dataTransfered",
        "valueType": "string",
        "value": "20"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "Organization",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "http://api.csp.com/tmf-api/partyManagement/organization/8a41-d6451fe98963",
          "id": "8a41-d6451fe98963"
        }
      }
    ]
  },
  "resource": {
    "type": "URL",
    "value": "urn:ngsi-ld:Resource:qerr-475"
  },
  "usageSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ResourceUsageSpecification:af59-b504c742900e"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Resource_Usage_retrieve_example_response' of the TMF771 Resource Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ResourceUsage NGSI-LD key-values Example

Here is an example of a ResourceUsage in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceUsage:5130d5131a23",
  "type": "ResourceUsage",
  "tmfType": "ResourceUsage",
  "tmfId": "5130d5131a23",
  "usageDate": "2024-08-25T12:19:14Z",
  "usageType": "DATA",
  "usageCharacteristic": [
    {
      "@type": "StringCharacteristic",
      "name": "direction",
      "valueType": "string",
      "value": "download"
    },
    {
      "@type": "StringCharacteristic",
      "name": "dataTransfered",
      "valueType": "string",
      "value": "20"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "Organization",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "href": "http://api.csp.com/tmf-api/partyManagement/organization/8a41-d6451fe98963",
        "id": "8a41-d6451fe98963"
      }
    }
  ],
  "resource": "urn:ngsi-ld:Resource:qerr-475",
  "usageSpecification": "urn:ngsi-ld:ResourceUsageSpecification:af59-b504c742900e",
  "source": "Adapted from the example payload 'Resource_Usage_retrieve_example_response' of the TMF771 Resource Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceUsage/context.jsonld"
  ]
}
```

</details>

#### ResourceUsage NGSI-LD normalized Example

Here is an example of a ResourceUsage in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceUsage:5130d5131a23",
  "type": "ResourceUsage",
  "tmfType": {
    "type": "Property",
    "value": "ResourceUsage"
  },
  "tmfId": {
    "type": "Property",
    "value": "5130d5131a23"
  },
  "usageDate": {
    "type": "Property",
    "value": "2024-08-25T12:19:14Z"
  },
  "usageType": {
    "type": "Property",
    "value": "DATA"
  },
  "usageCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "StringCharacteristic",
        "name": "direction",
        "valueType": "string",
        "value": "download"
      },
      {
        "@type": "StringCharacteristic",
        "name": "dataTransfered",
        "valueType": "string",
        "value": "20"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "Organization",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "href": "http://api.csp.com/tmf-api/partyManagement/organization/8a41-d6451fe98963",
          "id": "8a41-d6451fe98963"
        }
      }
    ]
  },
  "resource": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Resource:qerr-475"
  },
  "usageSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ResourceUsageSpecification:af59-b504c742900e"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Resource_Usage_retrieve_example_response' of the TMF771 Resource Usage Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceUsage/context.jsonld"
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
