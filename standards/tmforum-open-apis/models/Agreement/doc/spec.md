<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Agreement
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. (TM Forum TMF651 Agreement Management 4.0.0, Swagger definition Agreement; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Agreement:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Agreement'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Agreement:&lt;tmfId&gt;. Unique identifier for the agreement. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/id](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/id)
- `href[string]`: Unique url identifying the agreement as a resource. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/href](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/href)
- `agreementType[string]`: The type of the agreement. For example commercial. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementType](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementType)
- `description[string]`: Narrative that explains the agreement and details about the it , such as why the agreement is taking place. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/description](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/description)
- `documentNumber[integer]`: A reference number assigned to an Agreement that follows a prescribed numbering system. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/documentNumber](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/documentNumber)
- `initialDate[date-time]`: Date at which the agreement was initialized. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/initialDate](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/initialDate)
- `name[string]`: A human-readable name for the agreement. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/name](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/name)
- `statementOfIntent[string]`: An overview and goals of the Agreement. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/statementOfIntent](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/statementOfIntent)
- `status[string]`: The current status of the agreement. Typical values are: in process, approved and rejected. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/status](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/status)
- `version[string]`: A string identifying the version of the agreement. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/version](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/version)
- `agreementAuthorization[array]`: A business participant that is responsible for approving the agreement. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementAuthorization](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementAuthorization)
- `agreementItem[array]`: A part of the agreement expressed in terms of a product offering and possibly including specific terms and conditions. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementItem](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementItem)
- `agreementPeriod[object]`: The time period during which the Agreement is in effect. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementPeriod](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementPeriod)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `agreementSpecification[uri]`: AgreementSpecification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships. In TMF this is a AgreementSpecificationRef object; here the NGSI-LD id of the referenced AgreementSpecification entity (urn:ngsi-ld:AgreementSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementSpecification](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementSpecification)
- `associatedAgreement[array]`: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/associatedAgreement](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/associatedAgreement)
- `characteristic[array]`: Describes a given characteristic of an object or entity through a name/value pair. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/characteristic](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/characteristic)
- `completionDate[object]`: Date at which the agreement is completed. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/completionDate](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/completionDate)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `engagedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/engagedParty](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/engagedParty)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@baseType](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@schemaLocation](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Agreement' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@type](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `agreementItem`
- `agreementType`
- `engagedParty`
- `id`
- `name`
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
Agreement:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Agreement:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Agreement
      description: NGSI-LD Entity type. It must be equal to 'Agreement'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Agreement:<tmfId>. Unique identifier for the agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/id
    href:
      type: string
      description: Unique url identifying the agreement as a resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/href
    agreementType:
      type: string
      description: The type of the agreement. For example commercial
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementType
    description:
      type: string
      description: Narrative that explains the agreement and details about the it , such as why the agreement is taking place.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/description
    documentNumber:
      type: integer
      description: A reference number assigned to an Agreement that follows a prescribed numbering system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/documentNumber
    initialDate:
      type: string
      format: date-time
      description: Date at which the agreement was initialized
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/initialDate
    name:
      type: string
      description: A human-readable name for the agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/name
    statementOfIntent:
      type: string
      description: An overview and goals of the Agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/statementOfIntent
    status:
      type: string
      description: 'The current status of the agreement. Typical values are: in process, approved and rejected'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/status
    version:
      type: string
      description: A string identifying the version of the agreement
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/version
    agreementAuthorization:
      type: array
      items:
        type: object
        description: A business participant that is responsible for approving the agreement.
        properties:
          date:
            type: string
            format: date-time
            description: The date associated with the authorization state.
          signatureRepresentation:
            type: string
            description: Indication that represents whether the signature is a physical paper signature or a digital signature.
          state:
            type: string
            description: Current status of the authorization, for example in process, approved, rejected.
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
      description: A business participant that is responsible for approving the agreement.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementAuthorization
    agreementItem:
      type: array
      items:
        type: object
        description: A part of the agreement expressed in terms of a product offering and possibly including specific terms and conditions.
        properties:
          product:
            type: array
            items:
              type: object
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
            description: The list of products indirectly referred by this agreement item (since an agreement item refers primarily to product offerings)
          productOffering:
            type: array
            items:
              type: object
              description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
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
            description: The list of product offerings referred by this agreement item
          termOrCondition:
            type: array
            items:
              type: object
              description: Aspects of the agreement not formally specified elsewhere in the agreement and that cannot be captured elsewhere in a formal notation, or automatically monitored and require a more human level of management.
              properties:
                id:
                  type: string
                  description: Unique number assigned for reference.
                description:
                  type: string
                  description: Text that explains the term or condition of the agreement.
                validFor:
                  type: object
                  description: The period of time during which the term or condition of the agreement applies.
                  properties:
                    endDateTime:
                      type: string
                      format: date-time
                      description: End of the time period, using IETC-RFC-3339 format
                    startDateTime:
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
      minItems: 1
      description: A part of the agreement expressed in terms of a product offering and possibly including specific terms and conditions.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementItem
    agreementPeriod:
      type: object
      description: The time period during which the Agreement is in effect.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementPeriod
      properties:
        endDateTime:
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    agreementSpecification:
      type: string
      format: uri
      description: AgreementSpecification reference. An AgreementSpecification represents a template of an agreement that can be used when establishing partnerships. In TMF this is a AgreementSpecificationRef object; here the NGSI-LD id of the referenced AgreementSpecification entity (urn:ngsi-ld:AgreementSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/agreementSpecification
    associatedAgreement:
      type: array
      items:
        type: string
        format: uri
      description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/associatedAgreement
    characteristic:
      type: array
      items:
        type: object
        description: Describes a given characteristic of an object or entity through a name/value pair.
        required:
        - name
        - value
        properties:
          name:
            type: string
            description: Name of the characteristic
          valueType:
            type: string
            description: Data type of the value of the characteristic
          value:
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
      description: Describes a given characteristic of an object or entity through a name/value pair.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/characteristic
    completionDate:
      type: object
      description: Date at which the agreement is completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/completionDate
      properties:
        endDateTime:
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    engagedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        - name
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
      minItems: 1
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/engagedParty
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Agreement'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/Agreement/properties/@type
  type: object
  description: An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications. (TM Forum TMF651 Agreement Management 4.0.0, Swagger definition Agreement; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - agreementItem
  - agreementType
  - engagedParty
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Agreement/schema.json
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

#### Agreement NGSI-v2 key-values Example

Here is an example of a Agreement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c",
  "type": "Agreement",
  "tmfId": "7c88d216-0000-4000-8000-d3e2dde1a47c",
  "tmfType": "Agreement",
  "agreementType": "example agreementType",
  "description": "Illustrative Agreement (synthetic example generated from the TMF651 schema).",
  "documentNumber": 1,
  "initialDate": "2026-01-15T10:00:00Z",
  "name": "Example Agreement",
  "statementOfIntent": "example statementOfIntent",
  "status": "example status",
  "version": "example version",
  "agreementItem": [
    {
      "@type": "AgreementItem"
    }
  ],
  "agreementSpecification": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543",
  "associatedAgreement": [
    "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
  ],
  "engagedParty": [
    {
      "id": "1",
      "name": "example name",
      "role": "example role",
      "@referredType": "Organization",
      "@type": "RelatedParty"
    }
  ],
  "source": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for Agreement); values are placeholders, not real data."
}
```

</details>

#### Agreement NGSI-v2 normalized Example

Here is an example of a Agreement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c",
  "type": "Agreement",
  "tmfId": {
    "type": "Text",
    "value": "7c88d216-0000-4000-8000-d3e2dde1a47c"
  },
  "tmfType": {
    "type": "Text",
    "value": "Agreement"
  },
  "agreementType": {
    "type": "Text",
    "value": "example agreementType"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Agreement (synthetic example generated from the TMF651 schema)."
  },
  "documentNumber": {
    "type": "Number",
    "value": 1
  },
  "initialDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "name": {
    "type": "Text",
    "value": "Example Agreement"
  },
  "statementOfIntent": {
    "type": "Text",
    "value": "example statementOfIntent"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "agreementItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "AgreementItem"
      }
    ]
  },
  "agreementSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543"
  },
  "associatedAgreement": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
    ]
  },
  "engagedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "name": "example name",
        "role": "example role",
        "@referredType": "Organization",
        "@type": "RelatedParty"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for Agreement); values are placeholders, not real data."
  }
}
```

</details>

#### Agreement NGSI-LD key-values Example

Here is an example of a Agreement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c",
  "type": "Agreement",
  "tmfId": "7c88d216-0000-4000-8000-d3e2dde1a47c",
  "tmfType": "Agreement",
  "agreementType": "example agreementType",
  "description": "Illustrative Agreement (synthetic example generated from the TMF651 schema).",
  "documentNumber": 1,
  "initialDate": "2026-01-15T10:00:00Z",
  "name": "Example Agreement",
  "statementOfIntent": "example statementOfIntent",
  "status": "example status",
  "version": "example version",
  "agreementItem": [
    {
      "@type": "AgreementItem"
    }
  ],
  "agreementSpecification": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543",
  "associatedAgreement": [
    "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
  ],
  "engagedParty": [
    {
      "id": "1",
      "name": "example name",
      "role": "example role",
      "@referredType": "Organization",
      "@type": "RelatedParty"
    }
  ],
  "source": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for Agreement); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Agreement/context.jsonld"
  ]
}
```

</details>

#### Agreement NGSI-LD normalized Example

Here is an example of a Agreement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c",
  "type": "Agreement",
  "tmfId": {
    "type": "Property",
    "value": "7c88d216-0000-4000-8000-d3e2dde1a47c"
  },
  "tmfType": {
    "type": "Property",
    "value": "Agreement"
  },
  "agreementType": {
    "type": "Property",
    "value": "example agreementType"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Agreement (synthetic example generated from the TMF651 schema)."
  },
  "documentNumber": {
    "type": "Property",
    "value": 1
  },
  "initialDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "name": {
    "type": "Property",
    "value": "Example Agreement"
  },
  "statementOfIntent": {
    "type": "Property",
    "value": "example statementOfIntent"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "agreementItem": {
    "type": "Property",
    "value": [
      {
        "@type": "AgreementItem"
      }
    ]
  },
  "agreementSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543"
  },
  "associatedAgreement": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
    ]
  },
  "engagedParty": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "name": "example name",
        "role": "example role",
        "@referredType": "Organization",
        "@type": "RelatedParty"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for Agreement); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Agreement/context.jsonld"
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
