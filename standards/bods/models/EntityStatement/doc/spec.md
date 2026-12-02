<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EntityStatement
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Statement. A claim about a person, entity or relationship, made at a particular point in time. This entity type carries the Statements whose recordType is 'entity': Entity Record Details (Information about an entity.) Beneficial Ownership Data Standard 0.4.0, https://standard.openownership.org/en/0.4.0/_static/entity-record.json. The Statement fields and the recordDetails fields are attributes of the entity; names are kept verbatim except 'source' -&gt; 'bodsSource'.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:EntityStatement:&lt;recordId&gt;. One NGSI-LD entity per BODS record; each new Statement about the record updates it.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EntityStatement'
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
- `recordType[string]`: Record Type. The type of record (within the publisher's system) to which this Statement relates: entity, person, or relationship. Fixed to 'entity' for this entity type. (BODS codelist recordType.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordType)
- `recordStatus[string]`: Record Status. The lifecycle status of the record (within the publisher's system) to which this Statement relates, using the recordStatus codelist. (BODS codelist recordStatus.csv.). Model: [https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus](https://standard.openownership.org/en/0.4.0/_static/statement.json#/$defs/Statement/properties/recordStatus)
- `isComponent[boolean]`: Is component. Whether this entity is a component in an indirect relationship. Where `isComponent` is 'true': (1) the `recordId` of this entity MUST be an element in the `componentRecords` array of that primary Relationship Statement, (2) this Entity Statement MUST come before that primary Relationship Statement in a BODS package or stream, (3) the replacement of this Entity Statement SHOULD be considered when replacing the primary Relationship Statement. The primary Relationship statement MUST have a `isComponent` value of 'false'. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/isComponent](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/isComponent)
- `entityType[object]`: Entity Type. The form of the entity described in the Statement. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/entityType](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/entityType)
  - `type[string]`: The general form of the entity, using the entityType codelist. (BODS codelist entityType.csv.)
  - `subtype[string]`: The particular form of the entity, where relevant, using the entitySubtype codelist. The value MUST align with the `entityType` value. (BODS codelist entitySubtype.csv.)
  - `details[string]`: This may be used to provide a local name for this type of entity, or any further information to identify the type of entity. For example, in Finland 'ministeriö' for a government department.
- `unspecifiedEntityDetails[object]`: An explanation of why an entity is anonymous or unknown. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/unspecifiedEntityDetails](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/unspecifiedEntityDetails)
  - `reason[string]`: The reason that a person or entity cannot be specified, using the unspecifiedReason codelist. (BODS codelist unspecifiedReason.csv.)
  - `description[string]`: Additional information about the absence of details for a person or entity. This field may be used to provide set phrases from a source system, or a free text explanation.
- `name[string]`: Entity Name. The declared name of this entity. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/name](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/name)
- `alternateNames[array]`: Alternative Names. An array of other names this entity is known by. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/alternateNames](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/alternateNames)
- `jurisdiction[object]`: Jurisdiction. The jurisdiction in which this entity was registered or created (for legal and registered entities, and arrangements). Or the state's jurisdiction (for states and state bodies). Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/jurisdiction](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/jurisdiction)
  - `name[string]`: The name of the jurisdiction
  - `code[string]`: The 2-letter country code (ISO 3166-1) or the subdivision code (ISO 3166-2) for the jurisdiction.
- `identifiers[array]`: Identifiers. One or more official identifiers for this entity. Where available, official registration numbers should be provided. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/identifiers](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/identifiers)
- `foundingDate[date]`: Founding Date. The date on which this entity was founded, created or registered. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are not available, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide). Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/foundingDate](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/foundingDate)
- `dissolutionDate[date]`: Dissolution Date. The date on which this entity was dissolved or ceased, if it is no longer active. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are not available, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide). Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/dissolutionDate](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/dissolutionDate)
- `addresses[array]`: Addresses. One or more addresses for this entity. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/addresses](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/addresses)
- `uri[uri]`: URI. Where a persistent URI (https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) is available for this entity this should be included. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/uri](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/uri)
- `publicListing[object]`: Public Listing. Details of a publicly listed company, its securities (shares and other tradable financial instruments related to the entity), and related regulatory filings. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/publicListing](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/publicListing)
  - `hasPublicListing[boolean]`: Whether the entity is a publicly listed company.
  - `companyFilingsURLs[array]`: URL or URLs where regulatory filings related to major holdings can be retrieved. URLs may point to pages maintained by regulatory bodies, stock exchanges or by the company itself.
  - `securitiesListings[array]`: Details of the entity's securities and the public exchanges and markets on which they are traded. All equity securities SHOULD be listed here, plus any other securities from which beneficial ownership might be derived. Where a security is traded on more than one market, there SHOULD be an entry for each market (or market segment).
- `formedByStatute[object]`: Formed by Statute. The law which mandated the formation of the entity described in the statement, where applicable. This information SHOULD be provided where a state has created an agency or other entity with specific legislation. Model: [https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/formedByStatute](https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/formedByStatute)
  - `name[string]`: The name of the law.
  - `date[date]`: The date on which the law came into force. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are not available, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `declarationSubject`
- `entityType`
- `id`
- `isComponent`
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
EntityStatement:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:EntityStatement:<recordId>. One NGSI-LD entity per BODS record; each new Statement about the record updates it.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - EntityStatement
      description: NGSI-LD Entity type. It must be equal to 'EntityStatement'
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
      - entity
      description: 'Record Type. The type of record (within the publisher''s system) to which this Statement relates: entity, person, or relationship. Fixed to ''entity'' for this entity type. (BODS codelist recordType.csv.)'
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
      description: 'Is component. Whether this entity is a component in an indirect relationship. Where `isComponent` is ''true'': (1) the `recordId` of this entity MUST be an element in the `componentRecords` array of that primary Relationship Statement, (2) this Entity Statement MUST come before that primary Relationship Statement in a BODS package or stream, (3) the replacement of this Entity Statement SHOULD be considered when replacing the primary Relationship Statement. The primary Relationship statement MUST have a `isComponent` value of ''false''.'
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/isComponent
      type: boolean
    entityType:
      type: object
      description: Entity Type. The form of the entity described in the Statement.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/entityType
      required:
      - type
      properties:
        type:
          type: string
          title: Type
          description: The general form of the entity, using the entityType codelist. (BODS codelist entityType.csv.)
          enum:
          - registeredEntity
          - legalEntity
          - arrangement
          - anonymousEntity
          - unknownEntity
          - state
          - stateBody
        subtype:
          type: string
          title: Subtype
          description: The particular form of the entity, where relevant, using the entitySubtype codelist. The value MUST align with the `entityType` value. (BODS codelist entitySubtype.csv.)
          enum:
          - governmentDepartment
          - stateAgency
          - other
          - trust
          - nomination
        details:
          type: string
          title: Details
          description: This may be used to provide a local name for this type of entity, or any further information to identify the type of entity. For example, in Finland 'ministeriö' for a government department.
      allOf:
      - if:
          properties:
            type:
              enum:
              - arrangement
        then:
          properties:
            subtype:
              enum:
              - trust
              - nomination
              - other
      - if:
          properties:
            type:
              enum:
              - legalEntity
        then:
          properties:
            subtype:
              enum:
              - trust
              - other
      - if:
          properties:
            type:
              enum:
              - stateBody
        then:
          properties:
            subtype:
              enum:
              - governmentDepartment
              - stateAgency
              - other
      - if:
          properties:
            type:
              enum:
              - registeredEntity
              - state
              - anonymousEntity
              - unknownEntity
        then:
          properties:
            subtype:
              enum:
              - other
    unspecifiedEntityDetails:
      title: Unspecified or unknown person or entity
      description: An explanation of why an entity is anonymous or unknown.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/unspecifiedEntityDetails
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
    name:
      description: Entity Name. The declared name of this entity.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/name
      type: string
    alternateNames:
      description: Alternative Names. An array of other names this entity is known by.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/alternateNames
      type: array
      items:
        type: string
        title: Name
        description: A name this entity is known by.
    jurisdiction:
      title: Jurisdiction
      description: Jurisdiction. The jurisdiction in which this entity was registered or created (for legal and registered entities, and arrangements). Or the state's jurisdiction (for states and state bodies).
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/jurisdiction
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
    identifiers:
      description: Identifiers. One or more official identifiers for this entity. Where available, official registration numbers should be provided.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/identifiers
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
    foundingDate:
      description: Founding Date. The date on which this entity was founded, created or registered. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are not available, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/foundingDate
      type: string
      format: date
    dissolutionDate:
      description: Dissolution Date. The date on which this entity was dissolved or ceased, if it is no longer active. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are not available, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/dissolutionDate
      type: string
      format: date
    addresses:
      description: Addresses. One or more addresses for this entity.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/addresses
      type: array
      items:
        title: Address
        description: Semi-structured address details, suitable for processing using address-parsing algorithms. Where postal codes and country information are isolated fields in source systems, this information SHOULD be published in the dedicated fields and SHOULD NOT be published in the `address` field.
        type: object
        properties:
          type:
            enum:
            - registered
            - business
            - alternative
    uri:
      description: URI. Where a persistent URI (https://en.wikipedia.org/wiki/Uniform_Resource_Identifier) is available for this entity this should be included.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/uri
      type: string
      format: uri
    publicListing:
      type: object
      title: Public Listing
      description: Public Listing. Details of a publicly listed company, its securities (shares and other tradable financial instruments related to the entity), and related regulatory filings.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/publicListing
      required:
      - hasPublicListing
      minProperties: 1
      properties:
        hasPublicListing:
          type: boolean
          title: Has Public Listing
          description: Whether the entity is a publicly listed company.
        companyFilingsURLs:
          type: array
          title: Company Filings URLs
          description: URL or URLs where regulatory filings related to major holdings can be retrieved. URLs may point to pages maintained by regulatory bodies, stock exchanges or by the company itself.
          items:
            type: string
            format: uri
        securitiesListings:
          type: array
          title: Securities Listings
          description: Details of the entity's securities and the public exchanges and markets on which they are traded. All equity securities SHOULD be listed here, plus any other securities from which beneficial ownership might be derived. Where a security is traded on more than one market, there SHOULD be an entry for each market (or market segment).
          items:
            type: object
            title: Securities listing
            description: Details of a security and the market on which it is traded.
            required:
            - stockExchangeJurisdiction
            - security
            - stockExchangeName
            properties:
              marketIdentifierCode:
                type: string
                title: Market Identifier Code (MIC)
                description: The Market Identifier Code (MIC) of the market on which the security is traded. Where the security is traded on a segment of an exchange, this is the MIC of the segment. Where it is traded on the main exchange, this is the MIC of the main exchange and MUST match the `operatingMarketIdentifierCode`. MICs are allocated and managed under ISO standard 10383.
              operatingMarketIdentifierCode:
                type: string
                title: Operating Market Identifier Code (Operating MIC)
                description: The Market Identifier Code (MIC) of the main exchange or trading platform handling trades in this security. Where the security is traded on a segment of an exchange, this is the MIC of the parent exchange or trading platform. Where it is traded on the main exchange, this is the MIC of that main exchange and MUST match the `marketIdentifierCode`. MICs are allocated and managed under ISO standard 10383.
              stockExchangeJurisdiction:
                type: string
                title: Stock Exchange Jurisdiction
                description: The 2-letter country code (ISO 3166-1) or the subdivision code (ISO 3166-2) for the jurisdiction under which the exchange, market or trading platform is regulated.
                maxLength: 6
                minLength: 2
              stockExchangeName:
                type: string
                title: Stock Exchange Name
                description: The name of the exchange, market or trading platform on which the security is traded. If the security is traded on a segment of the exchange, then the name SHOULD include both elements. For example, 'London Stock Exchange - MTF'.
              security:
                type: object
                title: Security
                description: Identifying information of the stock or other security.
                required:
                - ticker
                properties:
                  idScheme:
                    type: string
                    title: Identifier Scheme
                    description: The scheme under which the security has been issued a unique, persistent identifier, using the securitiesIdentifierSchemes codelist. (BODS codelist securitiesIdentifierSchemes.csv.)
                    enum:
                    - isin
                    - figi
                    - cusip
                    - cins
                  id:
                    type: string
                    title: Identifier
                    description: The unique identifier of the security as issued under the `idScheme`.
                  ticker:
                    type: string
                    title: Stock Ticker
                    description: The stock ticker identifying this security on the named stock exchange.
    formedByStatute:
      type: object
      description: Formed by Statute. The law which mandated the formation of the entity described in the statement, where applicable. This information SHOULD be provided where a state has created an agency or other entity with specific legislation.
      x-ngsi:
        type: Property
        model: https://standard.openownership.org/en/0.4.0/_static/entity-record.json#/properties/formedByStatute
      properties:
        name:
          type: string
          title: Statute Name
          description: The name of the law.
        date:
          type: string
          title: Date
          description: The date on which the law came into force. The date MUST be given in YYYY-MM-DD format. Where a precise month or date are not available, the value may be rounded to the first day of the (first) month. This rounding SHOULD be noted in accompanying guidance (such as a publication policy or data use guide).
          format: date
  type: object
  description: 'Statement. A claim about a person, entity or relationship, made at a particular point in time. This entity type carries the Statements whose recordType is ''entity'': Entity Record Details (Information about an entity.) Beneficial Ownership Data Standard 0.4.0, https://standard.openownership.org/en/0.4.0/_static/entity-record.json. The Statement fields and the recordDetails fields are attributes of the entity; names are kept verbatim except ''source'' -> ''bodsSource''.'
  required:
  - id
  - type
  - statementId
  - declarationSubject
  - recordId
  - recordType
  - statementDate
  - isComponent
  - entityType
  x-version: 0.0.1
  x-model-tags: BODS,BeneficialOwnership,OpenOwnership
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/EntityStatement/schema.json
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

#### EntityStatement NGSI-v2 key-values Example

Here is an example of a EntityStatement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityStatement:70044236",
  "type": "EntityStatement",
  "statementId": "openo-es-00006565580581270044236",
  "statementDate": "2021-02-09",
  "publicationDetails": {
    "bodsVersion": "0.4",
    "license": "https://creativecommons.org/licenses/by/2.0/legalcode",
    "publicationDate": "2021-02-09",
    "publisher": {
      "name": "Open Ownership",
      "url": "http://www.openownership.org"
    }
  },
  "bodsSource": {
    "description": "This information has been retrieved from diverse public sources.",
    "type": [
      "primaryResearch"
    ]
  },
  "declarationSubject": "urn:ngsi-ld:EntityStatement:70044236",
  "recordId": "70044236",
  "recordType": "entity",
  "recordStatus": "new",
  "isComponent": false,
  "entityType": {
    "type": "registeredEntity"
  },
  "name": "AstraZeneca PLC",
  "jurisdiction": {
    "code": "GB",
    "name": "United Kingdom of Great Britain and Northern Ireland (the)"
  },
  "identifiers": [
    {
      "id": "02723534",
      "scheme": "GB-COH"
    },
    {
      "id": "PY6ZZQWO2IZFZC3IOL08",
      "scheme": "XI-LEI"
    }
  ],
  "foundingDate": "1992-06-17",
  "addresses": [
    {
      "type": "registered",
      "address": "1 FRANCIS CRICK AVENUE, CAMBRIDGE BIOMEDICAL CAMPUS, Cambridge",
      "postCode": "CB2 0AA",
      "country": {
        "name": "United Kingdom",
        "code": "GB"
      }
    }
  ],
  "publicListing": {
    "hasPublicListing": true,
    "companyFilingsURLs": [
      "https://www.londonstockexchange.com/stock/AZN/astrazeneca-plc/analysis",
      "https://www.astrazeneca.com/investor-relations/stock-exchange-announcements.html"
    ],
    "securitiesListings": [
      {
        "marketIdentifierCode": "XLON",
        "operatingMarketIdentifierCode": "XLON",
        "security": {
          "idScheme": "isin",
          "id": "GB0009895292",
          "ticker": "AZN"
        },
        "stockExchangeJurisdiction": "GB",
        "stockExchangeName": "London Stock Exchange"
      },
      {
        "marketIdentifierCode": "XLOM",
        "operatingMarketIdentifierCode": "XLON",
        "security": {
          "idScheme": "isin",
          "id": "US0463531089",
          "ticker": "0A4J"
        },
        "stockExchangeJurisdiction": "GB",
        "stockExchangeName": "London Stock Exchange - MTF"
      },
      {
        "marketIdentifierCode": "XSTO",
        "operatingMarketIdentifierCode": "XSTO",
        "security": {
          "idScheme": "isin",
          "id": "GB0009895292",
          "ticker": "AZN"
        },
        "stockExchangeJurisdiction": "SE",
        "stockExchangeName": "NASDAQ Stockholm"
      },
      {
        "marketIdentifierCode": "XNAS",
        "operatingMarketIdentifierCode": "XNAS",
        "security": {
          "idScheme": "cusip",
          "id": "046353108",
          "ticker": "AZN"
        },
        "stockExchangeJurisdiction": "US",
        "stockExchangeName": "NASDAQ"
      }
    ]
  },
  "source": "REAL DATA. Open Ownership's BODS 0.4 example plc-entity-statement.json (AstraZeneca PLC, https://github.com/openownership/data-standard/blob/0.4.0/examples/plc-entity-statement.json; the statement declares CC BY 2.0, Open Ownership), with the registered address and founding date from the GLEIF LEI record PY6ZZQWO2IZFZC3IOL08 (https://api.gleif.org/api/v1/lei-records/PY6ZZQWO2IZFZC3IOL08, CC0, retrieved 2026-11-13). entityType is 'registeredEntity' (the upstream example says 'legalEntity', but the company is registered at Companies House, GB-COH 02723534)."
}
```

</details>

#### EntityStatement NGSI-v2 normalized Example

Here is an example of a EntityStatement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityStatement:70044236",
  "type": "EntityStatement",
  "statementId": {
    "type": "Text",
    "value": "openo-es-00006565580581270044236"
  },
  "statementDate": {
    "type": "Text",
    "value": "2021-02-09"
  },
  "publicationDetails": {
    "type": "StructuredValue",
    "value": {
      "bodsVersion": "0.4",
      "license": "https://creativecommons.org/licenses/by/2.0/legalcode",
      "publicationDate": "2021-02-09",
      "publisher": {
        "name": "Open Ownership",
        "url": "http://www.openownership.org"
      }
    }
  },
  "bodsSource": {
    "type": "StructuredValue",
    "value": {
      "description": "This information has been retrieved from diverse public sources.",
      "type": [
        "primaryResearch"
      ]
    }
  },
  "declarationSubject": {
    "type": "URL",
    "value": "urn:ngsi-ld:EntityStatement:70044236"
  },
  "recordId": {
    "type": "Text",
    "value": "70044236"
  },
  "recordType": {
    "type": "Text",
    "value": "entity"
  },
  "recordStatus": {
    "type": "Text",
    "value": "new"
  },
  "isComponent": {
    "type": "Boolean",
    "value": false
  },
  "entityType": {
    "type": "StructuredValue",
    "value": {
      "type": "registeredEntity"
    }
  },
  "name": {
    "type": "Text",
    "value": "AstraZeneca PLC"
  },
  "jurisdiction": {
    "type": "StructuredValue",
    "value": {
      "code": "GB",
      "name": "United Kingdom of Great Britain and Northern Ireland (the)"
    }
  },
  "identifiers": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "02723534",
        "scheme": "GB-COH"
      },
      {
        "id": "PY6ZZQWO2IZFZC3IOL08",
        "scheme": "XI-LEI"
      }
    ]
  },
  "foundingDate": {
    "type": "DateTime",
    "value": "1992-06-17"
  },
  "addresses": {
    "type": "StructuredValue",
    "value": [
      {
        "type": "registered",
        "address": "1 FRANCIS CRICK AVENUE, CAMBRIDGE BIOMEDICAL CAMPUS, Cambridge",
        "postCode": "CB2 0AA",
        "country": {
          "name": "United Kingdom",
          "code": "GB"
        }
      }
    ]
  },
  "publicListing": {
    "type": "StructuredValue",
    "value": {
      "hasPublicListing": true,
      "companyFilingsURLs": [
        "https://www.londonstockexchange.com/stock/AZN/astrazeneca-plc/analysis",
        "https://www.astrazeneca.com/investor-relations/stock-exchange-announcements.html"
      ],
      "securitiesListings": [
        {
          "marketIdentifierCode": "XLON",
          "operatingMarketIdentifierCode": "XLON",
          "security": {
            "idScheme": "isin",
            "id": "GB0009895292",
            "ticker": "AZN"
          },
          "stockExchangeJurisdiction": "GB",
          "stockExchangeName": "London Stock Exchange"
        },
        {
          "marketIdentifierCode": "XLOM",
          "operatingMarketIdentifierCode": "XLON",
          "security": {
            "idScheme": "isin",
            "id": "US0463531089",
            "ticker": "0A4J"
          },
          "stockExchangeJurisdiction": "GB",
          "stockExchangeName": "London Stock Exchange - MTF"
        },
        {
          "marketIdentifierCode": "XSTO",
          "operatingMarketIdentifierCode": "XSTO",
          "security": {
            "idScheme": "isin",
            "id": "GB0009895292",
            "ticker": "AZN"
          },
          "stockExchangeJurisdiction": "SE",
          "stockExchangeName": "NASDAQ Stockholm"
        },
        {
          "marketIdentifierCode": "XNAS",
          "operatingMarketIdentifierCode": "XNAS",
          "security": {
            "idScheme": "cusip",
            "id": "046353108",
            "ticker": "AZN"
          },
          "stockExchangeJurisdiction": "US",
          "stockExchangeName": "NASDAQ"
        }
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "REAL DATA. Open Ownership's BODS 0.4 example plc-entity-statement.json (AstraZeneca PLC, https://github.com/openownership/data-standard/blob/0.4.0/examples/plc-entity-statement.json; the statement declares CC BY 2.0, Open Ownership), with the registered address and founding date from the GLEIF LEI record PY6ZZQWO2IZFZC3IOL08 (https://api.gleif.org/api/v1/lei-records/PY6ZZQWO2IZFZC3IOL08, CC0, retrieved 2026-11-13). entityType is 'registeredEntity' (the upstream example says 'legalEntity', but the company is registered at Companies House, GB-COH 02723534)."
  }
}
```

</details>

#### EntityStatement NGSI-LD key-values Example

Here is an example of a EntityStatement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityStatement:70044236",
  "type": "EntityStatement",
  "statementId": "openo-es-00006565580581270044236",
  "statementDate": "2021-02-09",
  "publicationDetails": {
    "bodsVersion": "0.4",
    "license": "https://creativecommons.org/licenses/by/2.0/legalcode",
    "publicationDate": "2021-02-09",
    "publisher": {
      "name": "Open Ownership",
      "url": "http://www.openownership.org"
    }
  },
  "bodsSource": {
    "description": "This information has been retrieved from diverse public sources.",
    "type": [
      "primaryResearch"
    ]
  },
  "declarationSubject": "urn:ngsi-ld:EntityStatement:70044236",
  "recordId": "70044236",
  "recordType": "entity",
  "recordStatus": "new",
  "isComponent": false,
  "entityType": {
    "type": "registeredEntity"
  },
  "name": "AstraZeneca PLC",
  "jurisdiction": {
    "code": "GB",
    "name": "United Kingdom of Great Britain and Northern Ireland (the)"
  },
  "identifiers": [
    {
      "id": "02723534",
      "scheme": "GB-COH"
    },
    {
      "id": "PY6ZZQWO2IZFZC3IOL08",
      "scheme": "XI-LEI"
    }
  ],
  "foundingDate": "1992-06-17",
  "addresses": [
    {
      "type": "registered",
      "address": "1 FRANCIS CRICK AVENUE, CAMBRIDGE BIOMEDICAL CAMPUS, Cambridge",
      "postCode": "CB2 0AA",
      "country": {
        "name": "United Kingdom",
        "code": "GB"
      }
    }
  ],
  "publicListing": {
    "hasPublicListing": true,
    "companyFilingsURLs": [
      "https://www.londonstockexchange.com/stock/AZN/astrazeneca-plc/analysis",
      "https://www.astrazeneca.com/investor-relations/stock-exchange-announcements.html"
    ],
    "securitiesListings": [
      {
        "marketIdentifierCode": "XLON",
        "operatingMarketIdentifierCode": "XLON",
        "security": {
          "idScheme": "isin",
          "id": "GB0009895292",
          "ticker": "AZN"
        },
        "stockExchangeJurisdiction": "GB",
        "stockExchangeName": "London Stock Exchange"
      },
      {
        "marketIdentifierCode": "XLOM",
        "operatingMarketIdentifierCode": "XLON",
        "security": {
          "idScheme": "isin",
          "id": "US0463531089",
          "ticker": "0A4J"
        },
        "stockExchangeJurisdiction": "GB",
        "stockExchangeName": "London Stock Exchange - MTF"
      },
      {
        "marketIdentifierCode": "XSTO",
        "operatingMarketIdentifierCode": "XSTO",
        "security": {
          "idScheme": "isin",
          "id": "GB0009895292",
          "ticker": "AZN"
        },
        "stockExchangeJurisdiction": "SE",
        "stockExchangeName": "NASDAQ Stockholm"
      },
      {
        "marketIdentifierCode": "XNAS",
        "operatingMarketIdentifierCode": "XNAS",
        "security": {
          "idScheme": "cusip",
          "id": "046353108",
          "ticker": "AZN"
        },
        "stockExchangeJurisdiction": "US",
        "stockExchangeName": "NASDAQ"
      }
    ]
  },
  "source": "REAL DATA. Open Ownership's BODS 0.4 example plc-entity-statement.json (AstraZeneca PLC, https://github.com/openownership/data-standard/blob/0.4.0/examples/plc-entity-statement.json; the statement declares CC BY 2.0, Open Ownership), with the registered address and founding date from the GLEIF LEI record PY6ZZQWO2IZFZC3IOL08 (https://api.gleif.org/api/v1/lei-records/PY6ZZQWO2IZFZC3IOL08, CC0, retrieved 2026-11-13). entityType is 'registeredEntity' (the upstream example says 'legalEntity', but the company is registered at Companies House, GB-COH 02723534).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/EntityStatement/context.jsonld"
  ]
}
```

</details>

#### EntityStatement NGSI-LD normalized Example

Here is an example of a EntityStatement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EntityStatement:70044236",
  "type": "EntityStatement",
  "statementId": {
    "type": "Property",
    "value": "openo-es-00006565580581270044236"
  },
  "statementDate": {
    "type": "Property",
    "value": "2021-02-09"
  },
  "publicationDetails": {
    "type": "Property",
    "value": {
      "bodsVersion": "0.4",
      "license": "https://creativecommons.org/licenses/by/2.0/legalcode",
      "publicationDate": "2021-02-09",
      "publisher": {
        "name": "Open Ownership",
        "url": "http://www.openownership.org"
      }
    }
  },
  "bodsSource": {
    "type": "Property",
    "value": {
      "description": "This information has been retrieved from diverse public sources.",
      "type": [
        "primaryResearch"
      ]
    }
  },
  "declarationSubject": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EntityStatement:70044236"
  },
  "recordId": {
    "type": "Property",
    "value": "70044236"
  },
  "recordType": {
    "type": "Property",
    "value": "entity"
  },
  "recordStatus": {
    "type": "Property",
    "value": "new"
  },
  "isComponent": {
    "type": "Property",
    "value": false
  },
  "entityType": {
    "type": "Property",
    "value": {
      "type": "registeredEntity"
    }
  },
  "name": {
    "type": "Property",
    "value": "AstraZeneca PLC"
  },
  "jurisdiction": {
    "type": "Property",
    "value": {
      "code": "GB",
      "name": "United Kingdom of Great Britain and Northern Ireland (the)"
    }
  },
  "identifiers": {
    "type": "Property",
    "value": [
      {
        "id": "02723534",
        "scheme": "GB-COH"
      },
      {
        "id": "PY6ZZQWO2IZFZC3IOL08",
        "scheme": "XI-LEI"
      }
    ]
  },
  "foundingDate": {
    "type": "Property",
    "value": "1992-06-17"
  },
  "addresses": {
    "type": "Property",
    "value": [
      {
        "type": "registered",
        "address": "1 FRANCIS CRICK AVENUE, CAMBRIDGE BIOMEDICAL CAMPUS, Cambridge",
        "postCode": "CB2 0AA",
        "country": {
          "name": "United Kingdom",
          "code": "GB"
        }
      }
    ]
  },
  "publicListing": {
    "type": "Property",
    "value": {
      "hasPublicListing": true,
      "companyFilingsURLs": [
        "https://www.londonstockexchange.com/stock/AZN/astrazeneca-plc/analysis",
        "https://www.astrazeneca.com/investor-relations/stock-exchange-announcements.html"
      ],
      "securitiesListings": [
        {
          "marketIdentifierCode": "XLON",
          "operatingMarketIdentifierCode": "XLON",
          "security": {
            "idScheme": "isin",
            "id": "GB0009895292",
            "ticker": "AZN"
          },
          "stockExchangeJurisdiction": "GB",
          "stockExchangeName": "London Stock Exchange"
        },
        {
          "marketIdentifierCode": "XLOM",
          "operatingMarketIdentifierCode": "XLON",
          "security": {
            "idScheme": "isin",
            "id": "US0463531089",
            "ticker": "0A4J"
          },
          "stockExchangeJurisdiction": "GB",
          "stockExchangeName": "London Stock Exchange - MTF"
        },
        {
          "marketIdentifierCode": "XSTO",
          "operatingMarketIdentifierCode": "XSTO",
          "security": {
            "idScheme": "isin",
            "id": "GB0009895292",
            "ticker": "AZN"
          },
          "stockExchangeJurisdiction": "SE",
          "stockExchangeName": "NASDAQ Stockholm"
        },
        {
          "marketIdentifierCode": "XNAS",
          "operatingMarketIdentifierCode": "XNAS",
          "security": {
            "idScheme": "cusip",
            "id": "046353108",
            "ticker": "AZN"
          },
          "stockExchangeJurisdiction": "US",
          "stockExchangeName": "NASDAQ"
        }
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "REAL DATA. Open Ownership's BODS 0.4 example plc-entity-statement.json (AstraZeneca PLC, https://github.com/openownership/data-standard/blob/0.4.0/examples/plc-entity-statement.json; the statement declares CC BY 2.0, Open Ownership), with the registered address and founding date from the GLEIF LEI record PY6ZZQWO2IZFZC3IOL08 (https://api.gleif.org/api/v1/lei-records/PY6ZZQWO2IZFZC3IOL08, CC0, retrieved 2026-11-13). entityType is 'registeredEntity' (the upstream example says 'legalEntity', but the company is registered at Companies House, GB-COH 02723534)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/bods/models/EntityStatement/context.jsonld"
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
