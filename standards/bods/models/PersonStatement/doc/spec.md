<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PersonStatement
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Statement. A claim about a person, entity or relationship, made at a particular point in time. This entity type carries the Statements whose recordType is 'person': Person Record Details (Information about a natural person.) Beneficial Ownership Data Standard 0.4.0, https://standard.openownership.org/en/0.4.0/_static/person-record.json. The Statement fields and the recordDetails fields are attributes of the entity; names are kept verbatim except 'source' -&gt; 'bodsSource'.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:PersonStatement:&lt;recordId&gt;. One NGSI-LD entity per BODS record; each new Statement about the record updates it.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PersonStatement'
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
- `recordType[string]`: Record Type. The type of record (within the publisher's system) to which this Statement relates: entity, person, or relationship. Fixed to 'person' for this entity type. (BODS codelist recordType.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType)
- `recordStatus[string]`: Record Status. The lifecycle status of the record (within the publisher's system) to which this Statement relates, using the recordStatus codelist. (BODS codelist recordStatus.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus)
- `isComponent[boolean]`: Is component. Whether this person is a component of an indirect relationship. Where `isComponent` is 'true': (1) the `recordId` of this person MUST be an element in the `componentRecords` array of that primary Relationship Statement, (2) this Person Statement MUST come before that primary Relationship Statement in a BODS package or stream, (3) the replacement of this Person Statement SHOULD be considered when replacing the primary Relationship Statement. The primary Relationship Statement MUST have a `isComponent` value of 'false'. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/isComponent](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/isComponent)
- `personType[string]`: Person Type. The status of this person, using the personType codelist. Where a person has the type 'anonymousPerson' or 'unknownPerson' a reason for the absence of information SHOULD be provided in 'unspecifiedPersonDetails' (BODS codelist personType.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/personType](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/personType)
- `unspecifiedPersonDetails[object]`: An explanation of why a person is anonymous or unknown. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/unspecifiedPersonDetails](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/unspecifiedPersonDetails)
  - `reason[string]`: The reason that a person or entity cannot be specified, using the unspecifiedReason codelist. (BODS codelist unspecifiedReason.csv.)
  - `description[string]`: Additional information about the absence of details for a person or entity. This field may be used to provide set phrases from a source system, or a free text explanation.
- `names[array]`: Names. One or more known names for this person. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/names](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/names)
- `identifiers[array]`: Identifiers. One or more official identifiers for this person. Where available, official registration numbers should be provided. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/identifiers](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/identifiers)
- `nationalities[array]`: Nationality. The nationalities held by this person. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/nationalities](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/nationalities)
- `placeOfBirth[object]`: Place of Birth. The place where this person was born. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/placeOfBirth](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/placeOfBirth)
  - `type[*]`
- `birthDate[string]`: Date of Birth. The date of birth for this person, in YYYY, YYYY-MM, or YYYY-MM-DD format. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/birthDate](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/birthDate)
- `deathDate[string]`: Death Date. The date of death for this person, in YYYY, YYYY-MM, or YYYY-MM-DD format. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/deathDate](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/deathDate)
- `taxResidencies[array]`: Tax Residency. The tax residencies held by this person, as an array of Country objects. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/taxResidencies](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/taxResidencies)
- `addresses[array]`: Addresses. One or more addresses for this person. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/addresses](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/addresses)
- `politicalExposure[object]`: Political Exposure. Information about whether, and how, the person described by this statement is politically exposed. Use this property only if politically exposed person (PEP) declarations are expected as part of beneficial ownership declarations. Model: [https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/politicalExposure](https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/politicalExposure)
  - `status[string]`: This value is 'isPep' or 'isNotPep' according to whether the person described by this statement has the status of politically exposed person (PEP). An 'unknown' value means a PEP status declaration is expected but missing; the reason for the missing data SHOULD be supplied in the `details` array.
  - `details[array]`: One or more descriptions of this person's Politically Exposed Person (PEP) status.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `declarationSubject`
- `id`
- `isComponent`
- `personType`
- `recordId`
- `recordType`
- `statementDate`
- `statementId`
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
PersonStatement:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:PersonStatement:<recordId>. One NGSI-LD entity per BODS record; each new Statement about the record updates it.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PersonStatement
      description: NGSI-LD Entity type. It must be equal to 'PersonStatement'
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
      - person
      description: 'Record Type. The type of record (within the publisher''s system) to which this Statement relates: entity, person, or relationship. Fixed to ''person'' for this entity type. (BODS codelist recordType.csv.)'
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
      description: 'Is component. Whether this person is a component of an indirect relationship. Where `isComponent` is ''true'': (1) the `recordId` of this person MUST be an element in the `componentRecords` array of that primary Relationship Statement, (2) this Person Statement MUST come before that primary Relationship Statement in a BODS package or stream, (3) the replacement of this Person Statement SHOULD be considered when replacing the primary Relationship Statement. The primary Relationship Statement MUST have a `isComponent` value of ''false''.'
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/isComponent
      type: boolean
    personType:
      description: Person Type. The status of this person, using the personType codelist. Where a person has the type 'anonymousPerson' or 'unknownPerson' a reason for the absence of information SHOULD be provided in 'unspecifiedPersonDetails' (BODS codelist personType.csv.)
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/personType
      type: string
      enum:
      - anonymousPerson
      - unknownPerson
      - knownPerson
    unspecifiedPersonDetails:
      title: Unspecified or unknown person or entity
      description: An explanation of why a person is anonymous or unknown.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/unspecifiedPersonDetails
      type: object
      properties:
        reason:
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
      required:
      - reason
    names:
      description: Names. One or more known names for this person.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/names
      type: array
      items:
        title: Name
        description: A name by which this person is known. A name MUST be provided in `fullName`, and MAY be broken down in the `familyName`, `givenName` and `patronymicName` fields, based on the EC ISA Core Person Vocabulary (https://joinup.ec.europa.eu/solution/e-government-core-vocabularies) definitions.
        type: object
        required:
        - fullName
        properties:
          type:
            title: Type
            description: The status of this name for the person, using the nameType codelist. (BODS codelist nameType.csv.)
            type: string
            enum:
            - legal
            - translation
            - transliteration
            - former
            - alternative
            - birth
          fullName:
            title: Full Name
            description: The complete name of the person.
            type: string
          familyName:
            title: Family Name
            description: Part of the person's `fullName` which is shared by family members. The value may include prefixes or suffixes, e.g. 'de Boer', 'van de Putte', 'von und zu Orlow'. The value may be a multiple-part family name, such as are commonly found in Hispanic countries. For example, Miguel de Cervantes Saavedra's Family Name would be recorded as 'de Cervantes Saavedra.'
            type: string
          givenName:
            title: Given Names
            description: The part of the person's `fullName` that identifies the person within their family. These are given to a person by their parents at birth or may be legally recognised as 'given names' through a formal process. For example, the given name for Johann Sebastian Bach is 'Johann Sebastian'.
            type: string
          patronymicName:
            title: Patronymic Name
            description: Part of the person's `fullName` which is inherited from their father, as is common in countries such as Iceland, Ethiopia and Russia. For example, the 'Sergeyevich' in 'Mikhail Sergeyevich Gorbachev'.
            type: string
    identifiers:
      description: Identifiers. One or more official identifiers for this person. Where available, official registration numbers should be provided.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/identifiers
      type: array
      items:
        title: Identifier
        description: An identifier that has been assigned to a person or entity. `scheme` or `schemeName` (or both) MUST be included in an Identifier object.
        type: object
        properties:
          id:
            title: ID
            description: The identifier for a person or entity, as issued by the scheme.
            type: string
          scheme:
            title: Scheme Code
            description: For entities, a code from org-id.guide (https://www.org-id.guide) for an identifier-issuing authority (e.g. 'GB-COH'). For natural persons, a value with the pattern {JURISDICTION}-{TYPE} where JURISDICTION is an ISO 3166-1 3-digit country code and TYPE is one of PASSPORT, TAXID or IDCARD.
            type: string
          schemeName:
            title: Scheme Name
            description: The name of the identifier-issuing authority.
            type: string
          uri:
            title: URI
            description: A canonical URI (https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) for the identifier and associated details of the person or entity, if one exists.
            type: string
            format: uri
        anyOf:
        - required:
          - scheme
        - required:
          - schemeName
        - required:
          - scheme
          - schemeName
    nationalities:
      description: Nationality. The nationalities held by this person.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/nationalities
      type: array
      items:
        title: Country
        description: A country MUST have a name. A country SHOULD have a 2-letter country code (ISO 3166-1)
        type: object
        properties:
          name:
            title: Name
            description: The name of the country
            type: string
          code:
            title: Country Code
            description: The 2-letter country code (ISO 3166-1) for this country.
            type: string
            maxLength: 2
            minLength: 2
        required:
        - name
    placeOfBirth:
      title: Address
      description: Place of Birth. The place where this person was born.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/placeOfBirth
      type: object
      properties:
        type:
          enum:
          - placeOfBirth
    birthDate:
      description: Date of Birth. The date of birth for this person, in YYYY, YYYY-MM, or YYYY-MM-DD format.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/birthDate
      type: string
      anyOf:
      - pattern: ^(\d{4})(-(1[0-2]|0[1-9]))?$
      - format: date
    deathDate:
      description: Death Date. The date of death for this person, in YYYY, YYYY-MM, or YYYY-MM-DD format.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/deathDate
      type: string
      anyOf:
      - pattern: ^(\d{4})(-(1[0-2]|0[1-9]))?$
      - format: date
    taxResidencies:
      description: Tax Residency. The tax residencies held by this person, as an array of Country objects.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/taxResidencies
      type: array
      items:
        title: Country
        description: A country MUST have a name. A country SHOULD have a 2-letter country code (ISO 3166-1)
        type: object
        properties:
          name:
            title: Name
            description: The name of the country
            type: string
          code:
            title: Country Code
            description: The 2-letter country code (ISO 3166-1) for this country.
            type: string
            maxLength: 2
            minLength: 2
        required:
        - name
    addresses:
      description: Addresses. One or more addresses for this person.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/addresses
      type: array
      items:
        title: Address
        description: Semi-structured address details, suitable for processing using address-parsing algorithms. Where postal codes and country information are isolated fields in source systems, this information SHOULD be published in the dedicated fields and SHOULD NOT be published in the `address` field.
        type: object
        properties:
          type:
            enum:
            - residence
            - service
            - alternative
    politicalExposure:
      type: object
      description: Political Exposure. Information about whether, and how, the person described by this statement is politically exposed. Use this property only if politically exposed person (PEP) declarations are expected as part of beneficial ownership declarations.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/person-record.json#/properties/politicalExposure
      required:
      - status
      properties:
        status:
          type: string
          title: Politically Exposed Person (PEP) Status
          description: This value is 'isPep' or 'isNotPep' according to whether the person described by this statement has the status of politically exposed person (PEP). An 'unknown' value means a PEP status declaration is expected but missing; the reason for the missing data SHOULD be supplied in the `details` array.
          enum:
          - isPep
          - isNotPep
          - unknown
        details:
          type: array
          title: Politically Exposed Person (PEP) Details
          description: One or more descriptions of this person's Politically Exposed Person (PEP) status.
          items:
            title: PEP Status Details
            description: Information about a person's political involvement.
            type: object
            properties:
              reason:
                title: Reason
                description: The reason for this person being declared a politically-exposed person.
                type: string
              missingInfoReason:
                title: Missing Information Reasons
                description: An explanation of why the PEP status for the person is not provided (i.e. `politicalExposure.status` is 'unknown'). This may be a standard descriptive phrase from the source system, or a free text justification. Where this field is present it should be the only field except for `source`.
                type: string
              jurisdiction:
                title: Jurisdiction
                description: The jurisdiction where this person is a PEP.
                type: object
                properties:
                  name:
                    title: Name
                    description: The name of the jurisdiction
                    type: string
                  code:
                    title: Country or Subdivision Code
                    description: The 2-letter country code (ISO 3166-1) or the subdivision code (ISO 3166-2) for the jurisdiction.
                    type: string
                    maxLength: 6
                    minLength: 2
                required:
                - name
              startDate:
                title: State Date
                description: The date from which this person had the status of a Politically-exposed Person (PEP). The date MUST be given in YYYY-MM-DD format. Where a precise month or date are unknown, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
                type: string
                format: date
              endDate:
                title: End Date
                description: The date from which this person no longer had the status of a Politically-exposed Person (PEP). The date MUST be given in YYYY-MM-DD format. Where a precise month or date are unknown, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
                type: string
                format: date
              source:
                title: Source
                description: The source of this PEP information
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
  type: object
  description: 'Statement. A claim about a person, entity or relationship, made at a particular point in time. This entity type carries the Statements whose recordType is ''person'': Person Record Details (Information about a natural person.) Beneficial Ownership Data Standard 0.4.0, https://standard.openownership.org/en/0.4.0/_static/person-record.json. The Statement fields and the recordDetails fields are attributes of the entity; names are kept verbatim except ''source'' -> ''bodsSource''.'
  required:
  - id
  - type
  - statementId
  - declarationSubject
  - recordId
  - recordType
  - statementDate
  - personType
  - isComponent
  x-version: 0.0.1
  x-model-tags: BODS,BeneficialOwnership,OpenOwnership
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/PersonStatement/schema.json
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

#### PersonStatement NGSI-v2 key-values Example

Here is an example of a PersonStatement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PersonStatement:10478c6cf6de",
  "type": "PersonStatement",
  "statementId": "019a93f1-e470-42e9-957b-03559861b2e2",
  "statementDate": "2020-03-04",
  "publicationDetails": {
    "publicationDate": "2020-03-04",
    "bodsVersion": "0.4",
    "publisher": {
      "name": "Profitech Ltd"
    }
  },
  "declarationSubject": "urn:ngsi-ld:EntityStatement:c359f58d2977",
  "recordId": "10478c6cf6de",
  "recordType": "person",
  "recordStatus": "new",
  "isComponent": false,
  "personType": "knownPerson",
  "names": [
    {
      "type": "legal",
      "fullName": "Jennifer Hewitson-Smith",
      "givenName": "Jennifer",
      "familyName": "Hewitson-Smith"
    },
    {
      "type": "alternative",
      "fullName": "Jenny Hewitson-Smith"
    }
  ],
  "nationalities": [
    {
      "code": "GB",
      "name": "United Kingdom of Great Britain and Northern Ireland (the)"
    }
  ],
  "birthDate": "1978-07",
  "addresses": [
    {
      "type": "service",
      "address": "76 York Road Bournemouth",
      "postCode": "BH81 3LO",
      "country": {
        "name": "United Kingdom",
        "code": "GB"
      }
    }
  ],
  "source": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual."
}
```

</details>

#### PersonStatement NGSI-v2 normalized Example

Here is an example of a PersonStatement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PersonStatement:10478c6cf6de",
  "type": "PersonStatement",
  "statementId": {
    "type": "Text",
    "value": "019a93f1-e470-42e9-957b-03559861b2e2"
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
    "value": "10478c6cf6de"
  },
  "recordType": {
    "type": "Text",
    "value": "person"
  },
  "recordStatus": {
    "type": "Text",
    "value": "new"
  },
  "isComponent": {
    "type": "Boolean",
    "value": false
  },
  "personType": {
    "type": "Text",
    "value": "knownPerson"
  },
  "names": {
    "type": "StructuredValue",
    "value": [
      {
        "type": "legal",
        "fullName": "Jennifer Hewitson-Smith",
        "givenName": "Jennifer",
        "familyName": "Hewitson-Smith"
      },
      {
        "type": "alternative",
        "fullName": "Jenny Hewitson-Smith"
      }
    ]
  },
  "nationalities": {
    "type": "StructuredValue",
    "value": [
      {
        "code": "GB",
        "name": "United Kingdom of Great Britain and Northern Ireland (the)"
      }
    ]
  },
  "birthDate": {
    "type": "Text",
    "value": "1978-07"
  },
  "addresses": {
    "type": "StructuredValue",
    "value": [
      {
        "type": "service",
        "address": "76 York Road Bournemouth",
        "postCode": "BH81 3LO",
        "country": {
          "name": "United Kingdom",
          "code": "GB"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual."
  }
}
```

</details>

#### PersonStatement NGSI-LD key-values Example

Here is an example of a PersonStatement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PersonStatement:10478c6cf6de",
  "type": "PersonStatement",
  "statementId": "019a93f1-e470-42e9-957b-03559861b2e2",
  "statementDate": "2020-03-04",
  "publicationDetails": {
    "publicationDate": "2020-03-04",
    "bodsVersion": "0.4",
    "publisher": {
      "name": "Profitech Ltd"
    }
  },
  "declarationSubject": "urn:ngsi-ld:EntityStatement:c359f58d2977",
  "recordId": "10478c6cf6de",
  "recordType": "person",
  "recordStatus": "new",
  "isComponent": false,
  "personType": "knownPerson",
  "names": [
    {
      "type": "legal",
      "fullName": "Jennifer Hewitson-Smith",
      "givenName": "Jennifer",
      "familyName": "Hewitson-Smith"
    },
    {
      "type": "alternative",
      "fullName": "Jenny Hewitson-Smith"
    }
  ],
  "nationalities": [
    {
      "code": "GB",
      "name": "United Kingdom of Great Britain and Northern Ireland (the)"
    }
  ],
  "birthDate": "1978-07",
  "addresses": [
    {
      "type": "service",
      "address": "76 York Road Bournemouth",
      "postCode": "BH81 3LO",
      "country": {
        "name": "United Kingdom",
        "code": "GB"
      }
    }
  ],
  "source": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/PersonStatement/context.jsonld"
  ]
}
```

</details>

#### PersonStatement NGSI-LD normalized Example

Here is an example of a PersonStatement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PersonStatement:10478c6cf6de",
  "type": "PersonStatement",
  "statementId": {
    "type": "Property",
    "value": "019a93f1-e470-42e9-957b-03559861b2e2"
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
    "value": "10478c6cf6de"
  },
  "recordType": {
    "type": "Property",
    "value": "person"
  },
  "recordStatus": {
    "type": "Property",
    "value": "new"
  },
  "isComponent": {
    "type": "Property",
    "value": false
  },
  "personType": {
    "type": "Property",
    "value": "knownPerson"
  },
  "names": {
    "type": "Property",
    "value": [
      {
        "type": "legal",
        "fullName": "Jennifer Hewitson-Smith",
        "givenName": "Jennifer",
        "familyName": "Hewitson-Smith"
      },
      {
        "type": "alternative",
        "fullName": "Jenny Hewitson-Smith"
      }
    ]
  },
  "nationalities": {
    "type": "Property",
    "value": [
      {
        "code": "GB",
        "name": "United Kingdom of Great Britain and Northern Ireland (the)"
      }
    ]
  },
  "birthDate": {
    "type": "Property",
    "value": "1978-07"
  },
  "addresses": {
    "type": "Property",
    "value": [
      {
        "type": "service",
        "address": "76 York Road Bournemouth",
        "postCode": "BH81 3LO",
        "country": {
          "name": "United Kingdom",
          "code": "GB"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "SYNTHETIC (FICTIONAL) DATA: Open Ownership's own fictional BODS 0.4 example bods-package.json (Profitech Ltd and its owner; https://github.com/openownership/data-standard/blob/0.4.0/examples/bods-package.json, Apache-2.0). The person is not a real individual."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/PersonStatement/context.jsonld"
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
