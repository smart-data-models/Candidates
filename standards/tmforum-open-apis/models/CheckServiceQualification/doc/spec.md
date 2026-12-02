<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CheckServiceQualification
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **CheckServiceQualification is used to perform a technical eligibility on service configuration(s). It allows to retrieve services that are technically available in the context of the interaction (place, party, service characteristics, ...). (TM Forum TMF645 Service Qualification Management 5.0.0, OpenAPI component CheckServiceQualification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:CheckServiceQualification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CheckServiceQualification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'CheckServiceQualification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CheckServiceQualification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the serviceQualification. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/description](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/description)
- `effectiveQualificationDate[date-time]`: Effective date to serviceQualification completion. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/effectiveQualificationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/effectiveQualificationDate)
- `estimatedResponseDate[date-time]`: A Date by when the provider estimates supplying a response to the qualification request. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/estimatedResponseDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/estimatedResponseDate)
- `expectedQualificationDate[date-time]`: A date (DateTime). Deadline date when the requester expected a qualification answer. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expectedQualificationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expectedQualificationDate)
- `expirationDate[date-time]`: Date when the qualification response expires. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expirationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/expirationDate)
- `state[string]`: Possible values for the state of a task. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/state](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/state)
- `relatedParty[array]`: A list of related party references, defines party or party role linked to this request. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/relatedParty](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/relatedParty)
- `externalIdentifier[array]`: A list of external identifiers associated with this resource. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/externalIdentifier](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/externalIdentifier)
- `errorMessage[array]`: A list of error message contains the error that caused the termination of ServiceQualification task. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/errorMessage](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/ServiceQualification/properties/errorMessage)
- `serviceQualificationItem[array]`: A list of service qualification items. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/serviceQualificationItem](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/serviceQualificationItem)
- `provideAlternative[boolean]`: When the value is TRUE means that alternative solutions should be provided. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/provideAlternative](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/provideAlternative)
- `provideResultReason[boolean]`: When the value is TRUE means that result reason are expected for available or not of product offering. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/provideResultReason](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/provideResultReason)
- `qualificationResult[string]`: Qualification result for this serviceQualification. It could be: qualified (all qualification item are qualified), alternate (At least one item alternate and no item with unqualified), unqualified (At least one item unqualified). Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/qualificationResult](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/qualificationResult)
- `checkServiceQualificationDate[date-time]`: Date when the serviceQualification was submitted. Model: [https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/checkServiceQualificationDate](https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/checkServiceQualificationDate)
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
CheckServiceQualification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:CheckServiceQualification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CheckServiceQualification
      description: NGSI-LD Entity type. It must be equal to 'CheckServiceQualification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''CheckServiceQualification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:CheckServiceQualification:<tmfId>. unique identifier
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
    serviceQualificationItem:
      type: array
      items:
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
              - $ref: '#/$defs/Service'
              - $ref: '#/$defs/ServiceRef'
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
              - $ref: '#/$defs/EntityRef'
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
        - qualificationResult:
            type: string
            description: 'Qualification result for serviceQualification item. It could be: - qualified (request service are available), - unqualified (requested not available and not alternate available), - alternate (requested not available but proposal available)'
          state:
            type: string
            description: 'State of the CheckServiceQualificationItem: described in the state machine diagram'
          eligibilityResultReason:
            type: array
            description: A list of eligibility result reasons (EligibilityResultReason [*]). Reason for eligibility result, whatever the result is (availability or unavailability).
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
                  description: Result reason code
                label:
                  type: string
                  description: Human readable result reason label
          qualificationItemRelationship:
            type: array
            description: A list of qualification item relationships used to describe relationship between serviceQualification item from the same serviceQualification.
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
                  description: Id of the serviceQualificationItem (from the same serviceQualificationItem).
                relationshipType:
                  type: string
                  description: 'Type of relationship (ex: reliesOn, connectedTo, etc...)'
          terminationError:
            type: array
            description: If qualificationItem has not been done properly this lists the error(s) that caused termination of the qualification.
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
                  description: Unique identifier of the termination error
                value:
                  type: string
                  description: 'Text to describe the termination error - for example: Unable to proceed to qualification because incomplete information provided'
          alternateServiceProposal:
            type: array
            description: Alternate service proposal is used when the requested service is not available with characteristic and date asked for. An alternate proposal could be a distinct service Spec close to requested one or same as requested but with a different availability date.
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
                  description: Identifier of a alternate service proposal
                  type: string
                alternateServiceAvailabilityDate:
                  description: Alternate availability date in case seller is not able to meet requested expected availability date for the service
                  type: string
                  format: date-time
                alternateService:
                  type: object
                  description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Service entity and not the ServiceRefOrValue class itself
                  anyOf:
                  - {}
                  - {}
      description: A list of service qualification items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/serviceQualificationItem
    provideAlternative:
      type: boolean
      default: false
      description: When the value is TRUE means that alternative solutions should be provided
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/provideAlternative
    provideResultReason:
      type: boolean
      default: false
      description: When the value is TRUE means that result reason are expected for available or not of product offering.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/provideResultReason
    qualificationResult:
      type: string
      description: 'Qualification result for this serviceQualification. It could be: qualified (all qualification item are qualified), alternate (At least one item alternate and no item with unqualified), unqualified (At least one item unqualified)'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/qualificationResult
    checkServiceQualificationDate:
      type: string
      format: date-time
      description: Date when the serviceQualification was submitted
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF645_ServiceQualification/blob/v5.0.0/TMF645-Service_Qualification_Management-v5.0.0.oas.yaml#/components/schemas/CheckServiceQualification/properties/checkServiceQualificationDate
  type: object
  description: CheckServiceQualification is used to perform a technical eligibility on service configuration(s). It allows to retrieve services that are technically available in the context of the interaction (place, party, service characteristics, ...). (TM Forum TMF645 Service Qualification Management 5.0.0, OpenAPI component CheckServiceQualification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CheckServiceQualification/schema.json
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

#### CheckServiceQualification NGSI-v2 key-values Example

Here is an example of a CheckServiceQualification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckServiceQualification:44",
  "type": "CheckServiceQualification",
  "tmfId": "44",
  "checkServiceQualificationDate": "2023-04-10T19:20:39.239Z",
  "description": "check service qualification illustration",
  "effectiveQualificationDate": "2023-04-11T15:20:39.239Z",
  "estimatedResponseDate": "2023-04-11T15:20:39.239Z",
  "expectedQualificationDate": "2023-04-11T15:20:39.239Z",
  "expirationDate": "2023-04-24T19:20:39.239Z",
  "externalIdentifier": [
    {
      "id": "CSQ1",
      "@type": "ExternalIdentifier"
    }
  ],
  "provideAlternative": true,
  "provideResultReason": true,
  "qualificationResult": "alternate",
  "relatedParty": [
    {
      "role": "Buyer contact",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "456",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "serviceQualificationItem": [
    {
      "id": "1",
      "expectedActivationDate": "2023-04-16T19:20:39.239Z",
      "expectedServiceAvailabilityDate": "2023-04-11T19:20:39.239Z",
      "expirationDate": "2023-04-24T19:20:39.239Z",
      "qualificationResult": "alternate",
      "state": "done",
      "alternateServiceProposal": [
        {
          "id": "1",
          "alternateServiceAvailabilityDate": "2020-04-15T19:20:39.239Z",
          "alternateService": {
            "serviceCharacteristic": [
              {
                "id": "1",
                "name": "BroadcastQuality",
                "valueType": "string",
                "value": "HD",
                "@type": "StringCharacteristic"
              }
            ],
            "serviceSpecification": {
              "id": "23",
              "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
              "name": "TVAccess",
              "@type": "ServiceSpecificationRef",
              "@referredType": "ServiceSpecification"
            },
            "@type": "Service"
          },
          "@type": "AlternateServiceProposal"
        }
      ],
      "eligibilityResultReason": [
        {
          "code": "26-001",
          "label": "not enough bandwith at this place",
          "@type": "EligibilityResultReason"
        }
      ],
      "service": {
        "place": [
          {
            "role": "Installation place",
            "@type": "RelatedPlaceRefOrValue",
            "place": {
              "@type": "PlaceRef",
              "@referredType": "GeographicSite",
              "id": "11",
              "href": "https://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
              "name": "Jane Doe home"
            }
          }
        ],
        "serviceCharacteristic": [
          {
            "id": "1",
            "name": "BroadcastQuality",
            "valueType": "string",
            "value": "4K",
            "@type": "StringCharacteristic"
          }
        ],
        "serviceSpecification": {
          "id": "23",
          "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
          "name": "TVAccess",
          "@type": "ServiceSpecificationRef",
          "@referredType": "ServiceSpecification"
        },
        "@type": "Service"
      },
      "@type": "CheckServiceQualificationItem"
    }
  ],
  "state": "done",
  "tmfType": "CheckServiceQualification",
  "source": "Adapted from the example payload 'CheckServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### CheckServiceQualification NGSI-v2 normalized Example

Here is an example of a CheckServiceQualification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckServiceQualification:44",
  "type": "CheckServiceQualification",
  "tmfId": {
    "type": "Text",
    "value": "44"
  },
  "checkServiceQualificationDate": {
    "type": "DateTime",
    "value": "2023-04-10T19:20:39.239Z"
  },
  "description": {
    "type": "Text",
    "value": "check service qualification illustration"
  },
  "effectiveQualificationDate": {
    "type": "DateTime",
    "value": "2023-04-11T15:20:39.239Z"
  },
  "estimatedResponseDate": {
    "type": "DateTime",
    "value": "2023-04-11T15:20:39.239Z"
  },
  "expectedQualificationDate": {
    "type": "DateTime",
    "value": "2023-04-11T15:20:39.239Z"
  },
  "expirationDate": {
    "type": "DateTime",
    "value": "2023-04-24T19:20:39.239Z"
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
  "provideAlternative": {
    "type": "Boolean",
    "value": true
  },
  "provideResultReason": {
    "type": "Boolean",
    "value": true
  },
  "qualificationResult": {
    "type": "Text",
    "value": "alternate"
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "Buyer contact",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "456",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "serviceQualificationItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "expectedActivationDate": "2023-04-16T19:20:39.239Z",
        "expectedServiceAvailabilityDate": "2023-04-11T19:20:39.239Z",
        "expirationDate": "2023-04-24T19:20:39.239Z",
        "qualificationResult": "alternate",
        "state": "done",
        "alternateServiceProposal": [
          {
            "id": "1",
            "alternateServiceAvailabilityDate": "2020-04-15T19:20:39.239Z",
            "alternateService": {
              "serviceCharacteristic": [
                {
                  "id": "1",
                  "name": "BroadcastQuality",
                  "valueType": "string",
                  "value": "HD",
                  "@type": "StringCharacteristic"
                }
              ],
              "serviceSpecification": {
                "id": "23",
                "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
                "name": "TVAccess",
                "@type": "ServiceSpecificationRef",
                "@referredType": "ServiceSpecification"
              },
              "@type": "Service"
            },
            "@type": "AlternateServiceProposal"
          }
        ],
        "eligibilityResultReason": [
          {
            "code": "26-001",
            "label": "not enough bandwith at this place",
            "@type": "EligibilityResultReason"
          }
        ],
        "service": {
          "place": [
            {
              "role": "Installation place",
              "@type": "RelatedPlaceRefOrValue",
              "place": {
                "@type": "PlaceRef",
                "@referredType": "GeographicSite",
                "id": "11",
                "href": "https://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
                "name": "Jane Doe home"
              }
            }
          ],
          "serviceCharacteristic": [
            {
              "id": "1",
              "name": "BroadcastQuality",
              "valueType": "string",
              "value": "4K",
              "@type": "StringCharacteristic"
            }
          ],
          "serviceSpecification": {
            "id": "23",
            "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
            "name": "TVAccess",
            "@type": "ServiceSpecificationRef",
            "@referredType": "ServiceSpecification"
          },
          "@type": "Service"
        },
        "@type": "CheckServiceQualificationItem"
      }
    ]
  },
  "state": {
    "type": "Text",
    "value": "done"
  },
  "tmfType": {
    "type": "Text",
    "value": "CheckServiceQualification"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'CheckServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### CheckServiceQualification NGSI-LD key-values Example

Here is an example of a CheckServiceQualification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckServiceQualification:44",
  "type": "CheckServiceQualification",
  "tmfId": "44",
  "checkServiceQualificationDate": "2023-04-10T19:20:39.239Z",
  "description": "check service qualification illustration",
  "effectiveQualificationDate": "2023-04-11T15:20:39.239Z",
  "estimatedResponseDate": "2023-04-11T15:20:39.239Z",
  "expectedQualificationDate": "2023-04-11T15:20:39.239Z",
  "expirationDate": "2023-04-24T19:20:39.239Z",
  "externalIdentifier": [
    {
      "id": "CSQ1",
      "@type": "ExternalIdentifier"
    }
  ],
  "provideAlternative": true,
  "provideResultReason": true,
  "qualificationResult": "alternate",
  "relatedParty": [
    {
      "role": "Buyer contact",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "456",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "serviceQualificationItem": [
    {
      "id": "1",
      "expectedActivationDate": "2023-04-16T19:20:39.239Z",
      "expectedServiceAvailabilityDate": "2023-04-11T19:20:39.239Z",
      "expirationDate": "2023-04-24T19:20:39.239Z",
      "qualificationResult": "alternate",
      "state": "done",
      "alternateServiceProposal": [
        {
          "id": "1",
          "alternateServiceAvailabilityDate": "2020-04-15T19:20:39.239Z",
          "alternateService": {
            "serviceCharacteristic": [
              {
                "id": "1",
                "name": "BroadcastQuality",
                "valueType": "string",
                "value": "HD",
                "@type": "StringCharacteristic"
              }
            ],
            "serviceSpecification": {
              "id": "23",
              "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
              "name": "TVAccess",
              "@type": "ServiceSpecificationRef",
              "@referredType": "ServiceSpecification"
            },
            "@type": "Service"
          },
          "@type": "AlternateServiceProposal"
        }
      ],
      "eligibilityResultReason": [
        {
          "code": "26-001",
          "label": "not enough bandwith at this place",
          "@type": "EligibilityResultReason"
        }
      ],
      "service": {
        "place": [
          {
            "role": "Installation place",
            "@type": "RelatedPlaceRefOrValue",
            "place": {
              "@type": "PlaceRef",
              "@referredType": "GeographicSite",
              "id": "11",
              "href": "https://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
              "name": "Jane Doe home"
            }
          }
        ],
        "serviceCharacteristic": [
          {
            "id": "1",
            "name": "BroadcastQuality",
            "valueType": "string",
            "value": "4K",
            "@type": "StringCharacteristic"
          }
        ],
        "serviceSpecification": {
          "id": "23",
          "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
          "name": "TVAccess",
          "@type": "ServiceSpecificationRef",
          "@referredType": "ServiceSpecification"
        },
        "@type": "Service"
      },
      "@type": "CheckServiceQualificationItem"
    }
  ],
  "state": "done",
  "tmfType": "CheckServiceQualification",
  "source": "Adapted from the example payload 'CheckServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CheckServiceQualification/context.jsonld"
  ]
}
```

</details>

#### CheckServiceQualification NGSI-LD normalized Example

Here is an example of a CheckServiceQualification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CheckServiceQualification:44",
  "type": "CheckServiceQualification",
  "tmfId": {
    "type": "Property",
    "value": "44"
  },
  "checkServiceQualificationDate": {
    "type": "Property",
    "value": "2023-04-10T19:20:39.239Z"
  },
  "description": {
    "type": "Property",
    "value": "check service qualification illustration"
  },
  "effectiveQualificationDate": {
    "type": "Property",
    "value": "2023-04-11T15:20:39.239Z"
  },
  "estimatedResponseDate": {
    "type": "Property",
    "value": "2023-04-11T15:20:39.239Z"
  },
  "expectedQualificationDate": {
    "type": "Property",
    "value": "2023-04-11T15:20:39.239Z"
  },
  "expirationDate": {
    "type": "Property",
    "value": "2023-04-24T19:20:39.239Z"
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
  "provideAlternative": {
    "type": "Property",
    "value": true
  },
  "provideResultReason": {
    "type": "Property",
    "value": true
  },
  "qualificationResult": {
    "type": "Property",
    "value": "alternate"
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "Buyer contact",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "456",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/individual/456",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "serviceQualificationItem": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "expectedActivationDate": "2023-04-16T19:20:39.239Z",
        "expectedServiceAvailabilityDate": "2023-04-11T19:20:39.239Z",
        "expirationDate": "2023-04-24T19:20:39.239Z",
        "qualificationResult": "alternate",
        "state": "done",
        "alternateServiceProposal": [
          {
            "id": "1",
            "alternateServiceAvailabilityDate": "2020-04-15T19:20:39.239Z",
            "alternateService": {
              "serviceCharacteristic": [
                {
                  "id": "1",
                  "name": "BroadcastQuality",
                  "valueType": "string",
                  "value": "HD",
                  "@type": "StringCharacteristic"
                }
              ],
              "serviceSpecification": {
                "id": "23",
                "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
                "name": "TVAccess",
                "@type": "ServiceSpecificationRef",
                "@referredType": "ServiceSpecification"
              },
              "@type": "Service"
            },
            "@type": "AlternateServiceProposal"
          }
        ],
        "eligibilityResultReason": [
          {
            "code": "26-001",
            "label": "not enough bandwith at this place",
            "@type": "EligibilityResultReason"
          }
        ],
        "service": {
          "place": [
            {
              "role": "Installation place",
              "@type": "RelatedPlaceRefOrValue",
              "place": {
                "@type": "PlaceRef",
                "@referredType": "GeographicSite",
                "id": "11",
                "href": "https://mycsp.com:8080/tmf-api/geographicSiteManagement/v5/geographicSite/11",
                "name": "Jane Doe home"
              }
            }
          ],
          "serviceCharacteristic": [
            {
              "id": "1",
              "name": "BroadcastQuality",
              "valueType": "string",
              "value": "4K",
              "@type": "StringCharacteristic"
            }
          ],
          "serviceSpecification": {
            "id": "23",
            "href": "https://mycsp.com:8080/tmf-api/serviceCatalogManagement/v5/serviceSpecification/23",
            "name": "TVAccess",
            "@type": "ServiceSpecificationRef",
            "@referredType": "ServiceSpecification"
          },
          "@type": "Service"
        },
        "@type": "CheckServiceQualificationItem"
      }
    ]
  },
  "state": {
    "type": "Property",
    "value": "done"
  },
  "tmfType": {
    "type": "Property",
    "value": "CheckServiceQualification"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'CheckServiceQualification_retrieve_example_response' of the TMF645 Service Qualification Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/CheckServiceQualification/context.jsonld"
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
