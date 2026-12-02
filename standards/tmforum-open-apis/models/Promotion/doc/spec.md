<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Promotion
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Promotion is used to provide the additional discount, voucher, bonus or gift to the customer who meets the pre-defined criteria. Using promotion, the enterprise is able to attract the users and encourage more consumption, especially continuous purchases. Normally Promotion is not regarded as one type of product or product offering. It is often applied when the customer buys the product offerings with the price or amount surpassing the certain limit. (TM Forum TMF671 Promotion Management 4.1.0, Swagger definition Promotion; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Promotion:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Promotion'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Promotion:&lt;tmfId&gt;. Unique identifier of promotion. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/id](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/id)
- `href[string]`: Hyperlink to access the promotion. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/href](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/href)
- `description[string]`: Details about the purpose of this promotion. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/description](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/description)
- `lastUpdate[date-time]`: Latest update date of promotion. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/lastUpdate](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/lastUpdate)
- `lifecycleStatus[string]`: Value of promotion status. Our suggestion would be: draft/test/waitForApproval/release/suspend/retirement. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/lifecycleStatus)
- `name[string]`: Name of promotion. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/name](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/name)
- `promotionType[string]`: Type of promotion. The basic type are Award/Discount/Reduction. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/promotionType](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/promotionType)
- `attachment[array]`: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/attachment](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/attachment)
- `pattern[array]`: Contains the conditions and benefits of the promotion toan eligible party. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/pattern](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/pattern)
- `validFor[object]`: The period for which the promotion is valid. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/validFor](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). The base type for use in polymorphic collections. Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@baseType](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A link to the schema describing a resource (for type extension). Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@schemaLocation](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Promotion' or a sub-class / extension name. The class type of the actual resource (for type extension). Model: [https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@type](https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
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
Promotion:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Promotion:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Promotion
      description: NGSI-LD Entity type. It must be equal to 'Promotion'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Promotion:<tmfId>. Unique identifier of promotion.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/id
    href:
      type: string
      description: Hyperlink to access the promotion.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/href
    description:
      type: string
      description: Details about the purpose of this promotion.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: Latest update date of promotion.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: 'Value of promotion status. Our suggestion would be: draft/test/waitForApproval/release/suspend/retirement.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/lifecycleStatus
    name:
      type: string
      description: Name of promotion.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/name
    promotionType:
      type: string
      description: Type of promotion. The basic type are Award/Discount/Reduction.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/promotionType
    attachment:
      type: array
      items:
        type: object
        description: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture.
        properties:
          id:
            examples:
            - 4aafacbd-11ff-4dc8-b445-305f2215715f
            type: string
            description: Unique identifier for this particular attachment
          href:
            examples:
            - http://host/Attachment/4aafacbd-11ff-4dc8-b445-305f2215715f
            type: string
            format: uri
            description: URI for this Attachment
          attachmentType:
            examples:
            - video
            type: string
            description: Attachment type such as video, picture
          content:
            type: string
            format: base64
            description: The actual contents of the attachment object, if embedded, encoded as base64
          description:
            examples:
            - Photograph of the Product
            type: string
            description: A narrative text describing the content of the attachment
          mimeType:
            type: string
            description: Attachment mime type such as extension file for video, picture and document
          name:
            type: string
            description: The name of the attachment
          url:
            examples:
            - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
            type: string
            format: uri
            description: Uniform Resource Locator, is a web page address (a subset of URI)
          size:
            type: object
            description: The size of the attachment.
            properties:
              amount:
                default: 1
                type: number
                format: float
                description: Numeric value in a given unit
              units:
                type: string
                description: Unit
          validFor:
            type: object
            description: The period of time for which the attachment is valid
            properties:
              endDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format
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
      description: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/attachment
    pattern:
      type: array
      items:
        type: object
        description: Contains the conditions and benefits of the promotion toan eligible party
        required:
        - action
        - criteriaGroup
        properties:
          id:
            type: string
            description: Unique identifier of promotion pattern.
          criteriaGroupLogicalRelationship:
            type: string
            description: Logical relation followed by the criteria group.
          description:
            type: string
            description: Small description to clarify the pattern details.
          name:
            type: string
            description: Alias to promotion pattern. This way is easily mentioned.
          priority:
            type: integer
            description: Priority. Smaller number means high.
          action:
            type: array
            items:
              type: object
              description: Action of the promotion. When the customer meets the conditions in the promotion pattern, the customer can be given the benefits in the action.
              required:
              - actionType
              properties:
                id:
                  type: string
                  description: Unique identifier.
                actionType:
                  type: string
                  description: 'Action type can be one of the following: voice (minute), data (MB), data (GB), SMS, bonus point, physical gift, voucher, promotion code, an existing offering, currency.'
                actionValue:
                  type: string
                  description: 'When the Promotion type is 1: Award, it means the amount or value of the awards decided by actionType, such as: Amount of gift, Amount of bonus, Value of discount; • When the Promotion type is 2: Discount, it means the value of the discount; • When the Promotion type is 3: reduction, it means the value of the reduced money.'
                actionEntityRef:
                  type: object
                  description: 'It refers to the entity which is impacted by the promotion action. • When the Promotion type is 1: Award, the actionEntityRef is the party account; • When the Promotion type is 2: Discount, it is the product offering; • When the Promotion type is 3: Reduction, it is the product offering also.'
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
                  description: The base type for use in polymorphic collections
                '@schemaLocation':
                  type: string
                  description: A link to the schema describing a resource (for type extension).
                '@type':
                  type: string
                  description: The class type of the actual resource (for type extension).
            minItems: 1
          criteriaGroup:
            type: array
            items:
              type: object
              description: Set of group criteria to promotion. Fulfilling these criteria, parties will receice benefits
              required:
              - criteria
              properties:
                id:
                  type: string
                  description: Unique Identifier
                criteriaLogicalRelationship:
                  type: string
                  description: Logical relation followed by all criteria.
                groupName:
                  type: string
                  description: Name of the group to be easily identified
                criteria:
                  type: array
                  items:
                    type: object
                    description: Set of criteria to be followed by all parties.
                    required:
                    - criteriaOperator
                    - criteriaParameter
                    - criteriaValue
                    properties:
                      id:
                        type: string
                        description: Unique identifier.
                      criteriaOperator:
                        type: string
                        description: 'Logic operator of this criteria instruction: ''='' or ''>'' or ''<'' or ''>='' or ''<='' or ''<>''.'
                      criteriaParameter:
                        type: string
                        description: The parameter (factor) of the criteria.The basic factors are abstracted from these data sources.There are several detail parameters.
                      criteriaValue:
                        type: string
                        description: The value is filled for the comparison of the criteria.
                      '@baseType':
                        type: string
                        description: The base type for use in polymorphic collections
                      '@schemaLocation':
                        type: string
                        description: A link to the schema describing a resource (for type extension).
                      '@type':
                        type: string
                        description: The class type of the actual resource (for type extension).
                  minItems: 1
                '@baseType':
                  type: string
                  description: The base type for use in polymorphic collections
                '@schemaLocation':
                  type: string
                  description: A link to the schema describing a resource (for type extension).
                '@type':
                  type: string
                  description: The class type of the actual resource (for type extension).
            minItems: 1
          validFor:
            type: object
            description: The period for which the promotion pattern is valid.
            properties:
              endDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format
          '@baseType':
            type: string
            description: The base type for use in polymorphic collections
          '@schemaLocation':
            type: string
            description: A link to the schema describing a resource (for type extension).
          '@type':
            type: string
            description: The class type of the actual resource (for type extension).
      description: Contains the conditions and benefits of the promotion toan eligible party
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/pattern
    validFor:
      type: object
      description: The period for which the promotion is valid.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/validFor
      properties:
        endDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          examples:
          - '1985-04-12T23:20:50.52Z'
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). The base type for use in polymorphic collections.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A link to the schema describing a resource (for type extension).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Promotion'' or a sub-class / extension name. The class type of the actual resource (for type extension).'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF671_Promotion/blob/v4.1.0/TMF671_Promotion_Management_API_v4.1.0_swagger.json#/definitions/Promotion/properties/@type
  type: object
  description: Promotion is used to provide the additional discount, voucher, bonus or gift to the customer who meets the pre-defined criteria. Using promotion, the enterprise is able to attract the users and encourage more consumption, especially continuous purchases. Normally Promotion is not regarded as one type of product or product offering. It is often applied when the customer buys the product offerings with the price or amount surpassing the certain limit. (TM Forum TMF671 Promotion Management 4.1.0, Swagger definition Promotion; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Promotion/schema.json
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

#### Promotion NGSI-v2 key-values Example

Here is an example of a Promotion in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Promotion:626a54d3-0000-4000-8000-7d402d449d6d",
  "type": "Promotion",
  "tmfId": "626a54d3-0000-4000-8000-7d402d449d6d",
  "tmfType": "Promotion",
  "description": "Illustrative Promotion (synthetic example generated from the TMF671 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example Promotion",
  "promotionType": "example promotionType",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF671 Promotion Management 4.1.0 Swagger schema (the specification has no example payload for Promotion); values are placeholders, not real data."
}
```

</details>

#### Promotion NGSI-v2 normalized Example

Here is an example of a Promotion in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Promotion:626a54d3-0000-4000-8000-7d402d449d6d",
  "type": "Promotion",
  "tmfId": {
    "type": "Text",
    "value": "626a54d3-0000-4000-8000-7d402d449d6d"
  },
  "tmfType": {
    "type": "Text",
    "value": "Promotion"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Promotion (synthetic example generated from the TMF671 schema)."
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Text",
    "value": "Example Promotion"
  },
  "promotionType": {
    "type": "Text",
    "value": "example promotionType"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF671 Promotion Management 4.1.0 Swagger schema (the specification has no example payload for Promotion); values are placeholders, not real data."
  }
}
```

</details>

#### Promotion NGSI-LD key-values Example

Here is an example of a Promotion in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Promotion:626a54d3-0000-4000-8000-7d402d449d6d",
  "type": "Promotion",
  "tmfId": "626a54d3-0000-4000-8000-7d402d449d6d",
  "tmfType": "Promotion",
  "description": "Illustrative Promotion (synthetic example generated from the TMF671 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example Promotion",
  "promotionType": "example promotionType",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF671 Promotion Management 4.1.0 Swagger schema (the specification has no example payload for Promotion); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Promotion/context.jsonld"
  ]
}
```

</details>

#### Promotion NGSI-LD normalized Example

Here is an example of a Promotion in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Promotion:626a54d3-0000-4000-8000-7d402d449d6d",
  "type": "Promotion",
  "tmfId": {
    "type": "Property",
    "value": "626a54d3-0000-4000-8000-7d402d449d6d"
  },
  "tmfType": {
    "type": "Property",
    "value": "Promotion"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Promotion (synthetic example generated from the TMF671 schema)."
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Property",
    "value": "Example Promotion"
  },
  "promotionType": {
    "type": "Property",
    "value": "example promotionType"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF671 Promotion Management 4.1.0 Swagger schema (the specification has no example payload for Promotion); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Promotion/context.jsonld"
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
