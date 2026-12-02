<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ResourceOrder
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Resource Order is a request to provision a set of Resources (logical and physical) triggered by the request to provision a Service through a Service Order (TM Forum TMF652 Resource Ordering Management 4.0.0, Swagger definition ResourceOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ResourceOrder:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ResourceOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceOrder:&lt;tmfId&gt;. Identifier of an instance of the Resource Order. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/id](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/id)
- `href[string]`: Hyperlink to access the order. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/href](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/href)
- `category[string]`: Used to categorize the order from a business perspective that can be useful for the OM system. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/category](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/category)
- `completionDate[date-time]`: Date when the order was completed. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/completionDate](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/completionDate)
- `description[string]`: free-text description of the Resource Order. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/description](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/description)
- `expectedCompletionDate[date-time]`: Date when the order was completed. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/expectedCompletionDate](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/expectedCompletionDate)
- `externalId[string]`: DEPRECATED: Use externalReference Instead. ID given by the consumer (to facilitate searches afterwards). Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/externalId](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/externalId)
- `name[string]`: A string used to give a name to the Resource Order. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/name](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/name)
- `orderDate[date-time]`: Date when the order was created. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderDate](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderDate)
- `orderType[string]`: Name of the Resource Order type. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderType](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderType)
- `priority[integer]`: A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest). Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/priority](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/priority)
- `requestedCompletionDate[date-time]`: Requested delivery date from the requestor perspective. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/requestedCompletionDate](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/requestedCompletionDate)
- `requestedStartDate[date-time]`: Order start date wished by the requestor. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/requestedStartDate](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/requestedStartDate)
- `startDate[date-time]`: Date when the order was actually started. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/startDate](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/startDate)
- `state[string]`: The life cycle state of the resource. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/state](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/state)
- `externalReference[array]`: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/externalReference](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/externalReference)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/note](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/note)
- `orderItem[array]`: An identified part of the order. A resource order is decomposed into one or more order items. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderItem](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderItem)
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/relatedParty](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/relatedParty)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@baseType](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@schemaLocation](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ResourceOrder' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@type](https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@type)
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
ResourceOrder:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ResourceOrder:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ResourceOrder
      description: NGSI-LD Entity type. It must be equal to 'ResourceOrder'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ResourceOrder:<tmfId>. Identifier of an instance of the Resource Order. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/id
    href:
      type: string
      description: Hyperlink to access the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/href
    category:
      type: string
      description: Used to categorize the order from a business perspective that can be useful for the OM system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/category
    completionDate:
      type: string
      format: date-time
      description: Date when the order was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/completionDate
    description:
      type: string
      description: free-text description of the Resource Order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/description
    expectedCompletionDate:
      type: string
      format: date-time
      description: Date when the order was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/expectedCompletionDate
    externalId:
      type: string
      description: 'DEPRECATED: Use externalReference Instead. ID given by the consumer (to facilitate searches afterwards)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/externalId
    name:
      type: string
      description: A string used to give a name to the Resource Order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/name
    orderDate:
      type: string
      format: date-time
      description: Date when the order was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderDate
    orderType:
      type: string
      description: Name of the Resource Order type
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderType
    priority:
      type: integer
      description: 'A way that can be used by consumers to prioritize orders in OM system (from 0 to 4 : 0 is the highest priority, and 4 the lowest)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/priority
    requestedCompletionDate:
      type: string
      format: date-time
      description: Requested delivery date from the requestor perspective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/requestedCompletionDate
    requestedStartDate:
      type: string
      format: date-time
      description: Order start date wished by the requestor
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/requestedStartDate
    startDate:
      type: string
      format: date-time
      description: Date when the order was actually started
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/startDate
    state:
      type: string
      description: The life cycle state of the resource.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/state
    externalReference:
      type: array
      items:
        type: object
        description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
        required:
        - entityType
        - id
        - owner
        properties:
          id:
            type: string
            description: ID of the entity within the external system.
          entityType:
            type: string
            description: Type of the entity within the external system
          owner:
            type: string
            description: Name of the external system that owns the entity.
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
      description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/externalReference
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            type: string
            description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
          author:
            type: string
            description: Author of the note
          date:
            type: string
            format: date-time
            description: Date of the note
          text:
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
            description: When sub-classing, this defines the sub-class entity name
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/note
    orderItem:
      type: array
      items:
        type: object
        description: An identified part of the order. A resource order is decomposed into one or more order items.
        properties:
          id:
            type: string
            description: Identifier of the line item (generally it is a sequence number 01, 02, 03, ...)
          action:
            type: string
            description: Can be add / modify / no_change/ delete
          quantity:
            type: integer
            description: Quantity ordered
          state:
            type: string
            description: 'State of the order item : described in the state machine diagram'
          appointment:
            type: object
            description: Refers an appointment, such as a Customer presentation or internal meeting or site visit
            properties:
              id:
                type: string
                description: The identifier of the referred appointment
              href:
                type: string
                description: The reference of the appointment
              description:
                type: string
                description: An explanatory text regarding the appointment made with a party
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
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation
            required:
            - id
          orderItemRelationship:
            type: array
            items:
              type: object
              properties:
                relationshipType:
                  type: string
                  description: Type of the order item relationship
                orderItem:
                  type: object
                  properties:
                    itemId:
                      type: string
                      description: Identifier of the line item
                    resourceOrderHref:
                      type: string
                      description: Link to the order to which this item belongs to
                    resourceOrderId:
                      type: string
                      description: Identifier of the order that this item belongs to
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
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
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
              administrativeState:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                enum:
                - locked
                - unlocked
                - shutdown
              attachment:
                type: array
                items:
                  type: object
                  description: An attachment by value or by reference.
                  properties:
                    id:
                      type: string
                      description: Unique identifier for this particular attachment
                    href:
                      type: string
                      description: URI for this Attachment
                    attachmentType:
                      type: string
                      description: Attachment type such as video, picture
                    description:
                      type: string
                      description: A narrative text describing the content of the attachment
                    isRef:
                      default: true
                      type: boolean
                    mimeType:
                      type: string
                      description: Attachment mime type such as extension file for video, picture and document
                    name:
                      type: string
                      description: The name of the attachment
                    url:
                      type: string
                      description: Uniform Resource Locator, is a web page address (a subset of URI)
                    size:
                      $ref: '#/$defs/Quantity'
                      description: The size of the attachment.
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
                      description: When sub-classing, this defines the sub-class entity name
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
                      type: string
                      description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
                    author:
                      type: string
                      description: Author of the note
                    date:
                      type: string
                      format: date-time
                      description: Date of the note
                    text:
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
                      description: When sub-classing, this defines the sub-class entity name
              operationalState:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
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
                    description: When sub-classing, this defines the sub-class entity name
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
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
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
                      description: When sub-classing, this defines the sub-class entity name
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
                      description: When sub-classing, this defines the sub-class entity name
              resourceRelationship:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      type: string
                      description: id of the related resource.
                    href:
                      type: string
                      description: href of the related resource.
                    relationshipType:
                      type: string
                    resourceRelationshipCharacteristic:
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
                      description: When sub-classing, this defines the sub-class entity name
              resourceSpecification:
                type: object
                description: 'Resource Specification reference: The ResourceSpecification is required to realize a ProductSpecification.'
                properties:
                  id:
                    type: string
                    description: Unique identifier of the resource specification
                  href:
                    type: string
                    description: Reference of the resource specification
                  name:
                    type: string
                    description: Name of the requiredResourceSpecification
                  version:
                    type: string
                    description: Resource specification version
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
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              resourceStatus:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
                enum:
                - standby
                - alarm
                - available
                - reserved
                - unknown
                - suspended
              usageState:
                type: string
                description: Tracks the lifecycle status of the resource, such as planning, installing, opereating, retiring and so on.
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
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          resourceSpecification:
            type: object
            description: 'Resource Specification reference: The ResourceSpecification is required to realize a ProductSpecification.'
            properties:
              id:
                type: string
                description: Unique identifier of the resource specification
              href:
                type: string
                description: Reference of the resource specification
              name:
                type: string
                description: Name of the requiredResourceSpecification
              version:
                type: string
                description: Resource specification version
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
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: An identified part of the order. A resource order is decomposed into one or more order items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/orderItem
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
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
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
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/relatedParty
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ResourceOrder'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF652_ResourceOrderManagement/blob/v4.0.0/TMF652-ResourceOrder-v4.0.0.swagger.json#/definitions/ResourceOrder/properties/@type
  type: object
  description: A Resource Order is a request to provision a set of Resources (logical and physical) triggered by the request to provision a Service through a Service Order (TM Forum TMF652 Resource Ordering Management 4.0.0, Swagger definition ResourceOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceOrder/schema.json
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

#### ResourceOrder NGSI-v2 key-values Example

Here is an example of a ResourceOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceOrder:a4578921-0000-4000-8000-8f69b6facf69",
  "type": "ResourceOrder",
  "tmfId": "a4578921-0000-4000-8000-8f69b6facf69",
  "tmfType": "ResourceOrder",
  "category": "example category",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ResourceOrder (synthetic example generated from the TMF652 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "name": "Example ResourceOrder",
  "orderDate": "2026-01-15T10:00:00Z",
  "orderType": "example orderType",
  "priority": 1,
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "startDate": "2026-01-15T10:00:00Z",
  "state": "example state",
  "source": "Synthetic example generated from the TMF652 Resource Ordering Management 4.0.0 Swagger schema (the specification has no example payload for ResourceOrder); values are placeholders, not real data."
}
```

</details>

#### ResourceOrder NGSI-v2 normalized Example

Here is an example of a ResourceOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceOrder:a4578921-0000-4000-8000-8f69b6facf69",
  "type": "ResourceOrder",
  "tmfId": {
    "type": "Text",
    "value": "a4578921-0000-4000-8000-8f69b6facf69"
  },
  "tmfType": {
    "type": "Text",
    "value": "ResourceOrder"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "completionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ResourceOrder (synthetic example generated from the TMF652 schema)."
  },
  "expectedCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Text",
    "value": "example externalId"
  },
  "name": {
    "type": "Text",
    "value": "Example ResourceOrder"
  },
  "orderDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "orderType": {
    "type": "Text",
    "value": "example orderType"
  },
  "priority": {
    "type": "Number",
    "value": 1
  },
  "requestedCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedStartDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "state": {
    "type": "Text",
    "value": "example state"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF652 Resource Ordering Management 4.0.0 Swagger schema (the specification has no example payload for ResourceOrder); values are placeholders, not real data."
  }
}
```

</details>

#### ResourceOrder NGSI-LD key-values Example

Here is an example of a ResourceOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceOrder:a4578921-0000-4000-8000-8f69b6facf69",
  "type": "ResourceOrder",
  "tmfId": "a4578921-0000-4000-8000-8f69b6facf69",
  "tmfType": "ResourceOrder",
  "category": "example category",
  "completionDate": "2026-01-15T10:00:00Z",
  "description": "Illustrative ResourceOrder (synthetic example generated from the TMF652 schema).",
  "expectedCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "name": "Example ResourceOrder",
  "orderDate": "2026-01-15T10:00:00Z",
  "orderType": "example orderType",
  "priority": 1,
  "requestedCompletionDate": "2026-01-15T10:00:00Z",
  "requestedStartDate": "2026-01-15T10:00:00Z",
  "startDate": "2026-01-15T10:00:00Z",
  "state": "example state",
  "source": "Synthetic example generated from the TMF652 Resource Ordering Management 4.0.0 Swagger schema (the specification has no example payload for ResourceOrder); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceOrder/context.jsonld"
  ]
}
```

</details>

#### ResourceOrder NGSI-LD normalized Example

Here is an example of a ResourceOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ResourceOrder:a4578921-0000-4000-8000-8f69b6facf69",
  "type": "ResourceOrder",
  "tmfId": {
    "type": "Property",
    "value": "a4578921-0000-4000-8000-8f69b6facf69"
  },
  "tmfType": {
    "type": "Property",
    "value": "ResourceOrder"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "completionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ResourceOrder (synthetic example generated from the TMF652 schema)."
  },
  "expectedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Property",
    "value": "example externalId"
  },
  "name": {
    "type": "Property",
    "value": "Example ResourceOrder"
  },
  "orderDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "orderType": {
    "type": "Property",
    "value": "example orderType"
  },
  "priority": {
    "type": "Property",
    "value": 1
  },
  "requestedCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedStartDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "state": {
    "type": "Property",
    "value": "example state"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF652 Resource Ordering Management 4.0.0 Swagger schema (the specification has no example payload for ResourceOrder); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ResourceOrder/context.jsonld"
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
