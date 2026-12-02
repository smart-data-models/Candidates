<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GeographicSite
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A GeographicSite is a managed place, such as a retail store, warehouse or data centre. It will have related responsible parties, a calendar of access times and be described by addresses and/or locations (TM Forum TMF674 Geographic Site 5.0.0, OpenAPI component GeographicSite; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:GeographicSite:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GeographicSite'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'GeographicSite' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:GeographicSite:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A user-friendly name for the Place. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/name](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/name)
- `description[string]`: Additional information of a user-friendly description of the Place. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/description](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/description)
- `externalIdentifier[array]`: Collection of external identifiers: This Place may be known to external systems by other identifiers. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/externalIdentifier](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/externalIdentifier)
- `note[array]`: Unstructured notes made about this site. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/note](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/note)
- `capacity[array]`: Capacities for the site indicating maximum operational thresholds (for example: people, floorspace, racks). Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/capacity](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/capacity)
- `creationDate[date-time]`: Date and time when the GeographicSite was created. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/creationDate](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/creationDate)
- `lastUpdate[date-time]`: Date and time when the GeographicSite was last updated. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/lastUpdate](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/lastUpdate)
- `status[string]`: The condition of the GeographicSite, such as planned, underConstruction, cancelled, active, inactive, former. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/status](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/status)
- `relatedParty[array]`: Collection of related roles and parties references (such as site manager, site owner, site operator). Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedParty](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedParty)
- `calendar[array]`: Periods of (for example) access, opening, alarm, unavailability of this site. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/calendar](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/calendar)
- `relatedAddress[array]`: Collection of related address references (such as delivery-address, office-address). Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedAddress](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedAddress)
- `relatedLocation[array]`: Collection of related location references (such as retail-complex, service-access). Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedLocation](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedLocation)
- `geographicSiteRelationship[array]`: This site might have relationships to other sites. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/geographicSiteRelationship](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/geographicSiteRelationship)
- `siteCategory[string]`: Site classification/category. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/siteCategory](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/siteCategory)
- `contactMedium[array]`: Contact information for people with responsibility for this site. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/contactMedium](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/contactMedium)
- `siteFeature[array]`: Collection of site features. Model: [https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/siteFeature](https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/siteFeature)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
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
GeographicSite:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:GeographicSite:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - GeographicSite
      description: NGSI-LD Entity type. It must be equal to 'GeographicSite'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''GeographicSite'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:GeographicSite:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      examples:
      - Fountain House
      description: A user-friendly name for the Place
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/name
    description:
      type: string
      examples:
      - A three-storey office building
      description: Additional information of a user-friendly description of the Place
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/description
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
      description: 'Collection of external identifiers: This Place may be known to external systems by other identifiers'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/Place/properties/externalIdentifier
    note:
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
            description: Identifier of the note within its containing entity
            examples:
            - afa9-3d90aaa8da0f
          author:
            type: string
            description: Author of the note
            examples:
            - Mr. N. Bene
          date:
            type: string
            format: date-time
            description: Date of the note
            examples:
            - '2020-11-20T08:00:00Z'
          text:
            type: string
            description: Text of the note
            examples:
            - This is important
      description: Unstructured notes made about this site
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/note
    capacity:
      type: array
      items:
        type: object
        description: An amount in a given unit
        properties:
          amount:
            type: number
            format: float
            default: 1
            description: Numeric value in a given unit
          units:
            type: string
            description: Unit
      description: 'Capacities for the site indicating maximum operational thresholds (for example: people, floorspace, racks)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/capacity
    creationDate:
      type: string
      format: date-time
      examples:
      - '2024-09-23T00:00:00Z'
      description: Date and time when the GeographicSite was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      examples:
      - '2024-10-03T00:00:00Z'
      description: Date and time when the GeographicSite was last updated
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/lastUpdate
    status:
      type: string
      examples:
      - planned
      description: The condition of the GeographicSite, such as planned, underConstruction, cancelled, active, inactive, former
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/status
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
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRoleRef
                partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
      description: Collection of related roles and parties references (such as site manager, site owner, site operator)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedParty
    calendar:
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
        - day:
            enum:
            - mon
            - tue
            - wed
            - thu
            - fri
            - sat
            - sun
            - weekdays
            - weekend
            type: string
            description: Possible values for the days of the week.
          timeZone:
            type: string
            pattern: ^(Z|[+-][0-1]\d:[0-5]\d)$
            description: 'Indication of the timezone applicable to the calendar information in ISO 8601 timezone: either ''Z'' for UTC or an offset like +02:00 or -05:30.'
          hourPeriod:
            type: array
            description: Start and end time range in 24-hour HH:mm format.
            items:
              type: object
              description: Hour interval
              properties:
                endHour:
                  type: string
                  description: The end of the hour period, expressed in 24-hour HH:mm format (e.g., 12:00 for noon, 23:59 for one minute before midnight).
                  pattern: ^([01]\d|2[0-3]):([0-5]\d)$
                  examples:
                  - '12:00'
                startHour:
                  type: string
                  description: The beginning of the hour period, expressed in 24-hour HH:mm format (e.g., 09:00 for 9 AM, 17:30 for 5:30 PM).
                  pattern: ^([01]\d|2[0-3]):([0-5]\d)$
                  examples:
                  - 09:00
          status:
            type: string
            description: 'Indication of the availability of the calendar period (e.g.: available, booked, etc.)'
      description: Periods of (for example) access, opening, alarm, unavailability of this site
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/calendar
    relatedAddress:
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
            type: string
            description: The context in which this Address is being used
            examples:
            - Installation Address
          address:
            type: object
            description: Reference to a Geographic Address.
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
      description: Collection of related address references (such as delivery-address, office-address)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedAddress
    relatedLocation:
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
            type: string
            description: The context in which this location is being used
            examples:
            - Manhole Cover
          location:
            type: object
            description: Reference to a Geographic Location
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
      description: Collection of related location references (such as retail-complex, service-access)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/relatedLocation
    geographicSiteRelationship:
      type: array
      items:
        allOf:
        - href:
            type: string
          name:
            type: string
          role:
            type: string
            description: The association role for this entity
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
          associationSpec:
            allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
            - type: object
              description: Entity reference schema to be use for all entityRef class.
              properties:
                id:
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
              required:
              - id
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          relationshipType:
            type: string
            description: Type of relationship such as migration, substitution, dependency, exclusivity
          id:
            type: string
          '@referredType':
            type: string
          '@type':
            type: string
        - relationshipType:
            type: string
            description: Type of relationship between GeographicSites, such as adjacentTo, connectedBy
      description: This site might have relationships to other sites
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/geographicSiteRelationship
    siteCategory:
      type: string
      examples:
      - ShoppingUnit
      description: Site classification/category.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/siteCategory
    contactMedium:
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
            description: Identifier for this contact medium.
          preferred:
            type: boolean
            description: If true, indicates that is the preferred contact medium
          contactType:
            type: string
            description: Type of the contact medium to qualify it like pro email / personal email. This is not used to define the contact medium used.
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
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
      description: Contact information for people with responsibility for this site
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/contactMedium
    siteFeature:
      type: array
      items:
        type: object
        description: Geographic Site Feature captures various site information, ranging from survey data to safety guidelines and hazard information
        allOf:
        - allOf:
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
              description: Unique identifier
            name:
              description: The name for the feature.
              type: string
            isEnabled:
              description: True if this feature is enabled. Default is true.
              type: boolean
            isBundle:
              description: True if this is a feature group. Default is false.
              type: boolean
            featureCategory:
              type: array
              description: Collection of feature categories
              items:
                type: string
                description: A feature category which may be assigned to certain groups of features.
                examples:
                - Access Information
            featureRelationship:
              type: array
              description: Collection of feature relationships
              items:
                allOf:
                - {}
                - {}
            featureCharacteristic:
              description: This is a list of Characteristics for a particular feature.
              type: array
              items:
                allOf:
                - {}
                - {}
            policyConstraint:
              description: Reference to manage a list of feature specification policy constraints
              type: array
              items:
                allOf:
                - {}
                - {}
            attachment:
              type: array
              description: Attachments relevant to this Feature, such as documentation
              items:
                type: object
                description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
                anyOf:
                - {}
                - {}
            note:
              type: array
              description: Notes relevant to this Feature
              items:
                allOf:
                - {}
                - {}
            validFor:
              type: array
              description: Validity period of this Feature
              items:
                allOf:
                - {}
                - {}
            relatedParty:
              type: array
              items:
                allOf:
                - {}
                - {}
              description: Party that may be relevant to this Feature.
              minItems: 1
      description: Collection of site features
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF674_GeographicSite/blob/v5.0.0/TMF674-Geographic_Site-v5.0.0.oas.yaml#/components/schemas/GeographicSite/properties/siteFeature
  type: object
  description: A GeographicSite is a managed place, such as a retail store, warehouse or data centre. It will have related responsible parties, a calendar of access times and be described by addresses and/or locations (TM Forum TMF674 Geographic Site 5.0.0, OpenAPI component GeographicSite; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicSite/schema.json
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

#### GeographicSite NGSI-v2 key-values Example

Here is an example of a GeographicSite in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicSite:ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b",
  "type": "GeographicSite",
  "tmfType": "GeographicSite",
  "tmfId": "ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b",
  "name": "BS-9283",
  "externalIdentifier": [
    {
      "@type": "ExternalIdentifier",
      "owner": "Address Management System",
      "externalIdentifierType": "Address",
      "id": "f76bc43c-53d5-4222-8ac3-f1a3e5b7d3ab"
    }
  ],
  "creationDate": "2024-03-15T07:44:40.056Z",
  "description": "This is the site for the base station BS-9283",
  "status": "active",
  "siteCategory": "BaseStation",
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "Owner",
      "partyOrPartyRole": {
        "href": "https://mycsp.com/tmf-api/partyManagement/v5/individual/da7f6b47-cd08-45a8-926b-d5824a5980e3",
        "id": "da7f6b47-cd08-45a8-926b-d5824a5980e3",
        "name": "TelcoEngineering",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    }
  ],
  "calendar": [
    {
      "@type": "CalendarPeriod",
      "day": "weekdays",
      "timeZone": "+00:00",
      "hourPeriod": [
        {
          "startHour": "09:00",
          "endHour": "18:00"
        }
      ],
      "status": "open"
    }
  ],
  "relatedAddress": [
    {
      "role": "service-address",
      "address": {
        "id": "fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
        "href": "https://mycsp.com/tmf-api/geographicAddressManagement/v5/geographicAddress/fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
        "@type": "GeographicAddressRef",
        "@referredType": "GeographicAddress"
      },
      "@type": "RelatedGeographicAddressRef"
    }
  ],
  "siteFeature": [
    {
      "id": "f9f06997-5a8c-4079-9c84-afdd154c3fcf",
      "name": "Out Of Hours Access",
      "@type": "GeographicSiteFeature",
      "featureCategory": [
        "OutOfHoursAccess"
      ],
      "isEnabled": true,
      "featureCharacteristic": [
        {
          "@type": "StringCharacteristic",
          "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
          "name": "Description",
          "value": "For out-of-hours weekday access please report to the reception to gain access to the site."
        }
      ],
      "validFor": [
        {
          "@type": "CalendarPeriod",
          "day": "weekdays",
          "timeZone": "+00:00",
          "hourPeriod": [
            {
              "startHour": "18:00",
              "endHour": "09:00"
            }
          ],
          "status": "open"
        }
      ]
    },
    {
      "id": "d31a8f92-b8e7-4c82-8042-997ff5b64e30",
      "name": "Survey Information",
      "@type": "GeographicSiteFeature",
      "featureCategory": [
        "GeographicSiteFeature"
      ],
      "featureCharacteristic": [
        {
          "@type": "StringCharacteristic",
          "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
          "name": "Site Survey Reports",
          "value": "Information on underground and overhead utilities (e.g., gas lines, electrical cables) to avoid interference during installation."
        }
      ],
      "attachment": [
        {
          "href": "https://mycsp.com/tmf-api/documentManagement/v5/attachment/bc4d58a3-549c-4082-98de-d1dc9b1066a4",
          "id": "bc4d58a3-549c-4082-98de-d1dc9b1066a4",
          "@referredType": "Attachment",
          "@type": "AttachmentRef"
        }
      ],
      "note": [
        {
          "@type": "Note",
          "id": "8921d8e6-6570-4260-bba8-e66cbba4b49b",
          "author": "customer care agent",
          "date": "2024-03-16T08:00:00Z",
          "text": "Site Survey received from TechSurvey&Co"
        }
      ],
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "SurveyPartner",
          "partyOrPartyRole": {
            "href": "https://mycsp.com/tmf-api/partyManagement/v5/organization/1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
            "id": "1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
            "name": "TechSurvey&Co",
            "@type": "PartyRef",
            "@referredType": "Organization"
          }
        }
      ]
    }
  ],
  "source": "Adapted from the example payload 'GeographicSite_retrieve_example_01_response' of the TMF674 Geographic Site 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### GeographicSite NGSI-v2 normalized Example

Here is an example of a GeographicSite in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicSite:ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b",
  "type": "GeographicSite",
  "tmfType": {
    "type": "Text",
    "value": "GeographicSite"
  },
  "tmfId": {
    "type": "Text",
    "value": "ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b"
  },
  "name": {
    "type": "Text",
    "value": "BS-9283"
  },
  "externalIdentifier": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ExternalIdentifier",
        "owner": "Address Management System",
        "externalIdentifierType": "Address",
        "id": "f76bc43c-53d5-4222-8ac3-f1a3e5b7d3ab"
      }
    ]
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2024-03-15T07:44:40.056Z"
  },
  "description": {
    "type": "Text",
    "value": "This is the site for the base station BS-9283"
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "siteCategory": {
    "type": "Text",
    "value": "BaseStation"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "Owner",
        "partyOrPartyRole": {
          "href": "https://mycsp.com/tmf-api/partyManagement/v5/individual/da7f6b47-cd08-45a8-926b-d5824a5980e3",
          "id": "da7f6b47-cd08-45a8-926b-d5824a5980e3",
          "name": "TelcoEngineering",
          "@type": "PartyRef",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "calendar": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CalendarPeriod",
        "day": "weekdays",
        "timeZone": "+00:00",
        "hourPeriod": [
          {
            "startHour": "09:00",
            "endHour": "18:00"
          }
        ],
        "status": "open"
      }
    ]
  },
  "relatedAddress": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "service-address",
        "address": {
          "id": "fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
          "href": "https://mycsp.com/tmf-api/geographicAddressManagement/v5/geographicAddress/fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
          "@type": "GeographicAddressRef",
          "@referredType": "GeographicAddress"
        },
        "@type": "RelatedGeographicAddressRef"
      }
    ]
  },
  "siteFeature": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "f9f06997-5a8c-4079-9c84-afdd154c3fcf",
        "name": "Out Of Hours Access",
        "@type": "GeographicSiteFeature",
        "featureCategory": [
          "OutOfHoursAccess"
        ],
        "isEnabled": true,
        "featureCharacteristic": [
          {
            "@type": "StringCharacteristic",
            "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
            "name": "Description",
            "value": "For out-of-hours weekday access please report to the reception to gain access to the site."
          }
        ],
        "validFor": [
          {
            "@type": "CalendarPeriod",
            "day": "weekdays",
            "timeZone": "+00:00",
            "hourPeriod": [
              {
                "startHour": "18:00",
                "endHour": "09:00"
              }
            ],
            "status": "open"
          }
        ]
      },
      {
        "id": "d31a8f92-b8e7-4c82-8042-997ff5b64e30",
        "name": "Survey Information",
        "@type": "GeographicSiteFeature",
        "featureCategory": [
          "GeographicSiteFeature"
        ],
        "featureCharacteristic": [
          {
            "@type": "StringCharacteristic",
            "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
            "name": "Site Survey Reports",
            "value": "Information on underground and overhead utilities (e.g., gas lines, electrical cables) to avoid interference during installation."
          }
        ],
        "attachment": [
          {
            "href": "https://mycsp.com/tmf-api/documentManagement/v5/attachment/bc4d58a3-549c-4082-98de-d1dc9b1066a4",
            "id": "bc4d58a3-549c-4082-98de-d1dc9b1066a4",
            "@referredType": "Attachment",
            "@type": "AttachmentRef"
          }
        ],
        "note": [
          {
            "@type": "Note",
            "id": "8921d8e6-6570-4260-bba8-e66cbba4b49b",
            "author": "customer care agent",
            "date": "2024-03-16T08:00:00Z",
            "text": "Site Survey received from TechSurvey&Co"
          }
        ],
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "SurveyPartner",
            "partyOrPartyRole": {
              "href": "https://mycsp.com/tmf-api/partyManagement/v5/organization/1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
              "id": "1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
              "name": "TechSurvey&Co",
              "@type": "PartyRef",
              "@referredType": "Organization"
            }
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'GeographicSite_retrieve_example_01_response' of the TMF674 Geographic Site 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### GeographicSite NGSI-LD key-values Example

Here is an example of a GeographicSite in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicSite:ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b",
  "type": "GeographicSite",
  "tmfType": "GeographicSite",
  "tmfId": "ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b",
  "name": "BS-9283",
  "externalIdentifier": [
    {
      "@type": "ExternalIdentifier",
      "owner": "Address Management System",
      "externalIdentifierType": "Address",
      "id": "f76bc43c-53d5-4222-8ac3-f1a3e5b7d3ab"
    }
  ],
  "creationDate": "2024-03-15T07:44:40.056Z",
  "description": "This is the site for the base station BS-9283",
  "status": "active",
  "siteCategory": "BaseStation",
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "Owner",
      "partyOrPartyRole": {
        "href": "https://mycsp.com/tmf-api/partyManagement/v5/individual/da7f6b47-cd08-45a8-926b-d5824a5980e3",
        "id": "da7f6b47-cd08-45a8-926b-d5824a5980e3",
        "name": "TelcoEngineering",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    }
  ],
  "calendar": [
    {
      "@type": "CalendarPeriod",
      "day": "weekdays",
      "timeZone": "+00:00",
      "hourPeriod": [
        {
          "startHour": "09:00",
          "endHour": "18:00"
        }
      ],
      "status": "open"
    }
  ],
  "relatedAddress": [
    {
      "role": "service-address",
      "address": {
        "id": "fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
        "href": "https://mycsp.com/tmf-api/geographicAddressManagement/v5/geographicAddress/fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
        "@type": "GeographicAddressRef",
        "@referredType": "GeographicAddress"
      },
      "@type": "RelatedGeographicAddressRef"
    }
  ],
  "siteFeature": [
    {
      "id": "f9f06997-5a8c-4079-9c84-afdd154c3fcf",
      "name": "Out Of Hours Access",
      "@type": "GeographicSiteFeature",
      "featureCategory": [
        "OutOfHoursAccess"
      ],
      "isEnabled": true,
      "featureCharacteristic": [
        {
          "@type": "StringCharacteristic",
          "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
          "name": "Description",
          "value": "For out-of-hours weekday access please report to the reception to gain access to the site."
        }
      ],
      "validFor": [
        {
          "@type": "CalendarPeriod",
          "day": "weekdays",
          "timeZone": "+00:00",
          "hourPeriod": [
            {
              "startHour": "18:00",
              "endHour": "09:00"
            }
          ],
          "status": "open"
        }
      ]
    },
    {
      "id": "d31a8f92-b8e7-4c82-8042-997ff5b64e30",
      "name": "Survey Information",
      "@type": "GeographicSiteFeature",
      "featureCategory": [
        "GeographicSiteFeature"
      ],
      "featureCharacteristic": [
        {
          "@type": "StringCharacteristic",
          "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
          "name": "Site Survey Reports",
          "value": "Information on underground and overhead utilities (e.g., gas lines, electrical cables) to avoid interference during installation."
        }
      ],
      "attachment": [
        {
          "href": "https://mycsp.com/tmf-api/documentManagement/v5/attachment/bc4d58a3-549c-4082-98de-d1dc9b1066a4",
          "id": "bc4d58a3-549c-4082-98de-d1dc9b1066a4",
          "@referredType": "Attachment",
          "@type": "AttachmentRef"
        }
      ],
      "note": [
        {
          "@type": "Note",
          "id": "8921d8e6-6570-4260-bba8-e66cbba4b49b",
          "author": "customer care agent",
          "date": "2024-03-16T08:00:00Z",
          "text": "Site Survey received from TechSurvey&Co"
        }
      ],
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "SurveyPartner",
          "partyOrPartyRole": {
            "href": "https://mycsp.com/tmf-api/partyManagement/v5/organization/1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
            "id": "1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
            "name": "TechSurvey&Co",
            "@type": "PartyRef",
            "@referredType": "Organization"
          }
        }
      ]
    }
  ],
  "source": "Adapted from the example payload 'GeographicSite_retrieve_example_01_response' of the TMF674 Geographic Site 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicSite/context.jsonld"
  ]
}
```

</details>

#### GeographicSite NGSI-LD normalized Example

Here is an example of a GeographicSite in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicSite:ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b",
  "type": "GeographicSite",
  "tmfType": {
    "type": "Property",
    "value": "GeographicSite"
  },
  "tmfId": {
    "type": "Property",
    "value": "ae4b915f-16f5-4f05-a3c7-8c6a99c7d24b"
  },
  "name": {
    "type": "Property",
    "value": "BS-9283"
  },
  "externalIdentifier": {
    "type": "Property",
    "value": [
      {
        "@type": "ExternalIdentifier",
        "owner": "Address Management System",
        "externalIdentifierType": "Address",
        "id": "f76bc43c-53d5-4222-8ac3-f1a3e5b7d3ab"
      }
    ]
  },
  "creationDate": {
    "type": "Property",
    "value": "2024-03-15T07:44:40.056Z"
  },
  "description": {
    "type": "Property",
    "value": "This is the site for the base station BS-9283"
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "siteCategory": {
    "type": "Property",
    "value": "BaseStation"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "Owner",
        "partyOrPartyRole": {
          "href": "https://mycsp.com/tmf-api/partyManagement/v5/individual/da7f6b47-cd08-45a8-926b-d5824a5980e3",
          "id": "da7f6b47-cd08-45a8-926b-d5824a5980e3",
          "name": "TelcoEngineering",
          "@type": "PartyRef",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "calendar": {
    "type": "Property",
    "value": [
      {
        "@type": "CalendarPeriod",
        "day": "weekdays",
        "timeZone": "+00:00",
        "hourPeriod": [
          {
            "startHour": "09:00",
            "endHour": "18:00"
          }
        ],
        "status": "open"
      }
    ]
  },
  "relatedAddress": {
    "type": "Property",
    "value": [
      {
        "role": "service-address",
        "address": {
          "id": "fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
          "href": "https://mycsp.com/tmf-api/geographicAddressManagement/v5/geographicAddress/fcdb7157-3df9-4c49-93a6-8a3a248d9a27",
          "@type": "GeographicAddressRef",
          "@referredType": "GeographicAddress"
        },
        "@type": "RelatedGeographicAddressRef"
      }
    ]
  },
  "siteFeature": {
    "type": "Property",
    "value": [
      {
        "id": "f9f06997-5a8c-4079-9c84-afdd154c3fcf",
        "name": "Out Of Hours Access",
        "@type": "GeographicSiteFeature",
        "featureCategory": [
          "OutOfHoursAccess"
        ],
        "isEnabled": true,
        "featureCharacteristic": [
          {
            "@type": "StringCharacteristic",
            "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
            "name": "Description",
            "value": "For out-of-hours weekday access please report to the reception to gain access to the site."
          }
        ],
        "validFor": [
          {
            "@type": "CalendarPeriod",
            "day": "weekdays",
            "timeZone": "+00:00",
            "hourPeriod": [
              {
                "startHour": "18:00",
                "endHour": "09:00"
              }
            ],
            "status": "open"
          }
        ]
      },
      {
        "id": "d31a8f92-b8e7-4c82-8042-997ff5b64e30",
        "name": "Survey Information",
        "@type": "GeographicSiteFeature",
        "featureCategory": [
          "GeographicSiteFeature"
        ],
        "featureCharacteristic": [
          {
            "@type": "StringCharacteristic",
            "id": "4b69fcbb-6d89-4de3-8f90-fd12a567ddfc",
            "name": "Site Survey Reports",
            "value": "Information on underground and overhead utilities (e.g., gas lines, electrical cables) to avoid interference during installation."
          }
        ],
        "attachment": [
          {
            "href": "https://mycsp.com/tmf-api/documentManagement/v5/attachment/bc4d58a3-549c-4082-98de-d1dc9b1066a4",
            "id": "bc4d58a3-549c-4082-98de-d1dc9b1066a4",
            "@referredType": "Attachment",
            "@type": "AttachmentRef"
          }
        ],
        "note": [
          {
            "@type": "Note",
            "id": "8921d8e6-6570-4260-bba8-e66cbba4b49b",
            "author": "customer care agent",
            "date": "2024-03-16T08:00:00Z",
            "text": "Site Survey received from TechSurvey&Co"
          }
        ],
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "SurveyPartner",
            "partyOrPartyRole": {
              "href": "https://mycsp.com/tmf-api/partyManagement/v5/organization/1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
              "id": "1b3cc700-36cf-404c-85d5-c9f1c3c8fd99",
              "name": "TechSurvey&Co",
              "@type": "PartyRef",
              "@referredType": "Organization"
            }
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'GeographicSite_retrieve_example_01_response' of the TMF674 Geographic Site 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicSite/context.jsonld"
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
