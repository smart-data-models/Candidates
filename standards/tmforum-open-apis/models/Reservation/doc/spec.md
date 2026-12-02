<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Reservation
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **reservation api resource (TM Forum TMF685 Resource Pool Management 1.0, Swagger definition Reservation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Reservation:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Reservation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@baseType](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@schemaLocation](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Reservation' or a sub-class / extension name. A string. Indicates the (class) type of reservation. Ex. serviceItemReservation, resourceItemReservation. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@type](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@type)
- `description[string]`: A string. free-text description of the reservation. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/description](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/description)
- `href[string]`: A string. Hyperlink to access the reservation. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/href](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Reservation:&lt;tmfId&gt;. A string. Identifier of an instance of the Reservation. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/id](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/id)
- `relatedParty[object]`: RelatedParty reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/relatedParty](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/relatedParty)
  - `@referredType[string]`: A string. Indicates the type of the referred object. This attribute is to be used when the object is representing a reference to an existing object instead of the of the object itself.
  - `href[string]`: A string. Reference of the related party, could be a party reference or a party role reference.
  - `id[string]`: A string. Unique identifier of a related party.
  - `name[string]`: A string. Name of the related party.
  - `role[string]`: A string. Role of the related party.
- `reservationState[string]`: A string. The life cycle state of the reservation. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/reservationState](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/reservationState)
- `valid_for[date-time]`: The period of time for which the reservation is applicable. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/valid_for](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/valid_for)
- `reservationItem[array]`: An identified part of the reservation. A reservation is decomposed into one or more reservation items. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/reservationItem](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/reservationItem)
- `channelRef[object]`: Channel reference. The channel defines the channel for selling product offerings. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/channelRef](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/channelRef)
  - `href[string]`: Reference of the channel
  - `id[string]`: Unique identifier of the channel
  - `name[string]`: Name of the channel
  - `@referredType[string]`: The actual type of the target instance when needed for disambiguation.
- `requestedPeriod[object]`: The period of time for which user requested to use the resources. The user can request on the start date without the end date. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/requestedPeriod](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/requestedPeriod)
  - `@baseType[string]`: A string. Generic attribute indicating the base class type of the extension class of the current object. Useful only when the class type of the current object is unknown to the implementation.
  - `@schemaLocation[string]`: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
  - `@type[string]`: A string. Generic attribute containing the name of the resource class type.
  - `daysOfWeek[string]`: A day or days representing when the schedule is applicable. For example 2, 3 represent Monday and Tuesday.
  - `fromToDateTime[date-time]`: The period of time for which the schedule is applicable. Instance values are mutually exclusive with daysOfWeek values.
  - `rangeInterval[string]`: An indicator that specifies the inclusion or exclusion of the from and to DateTime attributes. Possible values are open, closed, closedBottom and closedTop.
  - `validFor[string]`: The period of time during which the schedule is considered of interest to the business.
- `productOfferingRef[uri]`: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/productOfferingRef](https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/productOfferingRef)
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
Reservation:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Reservation:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Reservation
      description: NGSI-LD Entity type. It must be equal to 'Reservation'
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
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Reservation'' or a sub-class / extension name. A string. Indicates the (class) type of reservation. Ex. serviceItemReservation, resourceItemReservation'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/@type
    description:
      type: string
      description: A string. free-text description of the reservation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/description
    href:
      type: string
      description: A string. Hyperlink to access the reservation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Reservation:<tmfId>. A string. Identifier of an instance of the Reservation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/id
    relatedParty:
      type: object
      description: RelatedParty reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/relatedParty
      properties:
        '@referredType':
          type: string
          description: A string. Indicates the type of the referred object. This attribute is to be used when the object is representing a reference to an existing object instead of the of the object itself.
        href:
          type: string
          description: A string. Reference of the related party, could be a party reference or a party role reference.
        id:
          type: string
          description: A string. Unique identifier of a related party.
        name:
          type: string
          description: A string. Name of the related party.
        role:
          type: string
          description: A string. Role of the related party.
    reservationState:
      type: string
      description: A string. The life cycle state of the reservation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/reservationState
    valid_for:
      type: string
      format: date-time
      description: The period of time for which the reservation is applicable.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/valid_for
    reservationItem:
      type: array
      items:
        type: object
        description: An identified part of the reservation. A reservation is decomposed into one or more reservation items.
        properties:
          '@baseType':
            type: string
          '@schemaLocation':
            type: string
          '@type':
            type: string
            description: A string. Generic attribute containing the name of the resource class type.
          quantity:
            type: integer
            description: Represents the number of reservationItems that make up the reservation.
          subReservationState:
            type: string
            description: A string. The life cycle state of the each reservation item.
          resourceCapacity:
            type: object
            description: the amount of capacity that is planned to be consumed or has been consumed.
            properties:
              '@baseType':
                type: string
              '@schemaLocation':
                type: string
                description: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
              '@type':
                type: string
                description: A string. Indicates the (class) type of reservation.
              capacityDemandAmount:
                type: string
                description: A value and units that define the CapacityDemand, such as 10000 ea, 10B Mb. Instance values are mutually exclusive with From and To capacityDemandAmounts and range interval.
              resourcePool:
                type: object
                description: manages resource capacity with the resource state
                properties:
                  '@baseType':
                    type: string
                    description: A string. Generic attribute indicating the base class type of the extension class of the current object. Useful only when the class type of the current object is unknown to the implementation.
                  '@schemaLocation':
                    type: string
                    description: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
                  '@type':
                    type: string
                    description: A string. Generic attribute containing the name of the resource class type.
                  description:
                    type: string
                    description: A string. free-text description of the Resource Pool.
                  href:
                    type: string
                    description: A string. Hyperlink to access the Resource Pool.
                  id:
                    type: string
                    description: A string. Identifier of an instance of the Resource Pool.
                  relatedParty:
                    type: string
                    description: A related party defines party or party role linked to a specific entity, who uses the resource of Resource Pool.
                  resourceCollection:
                    type: array
                    items:
                      $ref: '#/$defs/ResourceCollectionRef'
              applicableTimePeriod:
                type: object
                description: The period of time for which Capacity or CapacityDemand applies.
                properties:
                  '@baseType':
                    type: string
                  '@schemaLocation':
                    type: string
                    description: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
                  '@type':
                    type: string
                    description: A string. Generic attribute containing the name of the resource class type.
                  dayOfWeek:
                    type: string
                    description: A day or days representing when the schedule is applicable. For example 2, 3 represent Monday and Tuesday.
                  fromToDateTime:
                    type: string
                    format: date-time
                    description: The period of time for which the schedule is applicable. Instance values are mutually exclusive with daysOfWeek values.
                  rangeInterval:
                    type: string
                    description: An indicator that specifies the inclusion or exclusion of the from and to DateTime attributes. Possible values are open, closed, closedBottom and closedTop.
                  validFor:
                    type: string
                    description: The period of time during which the schedule is considered of interest to the business.
              place:
                type: object
                description: Used to define a place useful for the resource Used to indicate reserved resources
                properties:
                  '@referredType':
                    type: string
                    description: A string. Indicates the type of the referred object. This attribute is to be used when the object is representing a reference to an existing object instead of the of the object itself.
                  href:
                    type: string
                    description: A string. Hyperlink to access the Place.
                  id:
                    type: string
                    description: A string. Identifier of an instance of the Place
                  name:
                    type: string
                    description: A string. Name of the Place.
          appliedCapacityAmount:
            type: object
            description: The amount of CapcityDemand applied to a CapacityAmount.
            properties:
              '@baseType':
                type: string
                description: A string. Generic attribute indicating the base class type of the extension class of the current object. Useful only when the class type of the current object is unknown to the implementation.
              '@schemaLocation':
                type: string
                description: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
              '@type':
                description: A string. Generic attribute containing the name of the resource class type.
              appliedDemandAmount:
                type: string
                description: An amount of demand applied to a CapacityAmount. Note that this is a composite attribute defined by CapacityAmount.
              resourceCapacityDemand:
                type: object
                description: the amount of capacity that is planned to be consumed or has been consumed.
                properties:
                  '@baseType':
                    type: string
                  '@schemaLocation':
                    type: string
                    description: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
                  '@type':
                    type: string
                    description: A string. Indicates the (class) type of reservation.
                  capacityDemandAmount:
                    type: string
                    description: A value and units that define the CapacityDemand, such as 10000 ea, 10B Mb. Instance values are mutually exclusive with From and To capacityDemandAmounts and range interval.
                  resourcePool:
                    $ref: '#/$defs/ResourcePool'
                  applicableTimePeriod:
                    $ref: '#/$defs/ApplicableTimePeriod'
                  place:
                    $ref: '#/$defs/PlaceRef'
              resource:
                type: array
                items:
                  type: object
                  properties:
                    description:
                      type: string
                      description: Description of the resource
                    href:
                      type: string
                    id:
                      type: string
                    name:
                      type: string
                      description: Name of the Resource
                    state:
                      type: string
                      description: lifecycle of the resource
                    type:
                      type: string
                      description: Type of the resource
                    place:
                      type: array
                      items: {}
                    characteristic:
                      type: array
                      items: {}
                    resourceRelationship:
                      type: array
                      items: {}
                    relatedParty:
                      type: array
                      items: {}
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
      description: An identified part of the reservation. A reservation is decomposed into one or more reservation items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/reservationItem
    channelRef:
      type: object
      description: Channel reference. The channel defines the channel for selling product offerings.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/channelRef
      properties:
        href:
          type: string
          description: Reference of the channel
        id:
          type: string
          description: Unique identifier of the channel
        name:
          type: string
          description: Name of the channel
        '@referredType':
          type: string
          description: The actual type of the target instance when needed for disambiguation.
    requestedPeriod:
      type: object
      description: The period of time for which user requested to use the resources. The user can request on the start date without the end date.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/requestedPeriod
      properties:
        '@baseType':
          type: string
          description: A string. Generic attribute indicating the base class type of the extension class of the current object. Useful only when the class type of the current object is unknown to the implementation.
        '@schemaLocation':
          type: string
          description: A string. Generic attribute containing the link to the schema that defines the structure of the class type of the current object.
        '@type':
          type: string
          description: A string. Generic attribute containing the name of the resource class type.
        daysOfWeek:
          type: string
          description: A day or days representing when the schedule is applicable. For example 2, 3 represent Monday and Tuesday.
        fromToDateTime:
          type: string
          format: date-time
          description: The period of time for which the schedule is applicable. Instance values are mutually exclusive with daysOfWeek values.
        rangeInterval:
          type: string
          description: An indicator that specifies the inclusion or exclusion of the from and to DateTime attributes. Possible values are open, closed, closedBottom and closedTop.
        validFor:
          type: string
          description: The period of time during which the schedule is considered of interest to the business.
    productOfferingRef:
      type: string
      format: uri
      description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information. In TMF this is a ProductOfferingRef object; here the NGSI-LD id of the referenced ProductOffering entity (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF685_ResourcePool/blob/7700c1dd83787eb5d85654d16fb611f01f02d629/Resource_Pool_Management.admin.swagger.json#/definitions/Reservation/properties/productOfferingRef
  type: object
  description: reservation api resource (TM Forum TMF685 Resource Pool Management 1.0, Swagger definition Reservation; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Reservation/schema.json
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

#### Reservation NGSI-v2 key-values Example

Here is an example of a Reservation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Reservation:54d15009-0000-4000-8000-48704bc6f2ee",
  "type": "Reservation",
  "tmfId": "54d15009-0000-4000-8000-48704bc6f2ee",
  "tmfType": "Reservation",
  "description": "Illustrative Reservation (synthetic example generated from the TMF685 schema).",
  "reservationState": "example reservationState",
  "valid_for": "2026-01-15T10:00:00Z",
  "productOfferingRef": "urn:ngsi-ld:ProductOffering:7655",
  "source": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for Reservation); values are placeholders, not real data."
}
```

</details>

#### Reservation NGSI-v2 normalized Example

Here is an example of a Reservation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Reservation:54d15009-0000-4000-8000-48704bc6f2ee",
  "type": "Reservation",
  "tmfId": {
    "type": "Text",
    "value": "54d15009-0000-4000-8000-48704bc6f2ee"
  },
  "tmfType": {
    "type": "Text",
    "value": "Reservation"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Reservation (synthetic example generated from the TMF685 schema)."
  },
  "reservationState": {
    "type": "Text",
    "value": "example reservationState"
  },
  "valid_for": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "productOfferingRef": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProductOffering:7655"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for Reservation); values are placeholders, not real data."
  }
}
```

</details>

#### Reservation NGSI-LD key-values Example

Here is an example of a Reservation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Reservation:54d15009-0000-4000-8000-48704bc6f2ee",
  "type": "Reservation",
  "tmfId": "54d15009-0000-4000-8000-48704bc6f2ee",
  "tmfType": "Reservation",
  "description": "Illustrative Reservation (synthetic example generated from the TMF685 schema).",
  "reservationState": "example reservationState",
  "valid_for": "2026-01-15T10:00:00Z",
  "productOfferingRef": "urn:ngsi-ld:ProductOffering:7655",
  "source": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for Reservation); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Reservation/context.jsonld"
  ]
}
```

</details>

#### Reservation NGSI-LD normalized Example

Here is an example of a Reservation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Reservation:54d15009-0000-4000-8000-48704bc6f2ee",
  "type": "Reservation",
  "tmfId": {
    "type": "Property",
    "value": "54d15009-0000-4000-8000-48704bc6f2ee"
  },
  "tmfType": {
    "type": "Property",
    "value": "Reservation"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Reservation (synthetic example generated from the TMF685 schema)."
  },
  "reservationState": {
    "type": "Property",
    "value": "example reservationState"
  },
  "valid_for": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "productOfferingRef": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProductOffering:7655"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF685 Resource Pool Management 1.0 Swagger schema (the specification has no example payload for Reservation); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Reservation/context.jsonld"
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
