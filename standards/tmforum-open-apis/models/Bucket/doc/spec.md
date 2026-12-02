<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Bucket
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A bucket (called UsageVolumProduct in the SID Model) represents and tracks a quantity of usage (remaining or consumed). It could be either a quantity or an amount in a currency. It can represent a fixed number of SMS,MMS, call minutes, quantity of data and so on (TM Forum TMF654 Prepay Balance Management 4.0.0, Swagger definition Bucket; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Bucket:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Bucket'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Bucket:&lt;tmfId&gt;. Unique Identifier within the server for the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/id](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/id)
- `href[string]`: A resource URI pointing to the resource in the OB that stores the detailed information for the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/href](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/href)
- `confirmationDate[date-time]`: Date when the deduction was confirmed in the server. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/confirmationDate](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/confirmationDate)
- `description[string]`: Text describing the contents of the balance managed by the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/description](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/description)
- `isShared[boolean]`: True if the bucket is shared between several devices or users. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/isShared](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/isShared)
- `name[string]`: Friendly name to identify the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/name](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/name)
- `remainingValueName[string]`: Remaining amount in a formatted string for the bucket given in the balance unit (for example 1.9 Gb). This formatted string could be used for display needs for example. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/remainingValueName](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/remainingValueName)
- `requestedDate[date-time]`: Date when the deduction request was received in the server. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/requestedDate](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/requestedDate)
- `logicalResource[array]`: reference to the LogicalResource eg MSISDN. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/logicalResource](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/logicalResource)
- `partyAccount[uri]`: A reference to the account that owns the bucket. In TMF this is a PartyAccountRef object; here the NGSI-LD id of the referenced PartyAccount entity (urn:ngsi-ld:PartyAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/partyAccount](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/partyAccount)
- `product[array]`: In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/product](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/product)
- `relatedParty[array]`: Used to provide information about any other entity with relation to the balance, for instance to define customer hierarchy for the balance (e.g.: customerId, userId, ). Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/relatedParty](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/relatedParty)
- `remainingValue[object]`: Indicate the amount on the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/remainingValue](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/remainingValue)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `reservedValue[object]`: Indicate the amount reserved on the bucket. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/reservedValue](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/reservedValue)
  - `amount[float]`: Numeric value in a given unit
  - `units[string]`: Unit
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `status[string]`: status for the bucket. active, expired, suspended. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/status](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/status)
- `usageType[string]`: defines the type of the underlying Balance eg data,voice, any currency eg EUR, USD etc. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/usageType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/usageType)
- `validFor[object]`: The period for which the balance in the bucket is valid. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/validFor](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@baseType](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@schemaLocation](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Bucket' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@type](https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@type)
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
Bucket:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Bucket:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Bucket
      description: NGSI-LD Entity type. It must be equal to 'Bucket'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Bucket:<tmfId>. Unique Identifier within the server for the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/id
    href:
      type: string
      description: A resource URI pointing to the resource in the OB that stores the detailed information for the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/href
    confirmationDate:
      type: string
      format: date-time
      description: Date when the deduction was confirmed in the server
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/confirmationDate
    description:
      type: string
      description: Text describing the contents of the balance managed by the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/description
    isShared:
      type: boolean
      description: True if the bucket is shared between several devices or users
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/isShared
    name:
      type: string
      description: Friendly name to identify the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/name
    remainingValueName:
      type: string
      description: Remaining amount in a formatted string for the bucket given in the balance unit (for example 1.9 Gb). This formatted string could be used for display needs for example
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/remainingValueName
    requestedDate:
      type: string
      format: date-time
      description: Date when the deduction request was received in the server
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/requestedDate
    logicalResource:
      type: array
      items:
        type: object
        description: reference to the LogicalResource eg MSISDN
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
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
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
        required:
        - id
      description: reference to the LogicalResource eg MSISDN
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/logicalResource
    partyAccount:
      type: string
      format: uri
      description: A reference to the account that owns the bucket. In TMF this is a PartyAccountRef object; here the NGSI-LD id of the referenced PartyAccount entity (urn:ngsi-ld:PartyAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/partyAccount
    product:
      type: array
      items:
        type: string
        format: uri
      description: In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/product
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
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
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: 'Used to provide information about any other entity with relation to the balance, for instance to define customer hierarchy for the balance (e.g.: customerId, userId, )'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/relatedParty
    remainingValue:
      type: object
      description: Indicate the amount on the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/remainingValue
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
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
    reservedValue:
      type: object
      description: Indicate the amount reserved on the bucket
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/reservedValue
      properties:
        amount:
          default: 1
          type: number
          format: float
          description: Numeric value in a given unit
        units:
          type: string
          description: Unit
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
    status:
      type: string
      enum:
      - active
      - suspended
      - expired
      description: status for the bucket. active, expired, suspended
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/status
    usageType:
      type: string
      enum:
      - monetary
      - voice
      - data
      - sms
      - other
      description: defines the type of the underlying Balance eg data,voice, any currency eg EUR, USD etc
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/usageType
    validFor:
      type: object
      description: The period for which the balance in the bucket is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/validFor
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
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Bucket'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF654_PrepayBalanceManagement/blob/v4.0.0/TMF654-PrepayBalance-v4.0.0.swagger.json#/definitions/Bucket/properties/@type
  type: object
  description: A bucket (called UsageVolumProduct in the SID Model) represents and tracks a quantity of usage (remaining or consumed). It could be either a quantity or an amount in a currency. It can represent a fixed number of SMS,MMS, call minutes, quantity of data and so on (TM Forum TMF654 Prepay Balance Management 4.0.0, Swagger definition Bucket; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Bucket/schema.json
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

#### Bucket NGSI-v2 key-values Example

Here is an example of a Bucket in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "type": "Bucket",
  "tmfId": "30edf70d-0000-4000-8000-b68aa84f05d3",
  "tmfType": "Bucket",
  "confirmationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative Bucket (synthetic example generated from the TMF654 schema).",
  "isShared": true,
  "name": "Example Bucket",
  "remainingValueName": "example remainingValueName",
  "requestedDate": "2026-01-15T10:00:00Z",
  "partyAccount": "urn:ngsi-ld:PartyAccount:4458",
  "product": [
    "urn:ngsi-ld:Product:g265-tf85"
  ],
  "status": "active",
  "usageType": "monetary",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z",
    "@type": "TimePeriod"
  },
  "source": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for Bucket); values are placeholders, not real data."
}
```

</details>

#### Bucket NGSI-v2 normalized Example

Here is an example of a Bucket in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "type": "Bucket",
  "tmfId": {
    "type": "Text",
    "value": "30edf70d-0000-4000-8000-b68aa84f05d3"
  },
  "tmfType": {
    "type": "Text",
    "value": "Bucket"
  },
  "confirmationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Bucket (synthetic example generated from the TMF654 schema)."
  },
  "isShared": {
    "type": "Boolean",
    "value": true
  },
  "name": {
    "type": "Text",
    "value": "Example Bucket"
  },
  "remainingValueName": {
    "type": "Text",
    "value": "example remainingValueName"
  },
  "requestedDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "partyAccount": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyAccount:4458"
  },
  "product": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Product:g265-tf85"
    ]
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "usageType": {
    "type": "Text",
    "value": "monetary"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z",
      "@type": "TimePeriod"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for Bucket); values are placeholders, not real data."
  }
}
```

</details>

#### Bucket NGSI-LD key-values Example

Here is an example of a Bucket in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "type": "Bucket",
  "tmfId": "30edf70d-0000-4000-8000-b68aa84f05d3",
  "tmfType": "Bucket",
  "confirmationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative Bucket (synthetic example generated from the TMF654 schema).",
  "isShared": true,
  "name": "Example Bucket",
  "remainingValueName": "example remainingValueName",
  "requestedDate": "2026-01-15T10:00:00Z",
  "partyAccount": "urn:ngsi-ld:PartyAccount:4458",
  "product": [
    "urn:ngsi-ld:Product:g265-tf85"
  ],
  "status": "active",
  "usageType": "monetary",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z",
    "@type": "TimePeriod"
  },
  "source": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for Bucket); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Bucket/context.jsonld"
  ]
}
```

</details>

#### Bucket NGSI-LD normalized Example

Here is an example of a Bucket in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Bucket:30edf70d-0000-4000-8000-b68aa84f05d3",
  "type": "Bucket",
  "tmfId": {
    "type": "Property",
    "value": "30edf70d-0000-4000-8000-b68aa84f05d3"
  },
  "tmfType": {
    "type": "Property",
    "value": "Bucket"
  },
  "confirmationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Bucket (synthetic example generated from the TMF654 schema)."
  },
  "isShared": {
    "type": "Property",
    "value": true
  },
  "name": {
    "type": "Property",
    "value": "Example Bucket"
  },
  "remainingValueName": {
    "type": "Property",
    "value": "example remainingValueName"
  },
  "requestedDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "partyAccount": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyAccount:4458"
  },
  "product": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Product:g265-tf85"
    ]
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "usageType": {
    "type": "Property",
    "value": "monetary"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z",
      "@type": "TimePeriod"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF654 Prepay Balance Management 4.0.0 Swagger schema (the specification has no example payload for Bucket); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Bucket/context.jsonld"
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
