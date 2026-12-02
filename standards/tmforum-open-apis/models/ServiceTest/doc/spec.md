<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceTest
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A service test is an entity that exists for a controlled test invocation on a service. The service test is executed according to a schedule and contains service test configuration parameters that are to be applied at execution time, and service test measures that result. (TM Forum TMF653 Service Test Management 5.0.0, OpenAPI component ServiceTest; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ServiceTest:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceTest'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ServiceTest' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceTest:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `characteristic[array]`: List of characteristics with values that define the test run. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/characteristic](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/characteristic)
- `description[string]`: Description of the service test. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/description](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/description)
- `endDateTime[date-time]`: The end date and time of the service test. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/endDateTime](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/endDateTime)
- `mode[string]`: An indication of whether the service test is running in 'PROACTIVE' or 'ONDEMAND' mode. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/mode](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/mode)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/validFor](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETF-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETF-RFC-3339 format
- `relatedParty[array]`: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/relatedParty](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/relatedParty)
- `externalIdentifier[array]`: A list of external identifiers assoicated with this service. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/externalIdentifier](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/externalIdentifier)
- `startDateTime[date-time]`: The start date and time of the service test. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/startDateTime](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/startDateTime)
- `state[string]`: Possible values for the state of the execution. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/state](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/state)
- `testMeasure[array]`: The results of the test in terms of the measured metrics. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/testMeasure](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/testMeasure)
- `serviceTestRelationship[array]`: A relationship to an array of service test references eg. service tests executed on related composite or atomic services. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/serviceTestRelationship](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/serviceTestRelationship)
- `relatedService[uri]`: Service reference, for when Service is used by other entities. In TMF this is a ServiceRef object; here the NGSI-LD id of the referenced Service entity (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/relatedService](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/relatedService)
- `testSpecification[uri]`: Service Test specification reference: ServiceTestSpecification(s) required to realize a Test Specification. In TMF this is a ServiceTestSpecificationRef object; here the NGSI-LD id of the referenced ServiceTestSpecification entity (urn:ngsi-ld:ServiceTestSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/testSpecification](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/testSpecification)
- `name[string]`: The name of the service test. Model: [https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/name](https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/name)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
- `relatedService`
- `testSpecification`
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
ServiceTest:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ServiceTest:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceTest
      description: NGSI-LD Entity type. It must be equal to 'ServiceTest'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ServiceTest'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ServiceTest:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    characteristic:
      type: array
      items:
        description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
              description: Another Characteristic that is related to the current Characteristic;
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
      description: List of characteristics with values that define the test run
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/characteristic
    description:
      type: string
      description: Description of the service test
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/description
    endDateTime:
      type: string
      format: date-time
      description: The end date and time of the service test
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/endDateTime
    mode:
      type: string
      examples:
      - Proactive
      description: An indication of whether the service test is running in 'PROACTIVE' or 'ONDEMAND' mode
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/mode
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETF-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETF-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
    relatedParty:
      type: array
      items:
        description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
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
            - description: A Party reference
              allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - description: Party role reference. A party role represents the part played by a party in a given context.
              allOf:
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
      description: A list of related party references (RelatedParty [*]). A related party defines party or party role linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/relatedParty
    externalIdentifier:
      type: array
      items:
        description: An identification of an entity that is owned by or originates in a software system different from the current system, for example a ProductOrder handed off from a commerce platform into an order handling system. The structure identifies the system itself, the nature of the entity within the system (e.g. class name) and the unique ID of the entity within the system. It is anticipated that multiple external IDs can be held for a single entity, e.g. if the entity passed through multiple systems on the way to the current system. In this case the consumer is expected to sequence the IDs in the array in reverse order of provenance, i.e. most recent system first in the list.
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
      description: A list of external identifiers assoicated with this service
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/externalIdentifier
    startDateTime:
      type: string
      format: date-time
      description: The start date and time of the service test.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/startDateTime
    state:
      enum:
      - acknowledged
      - rejected
      - pending
      - inProgress
      - cancelled
      - completed
      - failed
      type: string
      description: Possible values for the state of the execution
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/state
    testMeasure:
      type: array
      items:
        description: A TestMeasure specifies a measure of a specific aspect of a product, service, or resource test, such as lost packets or connectivity status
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
        - accuracy:
            type: number
            format: float
            description: The percentage accuracy expressed in float notation, specifying the degree closeness between the measured value and the actual value. eg. if scale range is up to 500, accuracy could be defined as +-0.5%, expressed as 0.005 in float notation
          captureDateTime:
            type: string
            format: date-time
            description: The date and time that the metric was captured
          testMeasureDefinitionId:
            type: string
            description: reference to the associated testMeasureDefinition in serviceTestSpecification. This property is unique among a list of testMeasures. Each testMeasureDefinition is referenced at most once within a run time ServiceTest instance.
          captureMethod:
            type: string
            description: 'The method used to capture the Metrics, examples: probes, automated data capture, optical mark recognition, barcode recognition, voice recognition(This may be replaced by a set of entities similar to the Performance Monitoring Ref)'
          metricName:
            type: string
            description: The name of the metric
          metricDescription:
            type: string
            description: Brief description of the metric
          metricUri:
            type: string
            description: Hyperlink to access a metric for detail information
          ruleViolation:
            type: array
            description: A list of rules that were violated in this test measure
            items:
              description: A measureThresholdRuleViolation is a violation of a rule that defines the in the MericDefMeasureThresholdRule.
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
              - conformanceComparatorLower:
                  type: string
                  description: An operator that when applied on a value specifies whether a threshold is crossed or ceased to be crossed. This operator is used to compare with the conformanceTargetLower if used.
                conformanceComparatorExact:
                  type: boolean
                  description: An operator that when applied on a value specifies whether it is the same target value or not. This operator is used to compare with the conformanceTargetExact if used.
                conformanceComparatorUpper:
                  type: string
                  description: An operator that when applied on a value specifies whether a threshold is crossed or ceased to be crossed. This operator is used to compare with the conformanceTargetUpper if used.
                conformanceTargetLower:
                  type: string
                  description: To cater for values that are not numerical test metrics. A value used to determine if the threshold is crossed or ceases to be crossed. It represents the lower limit. The value should be less than the conformanceTargetUpper if used. The conformance comparators should also be logically defined so as to not lead to a logically impossible condition.
                conformanceTargetUpper:
                  type: string
                  description: To cater for values that are not numerical test metrics. A value used to determine if the threshold is crossed or ceases to be crossed. It represents the Upper limit. The value should be greater than the conformanceTargetLower if used. The conformance comparators should also be logically defined so as to not lead to a logically impossible condition.
                description:
                  type: string
                  description: Description that helps reference the MetricDefMeasureThresholdRule that this rule violation refers to
                name:
                  type: string
                  description: Name that helps reference the MetricDefMeasureThresholdRule that this rule violation refers to.
                numberOfAllowedCrossing:
                  type: integer
                  description: The number of allowed crossing occurrences in reference to the tolerancePeriod without a consequence being initiated.
                thresholdRuleSeverity:
                  type: string
                  description: A severity level that defines the severity of threshold rule violation eg. Critical, Warning, Informational. A crossing for each level may require a different condition and possibly trigger a different consequence.
                conformanceTargetExact:
                  type: string
                  description: To cater for values that are not numerical test metrics (e.g. a DSL line can be Synchronised or Unsynchronised. If the latter, the test should result in a rule violation).The allowed value can contain a REGEX expression.
                tolerancePeriod:
                  type: object
                  description: A time interval in a given unit of time
                  properties: {}
                appliedConsequence:
                  type: array
                  description: An Applied Consequence defines the action (prescribed action or notification) to take when a MeasureThresholdRuleViolation occurs.
                  items: {}
          unitOfMeasure:
            type: string
            description: The unit of measure for the metric values, such as bit, byte, erlang [ISO 80000].
          value:
            description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
            allOf:
            - type: object
              description: Base Extensible schema for use in TMForum Open-APIs - When used for in a schema it means that the Entity described by the schema MUST be extended with the @type
              properties:
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
              required:
              - '@type'
            - type: object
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
                  description: Collection of characteristic relationships
                  items:
                    description: Another Characteristic that is related to the current Characteristic;
                    allOf:
                    - {}
                    - {}
              required:
              - name
          testMeasureCharacteristic:
            type: array
            description: A list of additional characteristics that characterize this test measurement (usageCharacteristic [*])
            items:
              description: 'Describes a given characteristic of an object or entity through a name/value pair. This is an abstract base class, the actual value is in one of the strongly-typed subclasses : StringCharacteristic, ObjectCharacteristic, FloatCharacteristic, BooleanCharacteristic, NumberCharacteristic, IntegerCharacteristic, StringArrayCharacteristic, ObjectArrayCharacteristic, BooleanArrayCharacteristic, NumberArrayCharacteristic, IntegerArrayCharacteristic...'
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
                  items: {}
      description: The results of the test in terms of the measured metrics
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/testMeasure
    serviceTestRelationship:
      type: array
      items:
        description: Linked service order item to the one containing this attribute
        allOf:
        - description: Entity reference schema to be use for all entityRef class.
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
          - href:
              type: string
              description: Hyperlink reference
            id:
              type: string
              description: unique identifier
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
        - role:
            type: string
            description: The association role for this service test
          validFor:
            type: object
            description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
            properties:
              startDateTime:
                description: Start of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
              endDateTime:
                description: End of the time period, using IETF-RFC-3339 format
                type: string
                format: date-time
                examples:
                - '1985-04-12T23:20:50.52Z'
          relationshipType:
            type: string
            description: Type of relationship such as substitution, dependency, exclusivity
      description: A relationship to an array of service test references eg. service tests executed on related composite or atomic services
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/serviceTestRelationship
    relatedService:
      type: string
      format: uri
      description: Service reference, for when Service is used by other entities. In TMF this is a ServiceRef object; here the NGSI-LD id of the referenced Service entity (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/relatedService
    testSpecification:
      type: string
      format: uri
      description: 'Service Test specification reference: ServiceTestSpecification(s) required to realize a Test Specification. In TMF this is a ServiceTestSpecificationRef object; here the NGSI-LD id of the referenced ServiceTestSpecification entity (urn:ngsi-ld:ServiceTestSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.'
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/testSpecification
    name:
      type: string
      description: The name of the service test
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF653_ServiceTestManagement/blob/v5.0.0/TMF653-Service_Test_Management-v5.0.0.oas.yaml#/components/schemas/ServiceTest/properties/name
  type: object
  description: A service test is an entity that exists for a controlled test invocation on a service. The service test is executed according to a schedule and contains service test configuration parameters that are to be applied at execution time, and service test measures that result. (TM Forum TMF653 Service Test Management 5.0.0, OpenAPI component ServiceTest; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - relatedService
  - testSpecification
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceTest/schema.json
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

#### ServiceTest NGSI-v2 key-values Example

Here is an example of a ServiceTest in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTest:89757",
  "type": "ServiceTest",
  "tmfId": "89757",
  "name": "fixed broadband service test",
  "description": "Speed Test for Fixed Broadband service",
  "mode": "PROACTIVE",
  "startDateTime": "2016-03-02T23:59:59.00Z",
  "endDateTime": "2016-03-02T23:59:59.30Z",
  "state": "completed",
  "validFor": {
    "startDateTime": "2016-03-02T23:59:59.00Z",
    "endDateTime": "2016-04-02T23:59:59.00Z"
  },
  "relatedParty": [
    {
      "role": "testSupervisor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "9866",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "relatedService": "urn:ngsi-ld:Service:21",
  "testSpecification": "urn:ngsi-ld:ServiceTestSpecification:22",
  "characteristic": [
    {
      "id": "1",
      "@type": "BooleanCharacteristic",
      "name": "restart",
      "valueType": "boolean",
      "value": true
    }
  ],
  "testMeasure": [
    {
      "@type": "TestMeasure",
      "accuracy": 0.001,
      "captureDateTime": "2016-03-02T11:12:00.00Z",
      "testMeasureDefinitionId": "10",
      "captureMethod": "automatic capture by instrument",
      "metricDescription": "This is the flow speed in a service",
      "metricName": "Flow speed",
      "unitOfMeasure": "bits per second",
      "value": {
        "id": "3",
        "name": "Flow speed",
        "valueType": "number",
        "value": 3000,
        "@type": "NumberCharacteristic"
      },
      "ruleViolation": [
        {
          "@type": "MeasureThresholdRuleViolation",
          "conformanceTargetUpper": "2500",
          "conformanceComparatorUpper": "greater than ",
          "description": "This speed is greater than the target upper",
          "name": "tooMuchTraffic",
          "numberOfAllowedCrossing": 0,
          "thresholdRuleSeverity": "1",
          "appliedConsequence": [
            {
              "@type": "AppliedConsequence",
              "appliedAction": "sendWarning",
              "description": "send a warning to the system",
              "name": "sendWarning",
              "repeatAction": false
            },
            {
              "@type": "AppliedConsequence",
              "appliedAction": "generateReport",
              "description": "generate a warning report",
              "name": "generateReport",
              "repeatAction": false
            }
          ]
        }
      ]
    }
  ],
  "tmfType": "ServiceTest",
  "tmfBaseType": "ServiceTest",
  "source": "Adapted from the example payload 'ServiceTest_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ServiceTest NGSI-v2 normalized Example

Here is an example of a ServiceTest in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTest:89757",
  "type": "ServiceTest",
  "tmfId": {
    "type": "Text",
    "value": "89757"
  },
  "name": {
    "type": "Text",
    "value": "fixed broadband service test"
  },
  "description": {
    "type": "Text",
    "value": "Speed Test for Fixed Broadband service"
  },
  "mode": {
    "type": "Text",
    "value": "PROACTIVE"
  },
  "startDateTime": {
    "type": "DateTime",
    "value": "2016-03-02T23:59:59.00Z"
  },
  "endDateTime": {
    "type": "DateTime",
    "value": "2016-03-02T23:59:59.30Z"
  },
  "state": {
    "type": "Text",
    "value": "completed"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2016-03-02T23:59:59.00Z",
      "endDateTime": "2016-04-02T23:59:59.00Z"
    }
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "testSupervisor",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "9866",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "relatedService": {
    "type": "URL",
    "value": "urn:ngsi-ld:Service:21"
  },
  "testSpecification": {
    "type": "URL",
    "value": "urn:ngsi-ld:ServiceTestSpecification:22"
  },
  "characteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "@type": "BooleanCharacteristic",
        "name": "restart",
        "valueType": "boolean",
        "value": true
      }
    ]
  },
  "testMeasure": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "TestMeasure",
        "accuracy": 0.001,
        "captureDateTime": "2016-03-02T11:12:00.00Z",
        "testMeasureDefinitionId": "10",
        "captureMethod": "automatic capture by instrument",
        "metricDescription": "This is the flow speed in a service",
        "metricName": "Flow speed",
        "unitOfMeasure": "bits per second",
        "value": {
          "id": "3",
          "name": "Flow speed",
          "valueType": "number",
          "value": 3000,
          "@type": "NumberCharacteristic"
        },
        "ruleViolation": [
          {
            "@type": "MeasureThresholdRuleViolation",
            "conformanceTargetUpper": "2500",
            "conformanceComparatorUpper": "greater than ",
            "description": "This speed is greater than the target upper",
            "name": "tooMuchTraffic",
            "numberOfAllowedCrossing": 0,
            "thresholdRuleSeverity": "1",
            "appliedConsequence": [
              {
                "@type": "AppliedConsequence",
                "appliedAction": "sendWarning",
                "description": "send a warning to the system",
                "name": "sendWarning",
                "repeatAction": false
              },
              {
                "@type": "AppliedConsequence",
                "appliedAction": "generateReport",
                "description": "generate a warning report",
                "name": "generateReport",
                "repeatAction": false
              }
            ]
          }
        ]
      }
    ]
  },
  "tmfType": {
    "type": "Text",
    "value": "ServiceTest"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "ServiceTest"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'ServiceTest_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ServiceTest NGSI-LD key-values Example

Here is an example of a ServiceTest in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTest:89757",
  "type": "ServiceTest",
  "tmfId": "89757",
  "name": "fixed broadband service test",
  "description": "Speed Test for Fixed Broadband service",
  "mode": "PROACTIVE",
  "startDateTime": "2016-03-02T23:59:59.00Z",
  "endDateTime": "2016-03-02T23:59:59.30Z",
  "state": "completed",
  "validFor": {
    "startDateTime": "2016-03-02T23:59:59.00Z",
    "endDateTime": "2016-04-02T23:59:59.00Z"
  },
  "relatedParty": [
    {
      "role": "testSupervisor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "9866",
        "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  ],
  "relatedService": "urn:ngsi-ld:Service:21",
  "testSpecification": "urn:ngsi-ld:ServiceTestSpecification:22",
  "characteristic": [
    {
      "id": "1",
      "@type": "BooleanCharacteristic",
      "name": "restart",
      "valueType": "boolean",
      "value": true
    }
  ],
  "testMeasure": [
    {
      "@type": "TestMeasure",
      "accuracy": 0.001,
      "captureDateTime": "2016-03-02T11:12:00.00Z",
      "testMeasureDefinitionId": "10",
      "captureMethod": "automatic capture by instrument",
      "metricDescription": "This is the flow speed in a service",
      "metricName": "Flow speed",
      "unitOfMeasure": "bits per second",
      "value": {
        "id": "3",
        "name": "Flow speed",
        "valueType": "number",
        "value": 3000,
        "@type": "NumberCharacteristic"
      },
      "ruleViolation": [
        {
          "@type": "MeasureThresholdRuleViolation",
          "conformanceTargetUpper": "2500",
          "conformanceComparatorUpper": "greater than ",
          "description": "This speed is greater than the target upper",
          "name": "tooMuchTraffic",
          "numberOfAllowedCrossing": 0,
          "thresholdRuleSeverity": "1",
          "appliedConsequence": [
            {
              "@type": "AppliedConsequence",
              "appliedAction": "sendWarning",
              "description": "send a warning to the system",
              "name": "sendWarning",
              "repeatAction": false
            },
            {
              "@type": "AppliedConsequence",
              "appliedAction": "generateReport",
              "description": "generate a warning report",
              "name": "generateReport",
              "repeatAction": false
            }
          ]
        }
      ]
    }
  ],
  "tmfType": "ServiceTest",
  "tmfBaseType": "ServiceTest",
  "source": "Adapted from the example payload 'ServiceTest_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceTest/context.jsonld"
  ]
}
```

</details>

#### ServiceTest NGSI-LD normalized Example

Here is an example of a ServiceTest in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceTest:89757",
  "type": "ServiceTest",
  "tmfId": {
    "type": "Property",
    "value": "89757"
  },
  "name": {
    "type": "Property",
    "value": "fixed broadband service test"
  },
  "description": {
    "type": "Property",
    "value": "Speed Test for Fixed Broadband service"
  },
  "mode": {
    "type": "Property",
    "value": "PROACTIVE"
  },
  "startDateTime": {
    "type": "Property",
    "value": "2016-03-02T23:59:59.00Z"
  },
  "endDateTime": {
    "type": "Property",
    "value": "2016-03-02T23:59:59.30Z"
  },
  "state": {
    "type": "Property",
    "value": "completed"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2016-03-02T23:59:59.00Z",
      "endDateTime": "2016-04-02T23:59:59.00Z"
    }
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "testSupervisor",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "9866",
          "href": "https://mycsp.com:8080/tmf-api/partyManagement/v5/Individual/9866",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "relatedService": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Service:21"
  },
  "testSpecification": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ServiceTestSpecification:22"
  },
  "characteristic": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "@type": "BooleanCharacteristic",
        "name": "restart",
        "valueType": "boolean",
        "value": true
      }
    ]
  },
  "testMeasure": {
    "type": "Property",
    "value": [
      {
        "@type": "TestMeasure",
        "accuracy": 0.001,
        "captureDateTime": "2016-03-02T11:12:00.00Z",
        "testMeasureDefinitionId": "10",
        "captureMethod": "automatic capture by instrument",
        "metricDescription": "This is the flow speed in a service",
        "metricName": "Flow speed",
        "unitOfMeasure": "bits per second",
        "value": {
          "id": "3",
          "name": "Flow speed",
          "valueType": "number",
          "value": 3000,
          "@type": "NumberCharacteristic"
        },
        "ruleViolation": [
          {
            "@type": "MeasureThresholdRuleViolation",
            "conformanceTargetUpper": "2500",
            "conformanceComparatorUpper": "greater than ",
            "description": "This speed is greater than the target upper",
            "name": "tooMuchTraffic",
            "numberOfAllowedCrossing": 0,
            "thresholdRuleSeverity": "1",
            "appliedConsequence": [
              {
                "@type": "AppliedConsequence",
                "appliedAction": "sendWarning",
                "description": "send a warning to the system",
                "name": "sendWarning",
                "repeatAction": false
              },
              {
                "@type": "AppliedConsequence",
                "appliedAction": "generateReport",
                "description": "generate a warning report",
                "name": "generateReport",
                "repeatAction": false
              }
            ]
          }
        ]
      }
    ]
  },
  "tmfType": {
    "type": "Property",
    "value": "ServiceTest"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "ServiceTest"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'ServiceTest_retrieve_example_response' of the TMF653 Service Test Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ServiceTest/context.jsonld"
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
