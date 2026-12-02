<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourceReservation
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **ResourceReservation (TM Forum TMF716 Resource Reservation 4.0.0, Swagger definition ResourceReservation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourceReservation:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourceReservation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceReservation:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/id](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/href](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/href)
- `cancellationDate[string]`: Date when the reservation is cancelled. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/cancellationDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/cancellationDate)
- `cancellationReason[string]`: Reason why the reservation is cancelled. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/cancellationReason](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/cancellationReason)
- `completionDate[string]`: Date when the reservation was completed. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/completionDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/completionDate)
- `creationDate[date-time]`: Date when the reservation was created. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/creationDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/creationDate)
- `description[string]`: A string. free-text description of the reservation. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/description](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/description)
- `expectedCompletionDate[string]`: Expected completion date amended by the provider. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/expectedCompletionDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/expectedCompletionDate)
- `requestedCompletionDate[string]`: Requested completion date from the requestor perspective. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/requestedCompletionDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/requestedCompletionDate)
- `requestedStartDate[string]`: Reservation fulfillment start date wished by the requestor. This is used when, for any reason, requestor cannot allow the reservation to begin before a specific date. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/requestedStartDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/requestedStartDate)
- `stateChangeDate[date-time]`: The date and time the state changed. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/stateChangeDate](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/stateChangeDate)
- `stateChangeReason[string]`: The reason for changing the state. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/stateChangeReason](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/stateChangeReason)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/channel](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/channel)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `name[string]`: Name of the channel.
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `relatedEntity[array]`: A reference to an entity, where the type of the entity is not known in advance. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/relatedEntity](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/relatedEntity)
- `relatedParty[array]`: RelatedParty reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/relatedParty](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/relatedParty)
- `reservationItem[array]`: . Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/reservationItem.](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/reservationItem.)
- `reservationPeriod[object]`: Period of time for which the target entity is to be in a reserved state. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/reservationPeriod](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/reservationPeriod)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `state[string]`: . Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/state.](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/state.)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/validFor](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@baseType](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@schemaLocation](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourceReservation' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@type](https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@type)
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
ResourceReservation:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourceReservation:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourceReservation
      description: NGSI-LD Entity type. It must be equal to 'ResourceReservation'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceReservation:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/href
    cancellationDate:
      type: string
      description: Date when the reservation is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/cancellationDate
    cancellationReason:
      type: string
      description: Reason why the reservation is cancelled.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/cancellationReason
    completionDate:
      type: string
      description: Date when the reservation was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/completionDate
    creationDate:
      type: string
      format: date-time
      description: Date when the reservation was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/creationDate
    description:
      type: string
      description: A string. free-text description of the reservation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/description
    expectedCompletionDate:
      type: string
      description: Expected completion date amended by the provider
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/expectedCompletionDate
    requestedCompletionDate:
      type: string
      description: Requested completion date from the requestor perspective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/requestedCompletionDate
    requestedStartDate:
      type: string
      description: Reservation fulfillment start date wished by the requestor. This is used when, for any reason, requestor cannot allow the reservation to begin before a specific date.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/requestedStartDate
    stateChangeDate:
      type: string
      format: date-time
      description: The date and time the state changed.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/stateChangeDate
    stateChangeReason:
      type: string
      description: The reason for changing the state
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/stateChangeReason
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/channel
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
          description: Name of the channel.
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
    relatedEntity:
      type: array
      items:
        type: object
        description: A reference to an entity, where the type of the entity is not known in advance.
        required:
        - '@referredType'
        - id
        - role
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
          role:
            type: string
            description: The role of an entity.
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
      description: A reference to an entity, where the type of the entity is not known in advance.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/relatedEntity
    relatedParty:
      type: array
      items:
        type: object
        description: RelatedParty reference. A related party defines party or party role linked to a specific entity.
        properties:
          id:
            type: string
            description: Unique identifier of a related party
          href:
            type: string
            description: Reference of the related party, could be a party reference or a party role reference
          name:
            type: string
            description: Name of the related party
          role:
            type: string
            description: Role of the related party.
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
      description: RelatedParty reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/relatedParty
    reservationItem:
      type: array
      items:
        type: object
        properties:
          id:
            type: string
            description: A string. Identifier of the item.
          quantity:
            type: integer
          stateChangeDate:
            type: string
            format: date-time
            description: The date and time the state changed.
          stateChangeReason:
            type: string
            description: The reason for changing the state
          action:
            type: string
            description: action to be performed on the entity
            enum:
            - add
            - modify
            - delete
            - noChange
          appliedCapacity:
            type: object
            description: Specific ability of an entity measured in quantity and units of quantity over an extended period.
            properties:
              plannedOrActualCapacity:
                type: string
                description: An indicator that specifies whether the capacity is planned or actual.
              applicableTimePeriod:
                type: array
                items:
                  type: object
                  description: The period of time for which Capacity or CapacityDemand applies.
                  properties:
                    dayOfWeek:
                      type: string
                      description: A day or days representing when the schedule is applicable. For example 2, 3 represent Monday and Tuesday.
                    rangeInterval:
                      type: string
                      description: An indicator that specifies the inclusion or exclusion of the from and to DateTime attributes. Possible values are open, closed, closedBottom and closedTop.
                    fromToDateTime:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which the schedule is applicable. Instance values are mutually exclusive with daysOfWeek values.
                    validFor:
                      $ref: '#/$defs/TimePeriod'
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
                description: The period of time for which Capacity or CapacityDemand applies.
              capacityAmount:
                type: object
                description: quantity that defines the Capacity.
                properties:
                  capacityAmount:
                    type: string
                    description: A value and units that define the CapacityAmount, such as 10000 ea, 10B Mb. Instance values are mutually exclusive with From and To capacityAmounts and range interval.
                  capacityAmountFrom:
                    type: string
                    description: The low range value that a Capacity Amount can take on.
                  capacityAmountTo:
                    type: string
                    description: The upper range value that CapacityAmount can take on.
                  rangeInterval:
                    type: string
                    description: An indicator that specifies the inclusion or exclusion of the capacityAmount From and capacityAmountTo attributes. Possible values are open, closed, closedBottom and closedTop.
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
              capacitySpec:
                type: object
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
                description: capacity specification.
              place:
                type: object
                description: Used to define a place useful for the resource. Used to indicate reserved resources.
                properties:
                  id:
                    type: string
                    description: Unique identifier of the place
                  href:
                    type: string
                    description: Unique reference of the place
                  name:
                    type: string
                    description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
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
              relatedCapacity:
                type: array
                items:
                  type: object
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
                description: related capacity.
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
          capacityDemand:
            type: object
            description: Specific ability of an entity measured in quantity and units of quantity over an extended period.
            properties:
              plannedOrActualCapacity:
                type: string
                description: An indicator that specifies whether the capacity is planned or actual.
              applicableTimePeriod:
                type: array
                items:
                  type: object
                  description: The period of time for which Capacity or CapacityDemand applies.
                  properties:
                    dayOfWeek:
                      type: string
                      description: A day or days representing when the schedule is applicable. For example 2, 3 represent Monday and Tuesday.
                    rangeInterval:
                      type: string
                      description: An indicator that specifies the inclusion or exclusion of the from and to DateTime attributes. Possible values are open, closed, closedBottom and closedTop.
                    fromToDateTime:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which the schedule is applicable. Instance values are mutually exclusive with daysOfWeek values.
                    validFor:
                      $ref: '#/$defs/TimePeriod'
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
                description: The period of time for which Capacity or CapacityDemand applies.
              capacityAmount:
                type: object
                description: quantity that defines the Capacity.
                properties:
                  capacityAmount:
                    type: string
                    description: A value and units that define the CapacityAmount, such as 10000 ea, 10B Mb. Instance values are mutually exclusive with From and To capacityAmounts and range interval.
                  capacityAmountFrom:
                    type: string
                    description: The low range value that a Capacity Amount can take on.
                  capacityAmountTo:
                    type: string
                    description: The upper range value that CapacityAmount can take on.
                  rangeInterval:
                    type: string
                    description: An indicator that specifies the inclusion or exclusion of the capacityAmount From and capacityAmountTo attributes. Possible values are open, closed, closedBottom and closedTop.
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
              capacitySpec:
                type: object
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
                description: capacity specification.
              place:
                type: object
                description: Used to define a place useful for the resource. Used to indicate reserved resources.
                properties:
                  id:
                    type: string
                    description: Unique identifier of the place
                  href:
                    type: string
                    description: Unique reference of the place
                  name:
                    type: string
                    description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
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
              relatedCapacity:
                type: array
                items:
                  type: object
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
                description: related capacity.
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
          relatedEntity:
            type: array
            items:
              type: object
              description: A reference to an entity, where the type of the entity is not known in advance.
              required:
              - '@referredType'
              - id
              - role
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
                role:
                  type: string
                  description: The role of an entity.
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
          relatedParty:
            type: array
            items:
              type: object
              description: RelatedParty reference. A related party defines party or party role linked to a specific entity.
              properties:
                id:
                  type: string
                  description: Unique identifier of a related party
                href:
                  type: string
                  description: Reference of the related party, could be a party reference or a party role reference
                name:
                  type: string
                  description: Name of the related party
                role:
                  type: string
                  description: Role of the related party.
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
          reservationItem:
            type: array
            items:
              $ref: '#/$defs/ResourceReservationItem'
          reservationPeriod:
            type: object
            description: Period of time for which the target entity is to be in a reserved state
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
          resource:
            type: object
            description: Resource is an abstract entity that describes the common set of attributes shared by all concrete resources. The polymorphic attributes @type, @schemaLocation & @referredType are related to the Resource entity and not the related ResourceRefOrValue class itself
            required:
            - href
            - id
            properties:
              id:
                type: string
                description: Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type.
              href:
                type: string
                description: The URI for the object itself.
              category:
                type: string
                description: Category of the concrete resource. e.g Gold, Silver for MSISDN concrete resource
              description:
                type: string
                description: free-text description of the resource
              endOperatingDate:
                type: string
                format: date-time
                description: A date time( DateTime). The date till the resource is operating
              name:
                type: string
                description: A string used to give a name to the resource
              resourceVersion:
                type: string
                description: A field that identifies the specific version of an instance of a resource.
              startOperatingDate:
                type: string
                format: date-time
                description: A date time( DateTime). The date from which the resource is operating
              activationFeature:
                type: array
                items:
                  type: object
                  description: Configuration feature.
                  required:
                  - featureCharacteristic
                  - name
                  properties:
                    id:
                      type: string
                      description: Unique identifier of the feature.
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    isBundle:
                      type: boolean
                      description: True if this is a feature group. Default is false.
                    isEnabled:
                      type: boolean
                      description: True if this feature is enabled. Default is true.
                    name:
                      type: string
                      description: This is the name for the feature.
                    constraint:
                      type: array
                      items: {}
                      description: This is a list of feature constraints.
                    featureCharacteristic:
                      type: array
                      items: {}
                      minItems: 1
                      description: This is a list of Characteristics for a particular feature.
                    featureRelationship:
                      type: array
                      items: {}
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
                description: Configuration features
              administrativeState:
                type: string
                description: Tracks the administrative state of the resource, such as locked, unlocked, shutdown and so on.
                enum:
                - locked
                - unlocked
                - shutdown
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
                      examples:
                      - video/mp4
                      type: string
                      description: Attachment mime type such as extension file for video, picture and document
                    name:
                      examples:
                      - iPhone 14 video
                      type: string
                      description: The name of the attachment
                    url:
                      examples:
                      - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                      type: string
                      format: uri
                      description: Remote reference to the content if web-addressable
                    size:
                      $ref: '#/$defs/Quantity'
                      description: The size of the attachment
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: The period of time for which the attachment is valid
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
              note:
                type: array
                items:
                  type: object
                  description: Extra information about a given entity
                  properties:
                    id:
                      examples:
                      - - afa9-3d90aaa8da0f
                      type: string
                      description: Identifier of the note within its containing entity
                    author:
                      examples:
                      - - Mr. N. Bene
                      type: string
                      description: Author of the note
                    date:
                      examples:
                      - - '2020-11-20T08:00:00Z'
                      type: string
                      format: date-time
                      description: Date of the note
                    text:
                      examples:
                      - - This is important
                      type: string
                      description: Text of the note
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
              operationalState:
                type: string
                description: Tracks the operational state of the resource, such as enable, disable and so on.
                enum:
                - enable
                - disable
              place:
                type: object
                description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
                required:
                - role
                properties:
                  id:
                    type: string
                    description: Unique identifier of the place
                  href:
                    type: string
                    description: Unique reference of the place
                  name:
                    type: string
                    description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
                  role:
                    type: string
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
                      format: uri
                      description: Hyperlink reference
                    name:
                      type: string
                      description: Name of the related entity.
                    role:
                      type: string
                      description: Role played by the related party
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
              resourceCharacteristic:
                type: array
                items:
                  type: object
                  description: Describes a given characteristic of an object or entity through a name/value pair.
                  required:
                  - name
                  - value
                  properties:
                    id:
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
                      items: {}
                    value:
                      $ref: '#/$defs/Any'
                      description: The value of the characteristic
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
              resourceRelationship:
                type: array
                items:
                  type: object
                  description: Linked resources to the one instantiate, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (e.g. an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
                  required:
                  - relationshipType
                  - resource
                  properties:
                    relationshipType:
                      examples:
                      - bundled
                      type: string
                      description: 'Type of the resource relationship, such as [bundled] if the resource is a bundle and you want to describe the bundled resources inside this bundle; [reliesOn] if the resource needs another already owned resource to rely on (eg: an option on an already owned mobile access resource) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful'
                    resource:
                      $ref: '#/$defs/ResourceRefOrValue'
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
              resourceSpecification:
                type: object
                description: Resources are physical or non-physical components (or some combination of these) within an enterprise's infrastructure or inventory. They are typically consumed or used by services (for example a physical port assigned to a service) or contribute to the realization of a Product (for example, a SIM card). They can be drawn from the Application, Computing and Network domains, and include, for example, Network Elements, software, IT systems, content and information, and technology components. A ResourceSpecification is an abstract base class for representing a generic means for implementing a particular type of Resource. In essence, a ResourceSpecification defines the common attributes and relationships of a set of related Resources, while Resource defines a specific instance that is based on a particular ResourceSpecification.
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
                  version:
                    type: string
                    description: Resource Specification version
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
              resourceStatus:
                type: string
                description: Tracks the resource status of the resource, such as standby, alarm, available, reserved, suspended and so on.
                enum:
                - standby
                - alarm
                - available
                - reserved
                - unknown
                - suspended
              usageState:
                type: string
                description: Tracks the usage state of the resource, such as idle, active, busy and so on.
                enum:
                - idle
                - active
                - busy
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
          state:
            type: string
            description: ''
            enum:
            - acknowledged
            - rejected
            - pending
            - held
            - inProgress
            - cancelled
            - completed
            - failed
            - partial
            - assessingCancellation
            - pendingCancellation
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/reservationItem.
    reservationPeriod:
      type: object
      description: Period of time for which the target entity is to be in a reserved state
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/reservationPeriod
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
    state:
      type: string
      enum:
      - acknowledged
      - rejected
      - pending
      - held
      - inProgress
      - cancelled
      - completed
      - failed
      - partial
      - assessingCancellation
      - pendingCancellation
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/state.
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/validFor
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
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourceReservation'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF716_ResourceReservation/blob/v4.0.0/TMF716_ResourceReservation_v4.0.0_swagger.json#/definitions/ResourceReservation/properties/@type
  type: object
  description: ResourceReservation (TM Forum TMF716 Resource Reservation 4.0.0, Swagger definition ResourceReservation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceReservation/schema.json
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

#### ResourceReservation NGSI-v2 key-values Example

Here is an example of a ResourceReservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceReservation:0de864fb-0000-4000-8000-a95c5e7654e2",
  "type": "ResourceReservation",
  "tmfId": "0de864fb-0000-4000-8000-a95c5e7654e2",
  "tmfType": "ResourceReservation",
  "cancellationDate": "2026-01-15T10:00:00Z",
  "cancellationReason": "example cancellationReason",
  "completionDate": "2026-01-15T10:00:00Z",
  "creationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ResourceReservation (synthetic example generated from the TMF716 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "stateChangeDate": "2026-01-15T10:00:00Z",
  "stateChangeReason": "example stateChangeReason",
  "state": "acknowledged",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF716 Resource Reservation 4.0.0 Swagger schema (the specification has no example payload for ResourceReservation); values are placeholders, not real data."
}
```

</details>

#### ResourceReservation NGSI-v2 normalized Example

Here is an example of a ResourceReservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceReservation:0de864fb-0000-4000-8000-a95c5e7654e2",
  "type": "ResourceReservation",
  "tmfId": {
    "type": "Text",
    "value": "0de864fb-0000-4000-8000-a95c5e7654e2"
  },
  "tmfType": {
    "type": "Text",
    "value": "ResourceReservation"
  },
  "cancellationDate": {
    "type": "Text",
    "value": "2026-01-15T10:00:00Z"
  },
  "cancellationReason": {
    "type": "Text",
    "value": "example cancellationReason"
  },
  "completionDate": {
    "type": "Text",
    "value": "2026-01-15T10:00:00Z"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ResourceReservation (synthetic example generated from the TMF716 schema)."
  },
  "expectedCompletionDate": {
    "type": "Text",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedCompletionDate": {
    "type": "Text",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedStartDate": {
    "type": "Text",
    "value": "2026-01-15T10:00:00Z"
  },
  "stateChangeDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "stateChangeReason": {
    "type": "Text",
    "value": "example stateChangeReason"
  },
  "state": {
    "type": "Text",
    "value": "acknowledged"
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
    "value": "Synthetic example generated from the TMF716 Resource Reservation 4.0.0 Swagger schema (the specification has no example payload for ResourceReservation); values are placeholders, not real data."
  }
}
```

</details>

#### ResourceReservation NGSI-LD key-values Example

Here is an example of a ResourceReservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceReservation:0de864fb-0000-4000-8000-a95c5e7654e2",
  "type": "ResourceReservation",
  "tmfId": "0de864fb-0000-4000-8000-a95c5e7654e2",
  "tmfType": "ResourceReservation",
  "cancellationDate": "2026-01-15T10:00:00Z",
  "cancellationReason": "example cancellationReason",
  "completionDate": "2026-01-15T10:00:00Z",
  "creationDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ResourceReservation (synthetic example generated from the TMF716 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "stateChangeDate": "2026-01-15T10:00:00Z",
  "stateChangeReason": "example stateChangeReason",
  "state": "acknowledged",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "source": "Synthetic example generated from the TMF716 Resource Reservation 4.0.0 Swagger schema (the specification has no example payload for ResourceReservation); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceReservation/context.jsonld"
  ]
}
```

</details>

#### ResourceReservation NGSI-LD normalized Example

Here is an example of a ResourceReservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceReservation:0de864fb-0000-4000-8000-a95c5e7654e2",
  "type": "ResourceReservation",
  "tmfId": {
    "type": "Property",
    "value": "0de864fb-0000-4000-8000-a95c5e7654e2"
  },
  "tmfType": {
    "type": "Property",
    "value": "ResourceReservation"
  },
  "cancellationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "cancellationReason": {
    "type": "Property",
    "value": "example cancellationReason"
  },
  "completionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "creationDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ResourceReservation (synthetic example generated from the TMF716 schema)."
  },
  "expectedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedStartDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "stateChangeDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "stateChangeReason": {
    "type": "Property",
    "value": "example stateChangeReason"
  },
  "state": {
    "type": "Property",
    "value": "acknowledged"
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
    "value": "Synthetic example generated from the TMF716 Resource Reservation 4.0.0 Swagger schema (the specification has no example payload for ResourceReservation); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceReservation/context.jsonld"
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
