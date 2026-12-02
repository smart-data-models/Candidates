<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: RelationshipStatement
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Statement. A claim about a person, entity or relationship, made at a particular point in time. This entity type carries the Statements whose recordType is 'relationship': Relationship Record Details (Information about the interests that an interested party (a person or entity) holds in the subject (an entity).) Beneficial Ownership Data Standard 0.4.0, https://standard.openownership.org/en/0.4.0/_static/relationship-record.json. The Statement fields and the recordDetails fields are attributes of the entity; names are kept verbatim except 'source' -&gt; 'bodsSource'.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `if[*]`
  - `isComponent[*]`
- `then[*]`
  - `componentRecords[*]`
- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:RelationshipStatement:&lt;recordId&gt;. One NGSI-LD entity per BODS record; each new Statement about the record updates it.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'RelationshipStatement'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `statementId[string]`: Statement Identifier. A persistent globally unique identifier for this Statement. Length MUST be 32 - 64 characters (inclusive). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/statementId](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/statementId)
- `statementDate[string]`: Statement Date. The date on which this statement was declared by the source, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6. Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/statementDate](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/statementDate)
- `annotations[array]`: Annotations. Annotations about this Statement or parts of this Statement. Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/annotations](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/annotations)
- `publicationDetails[object]`: Publication Details. Information concerning the publication of this Statement. Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/publicationDetails](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/publicationDetails)
  - `publicationDate[string]`: The date on which this statement was published, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6.
  - `bodsVersion[string]`: The version of the Beneficial Ownership Data Standard to which this Statement conforms, expressed as major.minor (e.g. 0.2 or 1.0). In a published BODS dataset, all Statements MUST have the same major version number.
  - `license[uri]`: A link to the license that applies to this Statement. The canonical URI of the license SHOULD be used. Publishers are encouraged to use a Public Domain Dedication or Open Definition Conformant (http://opendefinition.org/licenses/) license.
  - `publisher[object]`: Details of the organisation or person publishing a Statement.
- `bodsSource[object]`: Source. The source of information in this statement. Each statement SHOULD contain source information. BODS field 'source', renamed 'bodsSource' because 'source' is a Smart Data Models common property. Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/source](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/source)
  - `type[array]`: The types of the source, using the sourceType codelist. Include 'verified' in the array if the information in the Statement has undergone a verification process.
  - `description[string]`: Additional, free text information about the source of information.
  - `url[uri]`: The external URL from which this information was fetched, if relevant. Or, if relevant, a URL providing additional detail on how this information was sourced.
  - `retrievedAt[string]`: A timestamp indicating when this information was imported from an external system, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6.
  - `assertedBy[array]`: The people or organisations providing the information asserted in this Statement. This may include the declaring subject of a self-declaration, or the name of an agent making a declaration on their behalf. If this Statement has been verified, the array may include the name of the organisation providing verification.
- `declaration[string]`: Declaration Reference. An identifier or reference for a declaration within the publisher’s system. Where a Statement is a claim from a particular declaration (made at a point in time by a `source` about a `declarationSubject`) this field identifies the declaration. Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/declaration](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/declaration)
- `declarationSubject[uri]`: Declaration Subject. A `recordId` value for the subject of a beneficial ownership network (always an entity or person). Here it is the NGSI-LD id of the EntityStatement or PersonStatement record (built from its recordId). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/declarationSubject](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/declarationSubject)
- `recordId[string]`: Record Identifier. A unique identifier for the record (within the publisher's system) to which this Statement relates. (A record captures information about an entity, natural person or relationship within the beneficial ownership network of a particular declaration subject.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordId](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordId)
- `recordType[string]`: Record Type. The type of record (within the publisher's system) to which this Statement relates: entity, person, or relationship. Fixed to 'relationship' for this entity type. (BODS codelist recordType.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType)
- `recordStatus[string]`: Record Status. The lifecycle status of the record (within the publisher's system) to which this Statement relates, using the recordStatus codelist. (BODS codelist recordStatus.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus)
- `isComponent[boolean]`: Is component. Whether this relationship is a component of a wider indirect relationship. Where `isComponent` is 'true': (1) the `recordId` of this secondary Relationship Statement MUST be an element in the `componentRecords` array of that primary Relationship Statement, (2) this Relationship Statement MUST come before that primary Relationship Statement in a BODS package or stream, (3) the replacement of this Relationship Statement SHOULD be considered when replacing the primary Relationship Statement, and (4) the primary Relationship Statement MUST have an `isComponent` value of 'false'. Where `isComponent` is 'false', this Relationship Statement is the primary declaration of the relationship between the `subject` and the `interestedParty`. Model: [https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/isComponent](https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/isComponent)
- `componentRecords[array]`: Component Record IDs. The `recordId` values of all component records that provide detail about this relationship between the `subject` and the `interestedParty` (if it is indirect). If this relationship has components, its own `isComponent` value MUST be 'false'. Here each item is the NGSI-LD id of the component EntityStatement, PersonStatement or RelationshipStatement record (built from its recordId). Model: [https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/componentRecords](https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/componentRecords)
- `subject[*]`: Subject. The `recordId` for the subject of the relationship, or a reason why the subject cannot be specified. The subject MUST be an entity. Here a known party is the NGSI-LD id of the EntityStatement record (built from its recordId); otherwise the value is the BODS Unspecified Record object, as in the source. Model: [https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/subject](https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/subject)
- `interestedParty[*]`: Interested Party. The `recordId` for the interested party in the relationship, or an Unspecified Record object with a reason for why this information has not been disclosed. The interested party MAY be an entity or a person. An Unspecified Record SHOULD only be used where no information at all is known about interested parties beyond this point of the beneficial ownership network. If the interested party is known to be an entity or person but their particular identity is unavailable, a `recordId` for them SHOULD be provided here (and the their `recordDetails.[person|entity]Type` should indicate that they are anonymous or unknown). Here a known party is the NGSI-LD id of the EntityStatement or PersonStatement record (built from its recordId); otherwise the value is the BODS Unspecified Record object, as in the source. Model: [https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/interestedParty](https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/interestedParty)
- `interests[array]`: Interests. A description of the interests held by the interested party in the subject. Model: [https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/interests](https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/interests)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `declarationSubject`
- `id`
- `interestedParty`
- `isComponent`
- `recordId`
- `recordType`
- `statementDate`
- `statementId`
- `subject`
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
RelationshipStatement:
  properties:
    if:
      properties:
        isComponent:
          const: true
    then:
      properties:
        componentRecords:
          const: []
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:RelationshipStatement:<recordId>. One NGSI-LD entity per BODS record; each new Statement about the record updates it.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - RelationshipStatement
      description: NGSI-LD Entity type. It must be equal to 'RelationshipStatement'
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
    statementId:
      description: Statement Identifier. A persistent globally unique identifier for this Statement. Length MUST be 32 - 64 characters (inclusive).
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/statementId
      type: string
      minLength: 32
      maxLength: 64
    statementDate:
      description: Statement Date. The date on which this statement was declared by the source, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/statementDate
      type: string
      anyOf:
      - format: date
      - format: date-time
    annotations:
      description: Annotations. Annotations about this Statement or parts of this Statement
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/annotations
      type: array
      items:
        title: Annotation
        description: Additional information about the data contained in this Statement. Annotations can apply to a whole statement, an object or a single field. Custom properties can be included within the Annotation object to provide structured data where required.
        type: object
        properties:
          statementPointerTarget:
            title: Statement Fragment Pointer
            description: An RFC6901 JSON Pointer (https://tools.ietf.org/html/rfc6901) describing the target fragment of the statement that this Annotation applies to, starting from the root of the Statement. An empty string () indicates that the Annotation applies to the whole Statement.
            type: string
          creationDate:
            title: Creation Date
            description: The date on which this Annotation was created, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6.
            type: string
            anyOf:
            - format: date
            - format: date-time
          createdBy:
            title: Created By
            description: The person, organisation or agent that created this Annotation.
            type: object
            properties:
              name:
                title: Name
                description: The name of the person, organisation or agent that created this Annotation.
                type: string
              uri:
                title: URI
                description: An optional URI to identify the person, organisation or agent that created this Annotation.
                type: string
                format: uri
          motivation:
            title: Motivation
            description: The reason for this Annotation, using the annotationMotivation codelist. (BODS codelist annotationMotivation.csv.)
            type: string
            enum:
            - commenting
            - correcting
            - identifying
            - linking
            - transformation
          description:
            title: Description
            description: A free text description providing extra information about part of this Statement.
            type: string
          transformedContent:
            type: string
            title: Transformed Content
            description: A representation of the Annotation target after the transformation in the `description` field has been applied. This field MUST only be used when the `motivation` is 'transformation'.
          url:
            title: URL
            description: A linked resource that annotates, provides context for or enhances this Statement. The content of the resource, or the relationship to the statement, MAY be described in the `description` field. This field is REQUIRED if the value of `motivation` is 'linking'.
            type: string
            format: uri
        allOf:
        - if:
            properties:
              motivation:
                const: linking
          then:
            required:
            - statementPointerTarget
            - motivation
            - url
          else:
            required:
            - statementPointerTarget
            - motivation
        - if:
            not:
              properties:
                motivation:
                  const: transformation
          then:
            properties:
              transformedContent:
                const: ''
    publicationDetails:
      description: Publication Details. Information concerning the publication of this Statement.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/publicationDetails
      type: object
      properties:
        publicationDate:
          title: Publication date
          description: The date on which this statement was published, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6.
          type: string
          anyOf:
          - format: date
          - format: date-time
        bodsVersion:
          title: BODS Version
          description: The version of the Beneficial Ownership Data Standard to which this Statement conforms, expressed as major.minor (e.g. 0.2 or 1.0). In a published BODS dataset, all Statements MUST have the same major version number.
          type: string
          pattern: ^(\d+\.)(\d+)$
        license:
          title: License URL
          description: A link to the license that applies to this Statement. The canonical URI of the license SHOULD be used. Publishers are encouraged to use a Public Domain Dedication or Open Definition Conformant (http://opendefinition.org/licenses/) license.
          type: string
          format: uri
        publisher:
          type: object
          title: Publisher
          description: Details of the organisation or person publishing a Statement.
          properties:
            name:
              title: Name
              description: The name of the publisher.
              type: string
            url:
              title: URL
              description: The URL where details of the full dataset, or of the publisher, can be found.
              type: string
              format: uri
          anyOf:
          - required:
            - name
          - required:
            - url
      required:
      - publicationDate
      - bodsVersion
      - publisher
    bodsSource:
      title: Source
      description: Source. The source of information in this statement. Each statement SHOULD contain source information. BODS field 'source', renamed 'bodsSource' because 'source' is a Smart Data Models common property.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/source
      type: object
      properties:
        type:
          title: Source Type
          description: The types of the source, using the sourceType codelist. Include 'verified' in the array if the information in the Statement has undergone a verification process.
          type: array
          items:
            type: string
            enum:
            - selfDeclaration
            - officialRegister
            - thirdParty
            - primaryResearch
            - verified
            description: ' (BODS codelist sourceType.csv.)'
        description:
          title: Description
          description: Additional, free text information about the source of information.
          type: string
        url:
          title: Source URL
          description: The external URL from which this information was fetched, if relevant. Or, if relevant, a URL providing additional detail on how this information was sourced.
          type: string
          format: uri
        retrievedAt:
          title: Retrieved At
          description: A timestamp indicating when this information was imported from an external system, in full-date (YYYY-MM-DD) or date-time (e.g. YYYY-MM-DDTHH:MM:SSZ) format. See the IETF RFC3339 standard, section 5.6.
          type: string
          anyOf:
          - format: date
          - format: date-time
        assertedBy:
          title: Asserted By
          description: The people or organisations providing the information asserted in this Statement. This may include the declaring subject of a self-declaration, or the name of an agent making a declaration on their behalf. If this Statement has been verified, the array may include the name of the organisation providing verification.
          type: array
          items:
            type: object
            properties:
              name:
                title: Name
                description: The name of the agent making the assertion
                type: string
              uri:
                title: URI
                description: An optional URI to identify the agent making the assertion
                type: string
                format: uri
    declaration:
      description: Declaration Reference. An identifier or reference for a declaration within the publisher’s system. Where a Statement is a claim from a particular declaration (made at a point in time by a `source` about a `declarationSubject`) this field identifies the declaration.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/declaration
      type: string
    declarationSubject:
      type: string
      format: uri
      description: Declaration Subject. A `recordId` value for the subject of a beneficial ownership network (always an entity or person). Here it is the NGSI-LD id of the EntityStatement or PersonStatement record (built from its recordId).
      x-ngsi:
        type: Relationship
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/declarationSubject
    recordId:
      description: Record Identifier. A unique identifier for the record (within the publisher's system) to which this Statement relates. (A record captures information about an entity, natural person or relationship within the beneficial ownership network of a particular declaration subject.)
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordId
      type: string
    recordType:
      type: string
      enum:
      - relationship
      description: 'Record Type. The type of record (within the publisher''s system) to which this Statement relates: entity, person, or relationship. Fixed to ''relationship'' for this entity type. (BODS codelist recordType.csv.)'
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType
    recordStatus:
      description: Record Status. The lifecycle status of the record (within the publisher's system) to which this Statement relates, using the recordStatus codelist. (BODS codelist recordStatus.csv.)
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus
      type: string
      enum:
      - new
      - updated
      - closed
    isComponent:
      description: 'Is component. Whether this relationship is a component of a wider indirect relationship. Where `isComponent` is ''true'': (1) the `recordId` of this secondary Relationship Statement MUST be an element in the `componentRecords` array of that primary Relationship Statement, (2) this Relationship Statement MUST come before that primary Relationship Statement in a BODS package or stream, (3) the replacement of this Relationship Statement SHOULD be considered when replacing the primary Relationship Statement, and (4) the primary Relationship Statement MUST have an `isComponent` value of ''false''. Where `isComponent` is ''false'', this Relationship Statement is the primary declaration of the relationship between the `subject` and the `interestedParty`.'
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/isComponent
      type: boolean
    componentRecords:
      type: array
      items:
        type: string
        format: uri
      description: Component Record IDs. The `recordId` values of all component records that provide detail about this relationship between the `subject` and the `interestedParty` (if it is indirect). If this relationship has components, its own `isComponent` value MUST be 'false'. Here each item is the NGSI-LD id of the component EntityStatement, PersonStatement or RelationshipStatement record (built from its recordId).
      x-ngsi:
        type: Relationship
        model: https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/componentRecords
    subject:
      description: Subject. The `recordId` for the subject of the relationship, or a reason why the subject cannot be specified. The subject MUST be an entity. Here a known party is the NGSI-LD id of the EntityStatement record (built from its recordId); otherwise the value is the BODS Unspecified Record object, as in the source.
      x-ngsi:
        type: Relationship
        model: https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/subject
      oneOf:
      - type: string
        format: uri
      - reason:
          title: Reason
          description: The reason that a person or entity cannot be specified, using the unspecifiedReason codelist. (BODS codelist unspecifiedReason.csv.)
          type: string
          enum:
          - noBeneficialOwners
          - subjectUnableToConfirmOrIdentifyBeneficialOwner
          - interestedPartyHasNotProvidedInformation
          - subjectExemptFromDisclosure
          - interestedPartyExemptFromDisclosure
          - unknown
          - informationUnknownToPublisher
        description:
          title: Description
          description: Additional information about the absence of details for a person or entity. This field may be used to provide set phrases from a source system, or a free text explanation.
          type: string
    interestedParty:
      description: Interested Party. The `recordId` for the interested party in the relationship, or an Unspecified Record object with a reason for why this information has not been disclosed. The interested party MAY be an entity or a person. An Unspecified Record SHOULD only be used where no information at all is known about interested parties beyond this point of the beneficial ownership network. If the interested party is known to be an entity or person but their particular identity is unavailable, a `recordId` for them SHOULD be provided here (and the their `recordDetails.[person|entity]Type` should indicate that they are anonymous or unknown). Here a known party is the NGSI-LD id of the EntityStatement or PersonStatement record (built from its recordId); otherwise the value is the BODS Unspecified Record object, as in the source.
      x-ngsi:
        type: Relationship
        model: https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/interestedParty
      oneOf:
      - type: string
        format: uri
      - reason:
          title: Reason
          description: The reason that a person or entity cannot be specified, using the unspecifiedReason codelist. (BODS codelist unspecifiedReason.csv.)
          type: string
          enum:
          - noBeneficialOwners
          - subjectUnableToConfirmOrIdentifyBeneficialOwner
          - interestedPartyHasNotProvidedInformation
          - subjectExemptFromDisclosure
          - interestedPartyExemptFromDisclosure
          - unknown
          - informationUnknownToPublisher
        description:
          title: Description
          description: Additional information about the absence of details for a person or entity. This field may be used to provide set phrases from a source system, or a free text explanation.
          type: string
    interests:
      description: Interests. A description of the interests held by the interested party in the subject.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/relationship-record.json#/properties/interests
      type: array
      items:
        title: Interest
        description: A description of an interest held by an interestedParty in the subject.
        type: object
        properties:
          type:
            title: Type of Interest
            description: The nature of the interest, using the interestType codelist. (BODS codelist interestType.csv.)
            type: string
            enum:
            - shareholding
            - votingRights
            - appointmentOfBoard
            - otherInfluenceOrControl
            - seniorManagingOfficial
            - settlor
            - trustee
            - protector
            - beneficiaryOfLegalArrangement
            - rightsToSurplusAssetsOnDissolution
            - rightsToProfitOrIncome
            - rightsGrantedByContract
            - conditionalRightsGrantedByContract
            - controlViaCompanyRulesOrArticles
            - controlByLegalFramework
            - boardMember
            - boardChair
            - unknownInterest
            - unpublishedInterest
            - enjoymentAndUseOfAssets
            - rightToProfitOrIncomeFromAssets
            - nominee
            - nominator
          directOrIndirect:
            title: Direct or Indirect
            description: How directly the interest is exercised by the interested party. The value MUST be 'indirect' if intermediate entities or agents are known to exist, and MUST be 'direct' if such intermediaries are known not to exist. Otherwise the value MUST be 'unknown'. (BODS codelist directOrIndirect.csv.)
            type: string
            enum:
            - direct
            - indirect
            - unknown
          beneficialOwnershipOrControl:
            title: Beneficial Ownership or Control
            description: Whether this interest (alone or with others) means the interested party is a beneficial owner of the subject. If 'true' the interested party MUST be a natural person. The definition of 'beneficial owner' in operation SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
            type: boolean
          details:
            title: Details
            description: The local name given to this kind of interest, or further information (semi-structured or unstructured) to clarify the nature of the interest.
            type: string
          share:
            title: Percentage Share
            description: The proportion of this type of interest held by the interested party, where an interest is countable. Provide the `exact` percentage if known. Otherwise, `minimum` (or `exclusiveMinimum`) and `maximum` (or `exclusiveMaximum`) can be used to record the range into which the proportion falls. (The `minimum` and `maximum` values are inclusive.)
            type: object
            properties:
              exact:
                title: Exact percentage
                description: The exact share of this interest held (if available).
                type: number
                maximum: 100
                minimum: 0
              maximum:
                title: Maximum Percentage
                description: The inclusive upper bound of the share of this interest.
                type: number
                maximum: 100
                minimum: 0
              minimum:
                title: Minimum Percentage
                description: The inclusive lower bound of the share of this interest.
                type: number
                maximum: 100
                minimum: 0
              exclusiveMinimum:
                title: Exclusive Minimum percentage
                description: The exclusive lower bound of the share of this interest.
                type: number
                maximum: 100
                minimum: 0
              exclusiveMaximum:
                title: Exclusive Maximum Percentage
                description: The exclusive upper bound of the share of this interest.
                type: number
                maximum: 100
                minimum: 0
          startDate:
            title: Start Date
            description: The date from which this interest was active. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are unknown, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
            type: string
            format: date
          endDate:
            title: End Date
            description: The date from which this interest ceased to exist. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are unknown, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
            type: string
            format: date
  type: object
  description: 'Statement. A claim about a person, entity or relationship, made at a particular point in time. This entity type carries the Statements whose recordType is ''relationship'': Relationship Record Details (Information about the interests that an interested party (a person or entity) holds in the subject (an entity).) Beneficial Ownership Data Standard 0.4.0, https://standard.openownership.org/en/0.4.0/_static/relationship-record.json. The Statement fields and the recordDetails fields are attributes of the entity; names are kept verbatim except ''source'' -> ''bodsSource''.'
  required:
  - id
  - type
  - statementId
  - declarationSubject
  - recordId
  - recordType
  - statementDate
  - isComponent
  - subject
  - interestedParty
  x-version: 0.0.1
  x-model-tags: BODS,BeneficialOwnership,OpenOwnership
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/RelationshipStatement/schema.json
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

#### RelationshipStatement NGSI-v2 key-values Example

Here is an example of a RelationshipStatement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipStatement:93b53022ae6a",
  "type": "RelationshipStatement",
  "statementId": "fbfd0547-d0c6-4a00-b559-5c5e91c34f5c",
  "statementDate": "2020-03-04",
  "publicationDetails": {
    "publicationDate": "2020-03-04",
    "bodsVersion": "0.4",
    "publisher": {
      "name": "Profitech Ltd"
    }
  },
  "declarationSubject": "urn:ngsi-ld:EntityStatement:c359f58d2977",
  "recordId": "93b53022ae6a",
  "recordType": "relationship",
  "recordStatus": "new",
  "isComponent": false,
  "subject": "urn:ngsi-ld:EntityStatement:c359f58d2977",
  "interestedParty": "urn:ngsi-ld:PersonStatement:10478c6cf6de",
  "interests": [
    {
      "type": "shareholding",
      "beneficialOwnershipOrControl": true,
      "directOrIndirect": "direct",
      "startDate": "2016-04-06",
      "share": {
        "exact": 100
      }
    }
  ],
  "source": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual. The subject (Profitech Ltd, fictional) is the entity record c359f58d2977 of that package."
}
```

</details>

#### RelationshipStatement NGSI-v2 normalized Example

Here is an example of a RelationshipStatement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipStatement:93b53022ae6a",
  "type": "RelationshipStatement",
  "statementId": {
    "type": "Text",
    "value": "fbfd0547-d0c6-4a00-b559-5c5e91c34f5c"
  },
  "statementDate": {
    "type": "Text",
    "value": "2020-03-04"
  },
  "publicationDetails": {
    "type": "StructuredValue",
    "value": {
      "publicationDate": "2020-03-04",
      "bodsVersion": "0.4",
      "publisher": {
        "name": "Profitech Ltd"
      }
    }
  },
  "declarationSubject": {
    "type": "URL",
    "value": "urn:ngsi-ld:EntityStatement:c359f58d2977"
  },
  "recordId": {
    "type": "Text",
    "value": "93b53022ae6a"
  },
  "recordType": {
    "type": "Text",
    "value": "relationship"
  },
  "recordStatus": {
    "type": "Text",
    "value": "new"
  },
  "isComponent": {
    "type": "Boolean",
    "value": false
  },
  "subject": {
    "type": "URL",
    "value": "urn:ngsi-ld:EntityStatement:c359f58d2977"
  },
  "interestedParty": {
    "type": "URL",
    "value": "urn:ngsi-ld:PersonStatement:10478c6cf6de"
  },
  "interests": {
    "type": "StructuredValue",
    "value": [
      {
        "type": "shareholding",
        "beneficialOwnershipOrControl": true,
        "directOrIndirect": "direct",
        "startDate": "2016-04-06",
        "share": {
          "exact": 100
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual. The subject (Profitech Ltd, fictional) is the entity record c359f58d2977 of that package."
  }
}
```

</details>

#### RelationshipStatement NGSI-LD key-values Example

Here is an example of a RelationshipStatement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipStatement:93b53022ae6a",
  "type": "RelationshipStatement",
  "statementId": "fbfd0547-d0c6-4a00-b559-5c5e91c34f5c",
  "statementDate": "2020-03-04",
  "publicationDetails": {
    "publicationDate": "2020-03-04",
    "bodsVersion": "0.4",
    "publisher": {
      "name": "Profitech Ltd"
    }
  },
  "declarationSubject": "urn:ngsi-ld:EntityStatement:c359f58d2977",
  "recordId": "93b53022ae6a",
  "recordType": "relationship",
  "recordStatus": "new",
  "isComponent": false,
  "subject": "urn:ngsi-ld:EntityStatement:c359f58d2977",
  "interestedParty": "urn:ngsi-ld:PersonStatement:10478c6cf6de",
  "interests": [
    {
      "type": "shareholding",
      "beneficialOwnershipOrControl": true,
      "directOrIndirect": "direct",
      "startDate": "2016-04-06",
      "share": {
        "exact": 100
      }
    }
  ],
  "source": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual. The subject (Profitech Ltd, fictional) is the entity record c359f58d2977 of that package.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/RelationshipStatement/context.jsonld"
  ]
}
```

</details>

#### RelationshipStatement NGSI-LD normalized Example

Here is an example of a RelationshipStatement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RelationshipStatement:93b53022ae6a",
  "type": "RelationshipStatement",
  "statementId": {
    "type": "Property",
    "value": "fbfd0547-d0c6-4a00-b559-5c5e91c34f5c"
  },
  "statementDate": {
    "type": "Property",
    "value": "2020-03-04"
  },
  "publicationDetails": {
    "type": "Property",
    "value": {
      "publicationDate": "2020-03-04",
      "bodsVersion": "0.4",
      "publisher": {
        "name": "Profitech Ltd"
      }
    }
  },
  "declarationSubject": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EntityStatement:c359f58d2977"
  },
  "recordId": {
    "type": "Property",
    "value": "93b53022ae6a"
  },
  "recordType": {
    "type": "Property",
    "value": "relationship"
  },
  "recordStatus": {
    "type": "Property",
    "value": "new"
  },
  "isComponent": {
    "type": "Property",
    "value": false
  },
  "subject": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EntityStatement:c359f58d2977"
  },
  "interestedParty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PersonStatement:10478c6cf6de"
  },
  "interests": {
    "type": "Property",
    "value": [
      {
        "type": "shareholding",
        "beneficialOwnershipOrControl": true,
        "directOrIndirect": "direct",
        "startDate": "2016-04-06",
        "share": {
          "exact": 100
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual. The subject (Profitech Ltd, fictional) is the entity record c359f58d2977 of that package."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/RelationshipStatement/context.jsonld"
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
