<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: QueryServiceQualification
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **QueryServiceQualification is used to retrieve a list of services that are technically available in the context of the interaction (place, party, service characteristics, ...). (TM Forum TMF645 Service Qualification Management 5.0.0, OpenAPI component QueryServiceQualification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:QueryServiceQualification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'QueryServiceQualification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'QueryServiceQualification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:QueryServiceQualification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the serviceQualification. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/description](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/description)
- `effectiveQualificationDate[date-time]`: Effective date to serviceQualification completion. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/effectiveQualificationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/effectiveQualificationDate)
- `estimatedResponseDate[date-time]`: A Date by when the provider estimates supplying a response to the qualification request. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/estimatedResponseDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/estimatedResponseDate)
- `expectedQualificationDate[date-time]`: A date (DateTime). Deadline date when the requester expected a qualification answer. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expectedQualificationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expectedQualificationDate)
- `expirationDate[date-time]`: Date when the qualification response expires. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expirationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expirationDate)
- `state[string]`: Possible values for the state of a task. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/state](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/state)
- `relatedParty[array]`: A list of related party references, defines party or party role linked to this request. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/relatedParty](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/relatedParty)
- `externalIdentifier[array]`: A list of external identifiers associated with this resource. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/externalIdentifier](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/externalIdentifier)
- `errorMessage[array]`: A list of error message contains the error that caused the termination of ServiceQualification task. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/errorMessage](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/errorMessage)
- `searchCriteria[*]`: A ServiceQualificationItem relates to a specific service being checked in a qualification operation. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/searchCriteria](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/searchCriteria)
- `serviceQualificationItem[array]`: A list of service qualification items. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/serviceQualificationItem](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/serviceQualificationItem)
- `queryServiceQualificationDate[date-time]`: Date when the serviceQualification was submitted. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/queryServiceQualificationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/queryServiceQualificationDate)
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
QueryServiceQualification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:QueryServiceQualification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - QueryServiceQualification
      description: NGSI-LD Entity type. It must be equal to 'QueryServiceQualification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''QueryServiceQualification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:QueryServiceQualification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the serviceQualification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/description
    effectiveQualificationDate:
      type: string
      format: date-time
      description: Effective date to serviceQualification completion
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/effectiveQualificationDate
    estimatedResponseDate:
      type: string
      format: date-time
      description: A Date by when the provider estimates supplying a response to the qualification request.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/estimatedResponseDate
    expectedQualificationDate:
      type: string
      format: date-time
      description: A date (DateTime). Deadline date when the requester expected a qualification answer.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expectedQualificationDate
    expirationDate:
      type: string
      format: date-time
      description: Date when the qualification response expires
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expirationDate
    state:
      enum:
      - acknowledged
      - rejected
      - inProgress
      - cancelled
      - done
      - terminatedWithError
      type: string
      description: Possible values for the state of a task
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/state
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
      description: A list of related party references, defines party or party role linked to this request.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/relatedParty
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
      description: A list of external identifiers associated with this resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/externalIdentifier
    errorMessage:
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
        - code:
            type: string
            description: error code
          reason:
            type: string
            description: Explanation of the reason for the error
          message:
            type: string
            description: More details and corrective actions related to the error
          status:
            type: string
            description: error code extension like sys-ABC-2001
          referenceError:
            type: string
            description: URI of documentation describing the error
      description: A list of error message contains the error that caused the termination of ServiceQualification task.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/errorMessage
    searchCriteria:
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
      - expectedActivationDate:
          type: string
          description: The date when the service is expected to be activated
          format: date-time
        id:
          type: string
          description: Id of the Service Qualification Item
        service:
          type: object
          description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Service entity and not the ServiceRefOrValue class itself
          anyOf:
          - allOf:
            - $ref: '#/$defs/Entity'
            - description:
                description: Free-text description of the service
                type: string
              isServiceEnabled:
                type: boolean
                description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
              hasStarted:
                type: boolean
                description: If TRUE, this Service has already been started
              startMode:
                type: string
                description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
              isStateful:
                type: boolean
                description: If TRUE, this Service can be changed without affecting any other services
              startDate:
                type: string
                format: date-time
                description: Date when the service starts
              endDate:
                type: string
                format: date-time
                description: Date when the service ends
              serviceOrderItem:
                type: array
                description: A list of service order items related to this service
                items:
                  $ref: '#/$defs/RelatedServiceOrderItem'
              note:
                type: array
                description: A list of notes made on this service
                items:
                  $ref: '#/$defs/Note'
              serviceType:
                description: Business type of the service
                type: string
              isBundle:
                description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
                type: boolean
              name:
                description: Name of the service
                type: string
              category:
                type: string
                description: Is it a customer facing or resource facing service
              feature:
                type: array
                description: A list of feature associated with this service
                items:
                  $ref: '#/$defs/Feature'
              relatedEntity:
                type: array
                description: A list of related entities in relationship with this service
                items:
                  $ref: '#/$defs/RelatedEntityRefOrValue'
              externalIdentifier:
                type: array
                description: A list of external identifiers assoicated with this service
                items:
                  $ref: '#/$defs/ExternalIdentifier'
              serviceCharacteristic:
                type: array
                description: A list of characteristics that characterize this service (ServiceCharacteristic [*])
                items:
                  $ref: '#/$defs/Characteristic'
              serviceRelationship:
                type: array
                description: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory.
                items:
                  $ref: '#/$defs/ServiceRelationship'
              supportingService:
                type: array
                description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS)
                items:
                  $ref: '#/$defs/ServiceRefOrValue'
              supportingResource:
                type: array
                description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources'
                items:
                  $ref: '#/$defs/ResourceRef'
              relatedParty:
                type: array
                description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
                items:
                  $ref: '#/$defs/RelatedPartyRefOrPartyRoleRef'
              place:
                type: array
                description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
                items:
                  $ref: '#/$defs/RelatedPlaceRefOrValue'
              state:
                $ref: '#/$defs/ServiceStateType'
              operatingStatus:
                $ref: '#/$defs/ServiceOperatingStatusType'
              operatingStatusContextUpdate:
                $ref: '#/$defs/ContextUpdate'
              serviceSpecification:
                $ref: '#/$defs/ServiceSpecificationRef'
              serviceDate:
                description: Date when the service was created (whatever its status).
                type: string
              intent:
                $ref: '#/$defs/IntentRefOrValue'
          - type: object
            description: Service reference, for when Service is used by other entities.
            allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/EntityRef'
        expectedServiceAvailabilityDate:
          description: Date when the requester looks for service availability
          type: string
          format: date-time
        expirationDate:
          description: Date when the qualification item response expires
          type: string
          format: date-time
        category:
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
            description: The (service) category resource is used to group service candidates in logical containers. Categories can contain other categories.
            properties:
              version:
                type: string
                description: Category version
        appointmentRequired:
          type: boolean
          description: Indicates whether an appointment is required or not
          default: false
      description: A ServiceQualificationItem relates to a specific service being checked in a qualification operation.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/searchCriteria
    serviceQualificationItem:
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
        - expectedActivationDate:
            type: string
            description: The date when the service is expected to be activated
            format: date-time
          id:
            type: string
            description: Id of the Service Qualification Item
          service:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Service entity and not the ServiceRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - description:
                  description: Free-text description of the service
                  type: string
                isServiceEnabled:
                  type: boolean
                  description: If FALSE and hasStarted is FALSE, this particular Service has NOT been enabled for use - if FALSE and hasStarted is TRUE then the service has failed
                hasStarted:
                  type: boolean
                  description: If TRUE, this Service has already been started
                startMode:
                  type: string
                  description: 'This attribute is an enumerated integer that indicates how the Service is started, such as: 0: Unknown; 1: Automatically by the managed environment; 2: Automatically by the owning device; 3: Manually by the Provider of the Service; 4: Manually by a Customer of the Provider; 5: Any of the above'
                isStateful:
                  type: boolean
                  description: If TRUE, this Service can be changed without affecting any other services
                startDate:
                  type: string
                  format: date-time
                  description: Date when the service starts
                endDate:
                  type: string
                  format: date-time
                  description: Date when the service ends
                serviceOrderItem:
                  type: array
                  description: A list of service order items related to this service
                  items: {}
                note:
                  type: array
                  description: A list of notes made on this service
                  items: {}
                serviceType:
                  description: Business type of the service
                  type: string
                isBundle:
                  description: If true, the service is a ServiceBundle which regroup a service hierachy. If false, the service is a 'atomic' service (hierachy leaf).
                  type: boolean
                name:
                  description: Name of the service
                  type: string
                category:
                  type: string
                  description: Is it a customer facing or resource facing service
                feature:
                  type: array
                  description: A list of feature associated with this service
                  items: {}
                relatedEntity:
                  type: array
                  description: A list of related entities in relationship with this service
                  items: {}
                externalIdentifier:
                  type: array
                  description: A list of external identifiers assoicated with this service
                  items: {}
                serviceCharacteristic:
                  type: array
                  description: A list of characteristics that characterize this service (ServiceCharacteristic [*])
                  items: {}
                serviceRelationship:
                  type: array
                  description: A list of service relationships (ServiceRelationship [*]). Describes links with other service(s) in the inventory.
                  items: {}
                supportingService:
                  type: array
                  description: A list of supporting services (SupportingService [*]). A collection of services that support this service (bundling, link CFS to RFS)
                  items: {}
                supportingResource:
                  type: array
                  description: 'A list of supporting resources (SupportingResource [*]).Note: only Service of type RFS can be associated with Resources'
                  items: {}
                relatedParty:
                  type: array
                  description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
                  items: {}
                place:
                  type: array
                  description: A list of places (Place [*]). Used to define a place useful for the service (for example a geographical place whre the service is installed)
                  items: {}
                state:
                  $ref: '#/$defs/ServiceStateType'
                operatingStatus:
                  $ref: '#/$defs/ServiceOperatingStatusType'
                operatingStatusContextUpdate:
                  $ref: '#/$defs/ContextUpdate'
                serviceSpecification:
                  $ref: '#/$defs/ServiceSpecificationRef'
                serviceDate:
                  description: Date when the service was created (whatever its status).
                  type: string
                intent:
                  $ref: '#/$defs/IntentRefOrValue'
            - type: object
              description: Service reference, for when Service is used by other entities.
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/EntityRef'
          expectedServiceAvailabilityDate:
            description: Date when the requester looks for service availability
            type: string
            format: date-time
          expirationDate:
            description: Date when the qualification item response expires
            type: string
            format: date-time
          category:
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
              description: The (service) category resource is used to group service candidates in logical containers. Categories can contain other categories.
              properties:
                version:
                  type: string
                  description: Category version
          appointmentRequired:
            type: boolean
            description: Indicates whether an appointment is required or not
            default: false
      description: A list of service qualification items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/serviceQualificationItem
    queryServiceQualificationDate:
      type: string
      format: date-time
      description: Date when the serviceQualification was submitted
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/QueryServiceQualification/properties/queryServiceQualificationDate
  type: object
  description: QueryServiceQualification is used to retrieve a list of services that are technically available in the context of the interaction (place, party, service characteristics, ...). (TM Forum TMF645 Service Qualification Management 5.0.0, OpenAPI component QueryServiceQualification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryServiceQualification/schema.json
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

#### QueryServiceQualification NGSI-v2 key-values Example

Here is an example of a QueryServiceQualification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryServiceQualification:54",
  "type": "QueryServiceQualification",
  "tmfId": "54",
  "description": "Query Service Qualification Illustration - 2 serviceSpec available at this place for this category",
  "effectiveQualificationDate": "2020-04-13T13:51:41.218Z",
  "estimatedResponseDate": "2023-04-13T14:00:00.218Z",
  "expectedQualificationDate": "2023-04-13T13:51:41.218Z",
  "expirationDate": "2023-04-15T13:51:41.218Z",
  "externalIdentifier": [
    {
      "id": "CSQ1",
      "@type": "ExternalIdentifier"
    }
  ],
  "queryServiceQualificationDate": "2023-04-13T13:51:41.218Z",
  "relatedParty": [
    {
      "role": "Buyer contact",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "456",
        "href": "http://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "@referredType": "Individual"
      }
    }
  ],
  "searchCriteria": {
    "id": "1",
    "category": {
      "id": "1",
      "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/category/1",
      "name": "Fiber Access",
      "@type": "ServiceCategoryRef",
      "@referredType": "ServiceCategory"
    },
    "service": {
      "place": [
        {
          "@type": "RelatedPlaceRefOrValue",
          "role": "Installation place",
          "place": {
            "@type": "PlaceRef",
            "@referredType": "GeographicSite",
            "id": "11",
            "href": "http://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
            "name": "Jane Doe home"
          }
        }
      ],
      "@type": "Service"
    },
    "@type": "ServiceQualificationItem"
  },
  "serviceQualificationItem": [
    {
      "id": "1",
      "service": {
        "serviceSpecification": {
          "id": "78",
          "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/78",
          "name": "X-Fiber Service",
          "@type": "ServiceSpecificationRef",
          "@referredType": "ServiceSpecification"
        },
        "@type": "Service"
      },
      "@type": "ServiceQualificationItem"
    },
    {
      "id": "2",
      "service": {
        "serviceSpecification": {
          "id": "87",
          "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/87",
          "name": "Standard Fiber Service",
          "@type": "ServiceSpecificationRef",
          "@referredType": "ServiceSpecification"
        },
        "@type": "Service"
      },
      "@type": "ServiceQualificationItem"
    }
  ],
  "state": "done",
  "tmfType": "QueryServiceQualification",
  "source": "Adapted from the example payload 'QueryServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### QueryServiceQualification NGSI-v2 normalized Example

Here is an example of a QueryServiceQualification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryServiceQualification:54",
  "type": "QueryServiceQualification",
  "tmfId": {
    "type": "Text",
    "value": "54"
  },
  "description": {
    "type": "Text",
    "value": "Query Service Qualification Illustration - 2 serviceSpec available at this place for this category"
  },
  "effectiveQualificationDate": {
    "type": "DateTime",
    "value": "2020-04-13T13:51:41.218Z"
  },
  "estimatedResponseDate": {
    "type": "DateTime",
    "value": "2023-04-13T14:00:00.218Z"
  },
  "expectedQualificationDate": {
    "type": "DateTime",
    "value": "2023-04-13T13:51:41.218Z"
  },
  "expirationDate": {
    "type": "DateTime",
    "value": "2023-04-15T13:51:41.218Z"
  },
  "externalIdentifier": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "CSQ1",
        "@type": "ExternalIdentifier"
      }
    ]
  },
  "queryServiceQualificationDate": {
    "type": "DateTime",
    "value": "2023-04-13T13:51:41.218Z"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Buyer contact",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "456",
          "href": "http://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "searchCriteria": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "category": {
        "id": "1",
        "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/category/1",
        "name": "Fiber Access",
        "@type": "ServiceCategoryRef",
        "@referredType": "ServiceCategory"
      },
      "service": {
        "place": [
          {
            "@type": "RelatedPlaceRefOrValue",
            "role": "Installation place",
            "place": {
              "@type": "PlaceRef",
              "@referredType": "GeographicSite",
              "id": "11",
              "href": "http://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
              "name": "Jane Doe home"
            }
          }
        ],
        "@type": "Service"
      },
      "@type": "ServiceQualificationItem"
    }
  },
  "serviceQualificationItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "service": {
          "serviceSpecification": {
            "id": "78",
            "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/78",
            "name": "X-Fiber Service",
            "@type": "ServiceSpecificationRef",
            "@referredType": "ServiceSpecification"
          },
          "@type": "Service"
        },
        "@type": "ServiceQualificationItem"
      },
      {
        "id": "2",
        "service": {
          "serviceSpecification": {
            "id": "87",
            "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/87",
            "name": "Standard Fiber Service",
            "@type": "ServiceSpecificationRef",
            "@referredType": "ServiceSpecification"
          },
          "@type": "Service"
        },
        "@type": "ServiceQualificationItem"
      }
    ]
  },
  "state": {
    "type": "Text",
    "value": "done"
  },
  "tmfType": {
    "type": "Text",
    "value": "QueryServiceQualification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'QueryServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### QueryServiceQualification NGSI-LD key-values Example

Here is an example of a QueryServiceQualification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryServiceQualification:54",
  "type": "QueryServiceQualification",
  "tmfId": "54",
  "description": "Query Service Qualification Illustration - 2 serviceSpec available at this place for this category",
  "effectiveQualificationDate": "2020-04-13T13:51:41.218Z",
  "estimatedResponseDate": "2023-04-13T14:00:00.218Z",
  "expectedQualificationDate": "2023-04-13T13:51:41.218Z",
  "expirationDate": "2023-04-15T13:51:41.218Z",
  "externalIdentifier": [
    {
      "id": "CSQ1",
      "@type": "ExternalIdentifier"
    }
  ],
  "queryServiceQualificationDate": "2023-04-13T13:51:41.218Z",
  "relatedParty": [
    {
      "role": "Buyer contact",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "@type": "PartyRef",
        "id": "456",
        "href": "http://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "@referredType": "Individual"
      }
    }
  ],
  "searchCriteria": {
    "id": "1",
    "category": {
      "id": "1",
      "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/category/1",
      "name": "Fiber Access",
      "@type": "ServiceCategoryRef",
      "@referredType": "ServiceCategory"
    },
    "service": {
      "place": [
        {
          "@type": "RelatedPlaceRefOrValue",
          "role": "Installation place",
          "place": {
            "@type": "PlaceRef",
            "@referredType": "GeographicSite",
            "id": "11",
            "href": "http://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
            "name": "Jane Doe home"
          }
        }
      ],
      "@type": "Service"
    },
    "@type": "ServiceQualificationItem"
  },
  "serviceQualificationItem": [
    {
      "id": "1",
      "service": {
        "serviceSpecification": {
          "id": "78",
          "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/78",
          "name": "X-Fiber Service",
          "@type": "ServiceSpecificationRef",
          "@referredType": "ServiceSpecification"
        },
        "@type": "Service"
      },
      "@type": "ServiceQualificationItem"
    },
    {
      "id": "2",
      "service": {
        "serviceSpecification": {
          "id": "87",
          "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/87",
          "name": "Standard Fiber Service",
          "@type": "ServiceSpecificationRef",
          "@referredType": "ServiceSpecification"
        },
        "@type": "Service"
      },
      "@type": "ServiceQualificationItem"
    }
  ],
  "state": "done",
  "tmfType": "QueryServiceQualification",
  "source": "Adapted from the example payload 'QueryServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryServiceQualification/context.jsonld"
  ]
}
```

</details>

#### QueryServiceQualification NGSI-LD normalized Example

Here is an example of a QueryServiceQualification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:QueryServiceQualification:54",
  "type": "QueryServiceQualification",
  "tmfId": {
    "type": "Property",
    "value": "54"
  },
  "description": {
    "type": "Property",
    "value": "Query Service Qualification Illustration - 2 serviceSpec available at this place for this category"
  },
  "effectiveQualificationDate": {
    "type": "Property",
    "value": "2020-04-13T13:51:41.218Z"
  },
  "estimatedResponseDate": {
    "type": "Property",
    "value": "2023-04-13T14:00:00.218Z"
  },
  "expectedQualificationDate": {
    "type": "Property",
    "value": "2023-04-13T13:51:41.218Z"
  },
  "expirationDate": {
    "type": "Property",
    "value": "2023-04-15T13:51:41.218Z"
  },
  "externalIdentifier": {
    "type": "Property",
    "value": [
      {
        "id": "CSQ1",
        "@type": "ExternalIdentifier"
      }
    ]
  },
  "queryServiceQualificationDate": {
    "type": "Property",
    "value": "2023-04-13T13:51:41.218Z"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Buyer contact",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "@type": "PartyRef",
          "id": "456",
          "href": "http://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "searchCriteria": {
    "type": "Property",
    "value": {
      "id": "1",
      "category": {
        "id": "1",
        "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/category/1",
        "name": "Fiber Access",
        "@type": "ServiceCategoryRef",
        "@referredType": "ServiceCategory"
      },
      "service": {
        "place": [
          {
            "@type": "RelatedPlaceRefOrValue",
            "role": "Installation place",
            "place": {
              "@type": "PlaceRef",
              "@referredType": "GeographicSite",
              "id": "11",
              "href": "http://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
              "name": "Jane Doe home"
            }
          }
        ],
        "@type": "Service"
      },
      "@type": "ServiceQualificationItem"
    }
  },
  "serviceQualificationItem": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "service": {
          "serviceSpecification": {
            "id": "78",
            "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/78",
            "name": "X-Fiber Service",
            "@type": "ServiceSpecificationRef",
            "@referredType": "ServiceSpecification"
          },
          "@type": "Service"
        },
        "@type": "ServiceQualificationItem"
      },
      {
        "id": "2",
        "service": {
          "serviceSpecification": {
            "id": "87",
            "href": "http://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/87",
            "name": "Standard Fiber Service",
            "@type": "ServiceSpecificationRef",
            "@referredType": "ServiceSpecification"
          },
          "@type": "Service"
        },
        "@type": "ServiceQualificationItem"
      }
    ]
  },
  "state": {
    "type": "Property",
    "value": "done"
  },
  "tmfType": {
    "type": "Property",
    "value": "QueryServiceQualification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'QueryServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/QueryServiceQualification/context.jsonld"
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
