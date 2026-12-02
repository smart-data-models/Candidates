<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Individual
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Individual represents a single human being (a man, woman or child). The individual can be a customer, an employee or any other person that the organization needs to store information about. (TM Forum TMF632 Party Management 5.0.0, OpenAPI component Individual; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Individual:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Individual'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Individual' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Individual:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `externalReference[array]`: List of identifiers of the Party in an external system, for example when party information is imported from a commerce system. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/externalReference](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/externalReference)
- `partyCharacteristic[array]`: List of additional characteristics that a Party can take on. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/partyCharacteristic](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/partyCharacteristic)
- `taxExemptionCertificate[array]`: List of tax exemptions granted to the party. For example, a war veteran might have partial exemption from state tax and a full exemption from federal tax. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/taxExemptionCertificate](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/taxExemptionCertificate)
- `creditRating[array]`: List of credit profiles and scores for the party, typically received from an external credit broker. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/creditRating](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/creditRating)
- `relatedParty[array]`: List of parties and/or party roles related to this party. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/relatedParty](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/relatedParty)
- `contactMedium[array]`: List of means for contacting the party, e.g. mobile phone, email address. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/contactMedium](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/contactMedium)
- `gender[string]`: Gender. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/gender](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/gender)
- `placeOfBirth[string]`: Reference to the place where the individual was born. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/placeOfBirth](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/placeOfBirth)
- `countryOfBirth[string]`: Country where the individual was born. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/countryOfBirth](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/countryOfBirth)
- `nationality[string]`: Nationality. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/nationality](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/nationality)
- `maritalStatus[string]`: Marital status (married, divorced, widow ...). Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/maritalStatus](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/maritalStatus)
- `birthDate[date-time]`: Birth date. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/birthDate](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/birthDate)
- `deathDate[date-time]`: Date of death. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/deathDate](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/deathDate)
- `title[string]`: Useful for titles (aristocratic, social,...) Pr, Dr, Sir,. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/title](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/title)
- `aristocraticTitle[string]`: e.g. Baron, Graf, Earl. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/aristocraticTitle](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/aristocraticTitle)
- `generation[string]`: e.g.. Sr, Jr, III (the third). Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/generation](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/generation)
- `preferredGivenName[string]`: Contains the chosen name by which the individual prefers to be addressed. Note: This name may be a name other than a given name, such as a nickname. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/preferredGivenName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/preferredGivenName)
- `familyNamePrefix[string]`: Family name prefix. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/familyNamePrefix](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/familyNamePrefix)
- `legalName[string]`: Legal name or birth name (name one has for official purposes). Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/legalName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/legalName)
- `middleName[string]`: Middles name or initial. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/middleName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/middleName)
- `name[string]`: Full name flatten (first, middle, and last names) - this is the name that is expected to be presented in reference data types such as PartyRef, RelatedParty, etc. that refer to Individual. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/name](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/name)
- `formattedName[string]`: A fully formatted name in one string with all of its pieces in their proper place and all of the necessary punctuation. Useful for specific contexts (Chinese, Japanese, Korean). Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/formattedName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/formattedName)
- `tmfLocation[string]`: Renamed from TMF 'location' (NGSI-LD reserved term). Temporary current location of the individual (may be used if the individual has approved its sharing). Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/location](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/location)
- `status[string]`: Valid values for the lifecycle state of the individual. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/status](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/status)
- `otherName[array]`: List of other names by which this individual is known. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/otherName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/otherName)
- `individualIdentification[array]`: List of official identifications issued to the individual, such as passport, driving licence, social security number. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/individualIdentification](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/individualIdentification)
- `disability[array]`: List of disabilities suffered by the individual. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/disability](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/disability)
- `languageAbility[array]`: List of national languages known by the individual. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/languageAbility](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/languageAbility)
- `skill[array]`: List of skills exhibited by the individual. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/skill](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/skill)
- `familyName[string]`: Contains the non-chosen or inherited name. Also known as last name in the Western context. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/familyName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/familyName)
- `givenName[string]`: First name of the individual. Model: [https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/givenName](https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/givenName)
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
Individual:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Individual:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Individual
      description: NGSI-LD Entity type. It must be equal to 'Individual'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Individual'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Individual:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    externalReference:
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
      description: List of identifiers of the Party in an external system, for example when party information is imported from a commerce system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/externalReference
    partyCharacteristic:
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
            description: Unique identifier of the characteristic
          name:
            type: string
            description: Name of the characteristic
          valueType:
            type: string
            description: Data type of the value of the characteristic
          characteristicRelationship:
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
                  description: Unique identifier of the characteristic
                relationshipType:
                  type: string
                  description: The type of relationship
      description: List of additional characteristics that a Party can take on.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/partyCharacteristic
    taxExemptionCertificate:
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
            description: Identifier of the tax exemption within list of the exemptions
          taxDefinition:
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
                  description: Unique identifier of the tax.
                name:
                  type: string
                  description: Tax name.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                jurisdictionName:
                  type: string
                  description: Name of the jurisdiction that levies the tax
                  examples:
                  - USA
                jurisdictionLevel:
                  type: string
                  description: Level of the jurisdiction that levies the tax
                  examples:
                  - Country
                taxType:
                  type: string
                  description: Type of the tax.
                  examples:
                  - VAT
            description: A list of taxes that are covered by the exemption, e.g. City Tax, State Tax. The definition would include the exemption (e.g. for a rate exemption 0% would be a full exemption, 5% could be a partial exemption if the actual rate was 10%).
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
          certificateNumber:
            type: string
            description: Identifier of a document that shows proof of exemption from taxes for the taxing jurisdiction
          issuingJurisdiction:
            type: string
            description: Name of the jurisdiction that issued the exemption
            examples:
            - USA
          reason:
            type: string
            description: Reason for the tax exemption
          attachment:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: The name of the attachment
                description:
                  type: string
                  description: A narrative text describing the content of the attachment
                  examples:
                  - Photograph of the Product
                url:
                  type: string
                  description: Uniform Resource Locator, is a web page address (a subset of URI)
                  examples:
                  - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                content:
                  type: string
                  format: base64
                  description: The actual contents of the attachment object, if embedded, encoded as base64
                size:
                  $ref: '#/$defs/Quantity'
                validFor:
                  $ref: '#/$defs/TimePeriod'
                attachmentType:
                  type: string
                  description: a business characterization of the purpose of the attachment, for example logo, instructionManual, contractCopy
                mimeType:
                  type: string
                  description: a technical characterization of the attachment content format using IETF Mime Types
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - description:
                  type: string
                  description: A narrative text describing the content of the attachment
                url:
                  description: Link to the attachment media/content
                  type: string
      description: List of tax exemptions granted to the party. For example, a war veteran might have partial exemption from state tax and a full exemption from federal tax
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/taxExemptionCertificate
    creditRating:
      type: array
      items:
        allOf:
        - type: object
          description: Base entity schema for use in TMForum Open-APIs
          x-ngsi:
            type: Property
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
        - creditAgencyName:
            type: string
            description: Name of the credit agency giving the score
          creditAgencyType:
            type: string
            description: Type of the credit agency giving the score
          ratingReference:
            type: string
            description: Reference corresponding to the credit rating
          ratingScore:
            type: integer
            format: int32
            description: A measure of a party's creditworthiness calculated on the basis of a combination of factors such as their income and credit history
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
      description: List of credit profiles and scores for the party, typically received from an external credit broker
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/creditRating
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
            - type: object
              description: A Party reference
              allOf:
              - $ref: '#/$defs/EntityRef'
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
            - allOf:
              - $ref: '#/$defs/Party'
              - gender:
                  type: string
                  description: Gender
                placeOfBirth:
                  type: string
                  description: Reference to the place where the individual was born
                countryOfBirth:
                  type: string
                  description: Country where the individual was born
                nationality:
                  type: string
                  description: Nationality
                maritalStatus:
                  type: string
                  description: Marital status (married, divorced, widow ...)
                birthDate:
                  type: string
                  format: date-time
                  description: Birth date
                deathDate:
                  type: string
                  format: date-time
                  description: Date of death
                title:
                  type: string
                  description: Useful for titles (aristocratic, social,...) Pr, Dr, Sir, ...
                aristocraticTitle:
                  type: string
                  description: e.g. Baron, Graf, Earl
                generation:
                  type: string
                  description: e.g.. Sr, Jr, III (the third)
                preferredGivenName:
                  type: string
                  description: 'Contains the chosen name by which the individual prefers to be addressed. Note: This name may be a name other than a given name, such as a nickname'
                familyNamePrefix:
                  type: string
                  description: Family name prefix
                legalName:
                  type: string
                  description: Legal name or birth name (name one has for official purposes)
                middleName:
                  type: string
                  description: Middles name or initial
                name:
                  type: string
                  description: Full name flatten (first, middle, and last names) - this is the name that is expected to be presented in reference data types such as PartyRef, RelatedParty, etc. that refer to Individual
                formattedName:
                  type: string
                  description: A fully formatted name in one string with all of its pieces in their proper place and all of the necessary punctuation. Useful for specific contexts (Chinese, Japanese, Korean)
                location:
                  type: string
                  description: Temporary current location of the individual (may be used if the individual has approved its sharing)
                status:
                  $ref: '#/$defs/IndividualStateType'
                otherName:
                  type: array
                  items: {}
                  description: List of other names by which this individual is known
                individualIdentification:
                  type: array
                  items: {}
                  description: List of official identifications issued to the individual, such as passport, driving licence, social security number
                disability:
                  type: array
                  items: {}
                  description: List of disabilities suffered by the individual
                languageAbility:
                  type: array
                  items: {}
                  description: List of national languages known by the individual
                skill:
                  type: array
                  items: {}
                  description: List of skills exhibited by the individual
                familyName:
                  type: string
                  description: Contains the non-chosen or inherited name. Also known as last name in the Western context
                givenName:
                  type: string
                  description: First name of the individual
            - allOf:
              - $ref: '#/$defs/Party'
              - isLegalEntity:
                  type: boolean
                  description: If value is true, the organization is a legal entity known by a national referential.
                isHeadOffice:
                  type: boolean
                  description: If value is true, the organization is the head office
                organizationType:
                  type: string
                  description: Type of Organization (company, department...)
                existsDuring:
                  $ref: '#/$defs/TimePeriod'
                name:
                  type: string
                  description: Organization name (department name for example)
                nameType:
                  type: string
                  description: 'Type of the name : Co, Inc, Ltd, etc.'
                status:
                  $ref: '#/$defs/OrganizationStateType'
                otherName:
                  type: array
                  items: {}
                  description: List of additional names by which the organization is known
                organizationIdentification:
                  type: array
                  items: {}
                  description: List of official identifiers given to the organization, for example company number in the registry of companies
                organizationChildRelationship:
                  type: array
                  items: {}
                  description: List of organizations that are contained within this organization. For example if this organization is the Legal Department, the child organizations might include Claims, Courts, Contracts
                organizationParentRelationship:
                  $ref: '#/$defs/OrganizationParentRelationship'
                tradingName:
                  type: string
                  description: Name that the organization (unit) trades under
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: A word, term, or phrase by which the PartyRole is known and distinguished from other PartyRoles. It's the name of the PartyRole unique entity.
                description:
                  type: string
                  description: A description of the PartyRole.
                role:
                  type: string
                  description: Role played by the engagedParty in this context. As role is defined by partyRoleSpecification, this role attribute can be used to precise the role defined by partyRoleSpecification, or it can be used to define the role in case there is no partyRoleSpecification.
                engagedParty:
                  $ref: '#/$defs/PartyRef'
                partyRoleSpecification:
                  $ref: '#/$defs/PartyRoleSpecificationRef'
                characteristic:
                  type: array
                  items: {}
                  description: Describes the characteristic of a party role.
                account:
                  type: array
                  items: {}
                agreement:
                  type: array
                  items: {}
                contactMedium:
                  type: array
                  items: {}
                paymentMethod:
                  type: array
                  items: {}
                creditProfile:
                  type: array
                  items: {}
                relatedParty:
                  type: array
                  items: {}
                status:
                  type: string
                  description: Used to track the lifecycle status of the party role.
                statusReason:
                  type: string
                  description: A string providing an explanation on the value of the status lifecycle. For instance if the status is Rejected, statusReason will provide the reason for rejection.
                validFor:
                  $ref: '#/$defs/TimePeriod'
            - type: object
              description: When business partner is the Supplier
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              description: When business partner is the BusinessPartner
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              allOf:
              - $ref: '#/$defs/PartyRole'
            - type: object
              allOf:
              - $ref: '#/$defs/PartyRole'
      description: List of parties and/or party roles related to this party
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/relatedParty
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
            description: Type of the contact medium to qualifiy it like pro email / personal email. This is not used to define the contact medium used.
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
      description: List of means for contacting the party, e.g. mobile phone, email address
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Party/properties/contactMedium
    gender:
      type: string
      description: Gender
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/gender
    placeOfBirth:
      type: string
      description: Reference to the place where the individual was born
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/placeOfBirth
    countryOfBirth:
      type: string
      description: Country where the individual was born
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/countryOfBirth
    nationality:
      type: string
      description: Nationality
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/nationality
    maritalStatus:
      type: string
      description: Marital status (married, divorced, widow ...)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/maritalStatus
    birthDate:
      type: string
      format: date-time
      description: Birth date
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/birthDate
    deathDate:
      type: string
      format: date-time
      description: Date of death
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/deathDate
    title:
      type: string
      description: Useful for titles (aristocratic, social,...) Pr, Dr, Sir, ...
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/title
    aristocraticTitle:
      type: string
      description: e.g. Baron, Graf, Earl
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/aristocraticTitle
    generation:
      type: string
      description: e.g.. Sr, Jr, III (the third)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/generation
    preferredGivenName:
      type: string
      description: 'Contains the chosen name by which the individual prefers to be addressed. Note: This name may be a name other than a given name, such as a nickname'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/preferredGivenName
    familyNamePrefix:
      type: string
      description: Family name prefix
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/familyNamePrefix
    legalName:
      type: string
      description: Legal name or birth name (name one has for official purposes)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/legalName
    middleName:
      type: string
      description: Middles name or initial
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/middleName
    name:
      type: string
      description: Full name flatten (first, middle, and last names) - this is the name that is expected to be presented in reference data types such as PartyRef, RelatedParty, etc. that refer to Individual
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/name
    formattedName:
      type: string
      description: A fully formatted name in one string with all of its pieces in their proper place and all of the necessary punctuation. Useful for specific contexts (Chinese, Japanese, Korean)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/formattedName
    tmfLocation:
      type: string
      description: Renamed from TMF 'location' (NGSI-LD reserved term). Temporary current location of the individual (may be used if the individual has approved its sharing)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/location
    status:
      enum:
      - initialized
      - validated
      - deceased
      type: string
      description: Valid values for the lifecycle state of the individual
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/status
    otherName:
      type: array
      items:
        type: object
        description: Keeps track of other names, for example the old name of a woman before marriage or an artist name.
        properties:
          title:
            type: string
            description: 'Use for titles (aristrocatic, social, ...): Pr, Dr, Sir,....'
          aristocraticTitle:
            type: string
            description: e.g. Baron, Graf, Earl, etc.
          generation:
            type: string
            description: e.g. Sr, Jr, etc.
          givenName:
            type: string
            description: First name
          preferredGivenName:
            type: string
            description: 'Contains the chosen name by which the person prefers to be addressed. Note: This name may be a name other than a given name, such as a nickname'
          familyNamePrefix:
            type: string
            description: Family name prefix
          familyName:
            type: string
            description: Contains the non-chosen or inherited name. Also known as last name in the Western context
          legalName:
            type: string
            description: Legal name or birth name (name one has for official purposes)
          middleName:
            type: string
            description: Middle name or initial
          fullName:
            type: string
            description: Full name flatten (first, middle, and last names)
          formattedName:
            type: string
            description: . A fully formatted name in one string with all of its pieces in their proper place and all of the necessary punctuation. Useful for specific contexts (Chinese, Japanese, Korean, etc.)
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
      description: List of other names by which this individual is known
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/otherName
    individualIdentification:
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
        - identificationId:
            type: string
            description: Identifier
          issuingAuthority:
            type: string
            description: 'Authority which has issued the identifier, such as: social security, town hall'
          issuingDate:
            type: string
            format: date-time
            description: Date at which the identifier was issued
          identificationType:
            type: string
            description: Identification type (passport, national identity card, drivers license, social security number, birth certificate)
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
          attachment:
            type: object
            description: The polymorphic attributes @type, @schemaLocation & @referredType are related to the Attachment entity and not the AttachmentRefOrValue class itself
            anyOf:
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: The name of the attachment
                description:
                  type: string
                  description: A narrative text describing the content of the attachment
                  examples:
                  - Photograph of the Product
                url:
                  type: string
                  description: Uniform Resource Locator, is a web page address (a subset of URI)
                  examples:
                  - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                content:
                  type: string
                  format: base64
                  description: The actual contents of the attachment object, if embedded, encoded as base64
                size:
                  $ref: '#/$defs/Quantity'
                validFor:
                  $ref: '#/$defs/TimePeriod'
                attachmentType:
                  type: string
                  description: a business characterization of the purpose of the attachment, for example logo, instructionManual, contractCopy
                mimeType:
                  type: string
                  description: a technical characterization of the attachment content format using IETF Mime Types
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - description:
                  type: string
                  description: A narrative text describing the content of the attachment
                url:
                  description: Link to the attachment media/content
                  type: string
      description: List of official identifications issued to the individual, such as passport, driving licence, social security number
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/individualIdentification
    disability:
      type: array
      items:
        type: object
        description: Lack or inadequate strength or ability.
        properties:
          disabilityCode:
            type: string
            description: Code of the disability
          disabilityName:
            type: string
            description: Name of the disability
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
      description: List of disabilities suffered by the individual
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/disability
    languageAbility:
      type: array
      items:
        type: object
        description: Ability of an individual to understand or converse in a language.
        properties:
          languageCode:
            type: string
            description: Language code (RFC 5646)
          languageName:
            type: string
            description: Language name
          isFavouriteLanguage:
            type: boolean
            description: A “true” value specifies whether the language is considered by the individual as his favourite one
          writingProficiency:
            type: string
            description: Writing proficiency evaluated for this language
          readingProficiency:
            type: string
            description: Reading proficiency evaluated for this language
          speakingProficiency:
            type: string
            description: Speaking proficiency evaluated for this language
          listeningProficiency:
            type: string
            description: Listening proficiency evaluated for this language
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
      description: List of national languages known by the individual
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/languageAbility
    skill:
      type: array
      items:
        type: object
        description: 'Skills evaluated for an individual with a level and possibly with a limited validity when an obsolescence is defined (Ex: the first-aid certificate first level is limited to one year and an update training is required each year to keep the level).'
        properties:
          skillCode:
            type: string
            description: Code of the skill
          skillName:
            type: string
            description: Name of the skill, such as Java language
          evaluatedLevel:
            type: string
            description: Level of expertise in a skill evaluated for an individual
          comment:
            type: string
            description: A free text comment linked to the evaluation done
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
      description: List of skills exhibited by the individual
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/skill
    familyName:
      type: string
      description: Contains the non-chosen or inherited name. Also known as last name in the Western context
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/familyName
    givenName:
      type: string
      description: First name of the individual
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF632_PartyManagement/blob/v5.0.0/TMF632-Party_Management-v5.0.0.oas.yaml#/components/schemas/Individual/properties/givenName
  type: object
  description: Individual represents a single human being (a man, woman or child). The individual can be a customer, an employee or any other person that the organization needs to store information about. (TM Forum TMF632 Party Management 5.0.0, OpenAPI component Individual; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Individual/schema.json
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

#### Individual NGSI-v2 key-values Example

Here is an example of a Individual in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Individual:42",
  "type": "Individual",
  "tmfId": "42",
  "tmfType": "Individual",
  "tmfBaseType": "Party",
  "birthDate": "1990-01-01",
  "givenName": "Jane",
  "preferredGivenName": "Jane",
  "familyName": "Doe",
  "formattedName": "Jane Doe",
  "status": "validated",
  "externalReference": [
    {
      "name": "http://facebook.com/17263635",
      "externalIdentifierType": "facebookId",
      "@type": "ExternalIdentifier"
    },
    {
      "name": "http://google.com/17263635",
      "externalIdentifierType": "googleId",
      "@type": "ExternalIdentifier"
    }
  ],
  "partyCharacteristic": [
    {
      "name": "hobby",
      "value": [
        "Modern Jazz",
        "Cinema"
      ],
      "valueType": "array",
      "@type": "StringArrayCharacteristic"
    }
  ],
  "individualIdentification": [
    {
      "@type": "IndividualIdentification",
      "identificationType": "passport",
      "identificationId": "EXAMPLE-0001",
      "issuingAuthority": "US Government",
      "issuingDate": "2017-10-22T07:49:25.246Z",
      "validFor": {
        "startDateTime": "2017-10-22T07:49:25.246Z",
        "endDateTime": "2027-10-21T07:49:25.246Z"
      },
      "attachment": {
        "@type": "Attachment",
        "id": "6662326757667",
        "href": "https://serverRoot/tmf-api/document/v5/attachment/6662326757667",
        "attachmentType": "passportCopy",
        "name": "PassportCopy321.pdf",
        "description": "Scanned copy of the passport",
        "mimeType": "application/pdf",
        "url": "http://DocumentManager/321/PassportCopy321.pdf"
      }
    }
  ],
  "taxExemptionCertificate": [
    {
      "@type": "TaxExemptionCertificate",
      "id": "1",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      },
      "certificateNumber": "98765432345",
      "issuingJurisdiction": "USA",
      "taxDefinition": [
        {
          "@type": "TaxDefinitionRef",
          "id": "96",
          "name": "Value Added Tax",
          "taxType": "federalVat"
        }
      ],
      "attachment": {
        "@type": "Attachment",
        "id": "5565734535",
        "href": "https://serverRoot/tmf-api/document/v5/attachment/5565734535",
        "attachmentType": "taxExemptionCertificate",
        "name": "TaxExemptionCertificate-566655.pdf",
        "description": "Electronic version of the tax exemption certificate",
        "mimeType": "application/pdf",
        "url": "https://mycsp.com:8080/DocumentManager/666/TaxExemptionCertificate-566655.pdf"
      }
    }
  ],
  "creditRating": [
    {
      "@type": "CreditRating",
      "creditAgencyName": "Experian",
      "creditAgencyType": "externalAgency",
      "ratingReference": "ref123",
      "ratingScore": 680,
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    }
  ],
  "relatedParty": [
    {
      "role": "employer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "128",
        "href": "https://serverRoot/tmf-api/party/v5/organization/128",
        "name": "Coffee Do Brazil Fair Trade Marketing Department",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    }
  ],
  "contactMedium": [
    {
      "preferred": true,
      "mediumType": "email",
      "validFor": {
        "startDateTime": "2017-03-15T07:49:25.246Z"
      },
      "@type": "EmailContactMedium",
      "emailAddress": "contact@example.com"
    },
    {
      "preferred": false,
      "mediumType": "postalAddress",
      "validFor": {
        "startDateTime": "2017-03-15T07:49:25.246Z"
      },
      "@type": "GeographicAddressContactMedium",
      "city": "Exampletown",
      "country": "USA",
      "postCode": "00000",
      "stateOrProvince": "New Jersey",
      "street1": "1 Example Street"
    }
  ],
  "disability": [
    {
      "disabilityCode": "BLD",
      "disabilityName": "Blind",
      "validFor": {
        "startDateTime": "1967-09-26T07:49:25.246Z"
      }
    }
  ],
  "languageAbility": [
    {
      "languageCode": "FR",
      "languageName": "French",
      "isFavouriteLanguage": true,
      "writingProficiency": "advanced",
      "readingProficiency": "advanced",
      "speakingProficiency": "intermediate",
      "listeningProficiency": "intermediate",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    },
    {
      "languageCode": "SP",
      "languageName": "Spanish",
      "isFavouriteLanguage": false,
      "writingProficiency": "scholar",
      "readingProficiency": "scholar",
      "speakingProficiency": "scholar",
      "listeningProficiency": "scholar",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    }
  ],
  "skill": [
    {
      "skillCode": "SK001",
      "skillName": "marketing",
      "evaluatedLevel": "Advanced",
      "comment": "Ten years experience",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    },
    {
      "skillCode": "SK002",
      "skillName": "Project Management",
      "evaluatedLevel": "newbie",
      "comment": "First work experience",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    }
  ],
  "source": "Adapted from the example payload 'Individual_retrieve_example_response' of the TMF632 Party Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Individual NGSI-v2 normalized Example

Here is an example of a Individual in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Individual:42",
  "type": "Individual",
  "tmfId": {
    "type": "Text",
    "value": "42"
  },
  "tmfType": {
    "type": "Text",
    "value": "Individual"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "Party"
  },
  "birthDate": {
    "type": "DateTime",
    "value": "1990-01-01"
  },
  "givenName": {
    "type": "Text",
    "value": "Jane"
  },
  "preferredGivenName": {
    "type": "Text",
    "value": "Jane"
  },
  "familyName": {
    "type": "Text",
    "value": "Doe"
  },
  "formattedName": {
    "type": "Text",
    "value": "Jane Doe"
  },
  "status": {
    "type": "Text",
    "value": "validated"
  },
  "externalReference": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "http://facebook.com/17263635",
        "externalIdentifierType": "facebookId",
        "@type": "ExternalIdentifier"
      },
      {
        "name": "http://google.com/17263635",
        "externalIdentifierType": "googleId",
        "@type": "ExternalIdentifier"
      }
    ]
  },
  "partyCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "hobby",
        "value": [
          "Modern Jazz",
          "Cinema"
        ],
        "valueType": "array",
        "@type": "StringArrayCharacteristic"
      }
    ]
  },
  "individualIdentification": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "IndividualIdentification",
        "identificationType": "passport",
        "identificationId": "EXAMPLE-0001",
        "issuingAuthority": "US Government",
        "issuingDate": "2017-10-22T07:49:25.246Z",
        "validFor": {
          "startDateTime": "2017-10-22T07:49:25.246Z",
          "endDateTime": "2027-10-21T07:49:25.246Z"
        },
        "attachment": {
          "@type": "Attachment",
          "id": "6662326757667",
          "href": "https://serverRoot/tmf-api/document/v5/attachment/6662326757667",
          "attachmentType": "passportCopy",
          "name": "PassportCopy321.pdf",
          "description": "Scanned copy of the passport",
          "mimeType": "application/pdf",
          "url": "http://DocumentManager/321/PassportCopy321.pdf"
        }
      }
    ]
  },
  "taxExemptionCertificate": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "TaxExemptionCertificate",
        "id": "1",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        },
        "certificateNumber": "98765432345",
        "issuingJurisdiction": "USA",
        "taxDefinition": [
          {
            "@type": "TaxDefinitionRef",
            "id": "96",
            "name": "Value Added Tax",
            "taxType": "federalVat"
          }
        ],
        "attachment": {
          "@type": "Attachment",
          "id": "5565734535",
          "href": "https://serverRoot/tmf-api/document/v5/attachment/5565734535",
          "attachmentType": "taxExemptionCertificate",
          "name": "TaxExemptionCertificate-566655.pdf",
          "description": "Electronic version of the tax exemption certificate",
          "mimeType": "application/pdf",
          "url": "https://mycsp.com:8080/DocumentManager/666/TaxExemptionCertificate-566655.pdf"
        }
      }
    ]
  },
  "creditRating": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CreditRating",
        "creditAgencyName": "Experian",
        "creditAgencyType": "externalAgency",
        "ratingReference": "ref123",
        "ratingScore": 680,
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "employer",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "128",
          "href": "https://serverRoot/tmf-api/party/v5/organization/128",
          "name": "Coffee Do Brazil Fair Trade Marketing Department",
          "@type": "PartyRef",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "contactMedium": {
    "type": "StructuredValue",
    "value": [
      {
        "preferred": true,
        "mediumType": "email",
        "validFor": {
          "startDateTime": "2017-03-15T07:49:25.246Z"
        },
        "@type": "EmailContactMedium",
        "emailAddress": "contact@example.com"
      },
      {
        "preferred": false,
        "mediumType": "postalAddress",
        "validFor": {
          "startDateTime": "2017-03-15T07:49:25.246Z"
        },
        "@type": "GeographicAddressContactMedium",
        "city": "Exampletown",
        "country": "USA",
        "postCode": "00000",
        "stateOrProvince": "New Jersey",
        "street1": "1 Example Street"
      }
    ]
  },
  "disability": {
    "type": "StructuredValue",
    "value": [
      {
        "disabilityCode": "BLD",
        "disabilityName": "Blind",
        "validFor": {
          "startDateTime": "1967-09-26T07:49:25.246Z"
        }
      }
    ]
  },
  "languageAbility": {
    "type": "StructuredValue",
    "value": [
      {
        "languageCode": "FR",
        "languageName": "French",
        "isFavouriteLanguage": true,
        "writingProficiency": "advanced",
        "readingProficiency": "advanced",
        "speakingProficiency": "intermediate",
        "listeningProficiency": "intermediate",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      },
      {
        "languageCode": "SP",
        "languageName": "Spanish",
        "isFavouriteLanguage": false,
        "writingProficiency": "scholar",
        "readingProficiency": "scholar",
        "speakingProficiency": "scholar",
        "listeningProficiency": "scholar",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      }
    ]
  },
  "skill": {
    "type": "StructuredValue",
    "value": [
      {
        "skillCode": "SK001",
        "skillName": "marketing",
        "evaluatedLevel": "Advanced",
        "comment": "Ten years experience",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      },
      {
        "skillCode": "SK002",
        "skillName": "Project Management",
        "evaluatedLevel": "newbie",
        "comment": "First work experience",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Individual_retrieve_example_response' of the TMF632 Party Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Individual NGSI-LD key-values Example

Here is an example of a Individual in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Individual:42",
  "type": "Individual",
  "tmfId": "42",
  "tmfType": "Individual",
  "tmfBaseType": "Party",
  "birthDate": "1990-01-01",
  "givenName": "Jane",
  "preferredGivenName": "Jane",
  "familyName": "Doe",
  "formattedName": "Jane Doe",
  "status": "validated",
  "externalReference": [
    {
      "name": "http://facebook.com/17263635",
      "externalIdentifierType": "facebookId",
      "@type": "ExternalIdentifier"
    },
    {
      "name": "http://google.com/17263635",
      "externalIdentifierType": "googleId",
      "@type": "ExternalIdentifier"
    }
  ],
  "partyCharacteristic": [
    {
      "name": "hobby",
      "value": [
        "Modern Jazz",
        "Cinema"
      ],
      "valueType": "array",
      "@type": "StringArrayCharacteristic"
    }
  ],
  "individualIdentification": [
    {
      "@type": "IndividualIdentification",
      "identificationType": "passport",
      "identificationId": "EXAMPLE-0001",
      "issuingAuthority": "US Government",
      "issuingDate": "2017-10-22T07:49:25.246Z",
      "validFor": {
        "startDateTime": "2017-10-22T07:49:25.246Z",
        "endDateTime": "2027-10-21T07:49:25.246Z"
      },
      "attachment": {
        "@type": "Attachment",
        "id": "6662326757667",
        "href": "https://serverRoot/tmf-api/document/v5/attachment/6662326757667",
        "attachmentType": "passportCopy",
        "name": "PassportCopy321.pdf",
        "description": "Scanned copy of the passport",
        "mimeType": "application/pdf",
        "url": "http://DocumentManager/321/PassportCopy321.pdf"
      }
    }
  ],
  "taxExemptionCertificate": [
    {
      "@type": "TaxExemptionCertificate",
      "id": "1",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      },
      "certificateNumber": "98765432345",
      "issuingJurisdiction": "USA",
      "taxDefinition": [
        {
          "@type": "TaxDefinitionRef",
          "id": "96",
          "name": "Value Added Tax",
          "taxType": "federalVat"
        }
      ],
      "attachment": {
        "@type": "Attachment",
        "id": "5565734535",
        "href": "https://serverRoot/tmf-api/document/v5/attachment/5565734535",
        "attachmentType": "taxExemptionCertificate",
        "name": "TaxExemptionCertificate-566655.pdf",
        "description": "Electronic version of the tax exemption certificate",
        "mimeType": "application/pdf",
        "url": "https://mycsp.com:8080/DocumentManager/666/TaxExemptionCertificate-566655.pdf"
      }
    }
  ],
  "creditRating": [
    {
      "@type": "CreditRating",
      "creditAgencyName": "Experian",
      "creditAgencyType": "externalAgency",
      "ratingReference": "ref123",
      "ratingScore": 680,
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    }
  ],
  "relatedParty": [
    {
      "role": "employer",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "128",
        "href": "https://serverRoot/tmf-api/party/v5/organization/128",
        "name": "Coffee Do Brazil Fair Trade Marketing Department",
        "@type": "PartyRef",
        "@referredType": "Organization"
      }
    }
  ],
  "contactMedium": [
    {
      "preferred": true,
      "mediumType": "email",
      "validFor": {
        "startDateTime": "2017-03-15T07:49:25.246Z"
      },
      "@type": "EmailContactMedium",
      "emailAddress": "contact@example.com"
    },
    {
      "preferred": false,
      "mediumType": "postalAddress",
      "validFor": {
        "startDateTime": "2017-03-15T07:49:25.246Z"
      },
      "@type": "GeographicAddressContactMedium",
      "city": "Exampletown",
      "country": "USA",
      "postCode": "00000",
      "stateOrProvince": "New Jersey",
      "street1": "1 Example Street"
    }
  ],
  "disability": [
    {
      "disabilityCode": "BLD",
      "disabilityName": "Blind",
      "validFor": {
        "startDateTime": "1967-09-26T07:49:25.246Z"
      }
    }
  ],
  "languageAbility": [
    {
      "languageCode": "FR",
      "languageName": "French",
      "isFavouriteLanguage": true,
      "writingProficiency": "advanced",
      "readingProficiency": "advanced",
      "speakingProficiency": "intermediate",
      "listeningProficiency": "intermediate",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    },
    {
      "languageCode": "SP",
      "languageName": "Spanish",
      "isFavouriteLanguage": false,
      "writingProficiency": "scholar",
      "readingProficiency": "scholar",
      "speakingProficiency": "scholar",
      "listeningProficiency": "scholar",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    }
  ],
  "skill": [
    {
      "skillCode": "SK001",
      "skillName": "marketing",
      "evaluatedLevel": "Advanced",
      "comment": "Ten years experience",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    },
    {
      "skillCode": "SK002",
      "skillName": "Project Management",
      "evaluatedLevel": "newbie",
      "comment": "First work experience",
      "validFor": {
        "startDateTime": "2018-10-22T07:49:25.246Z"
      }
    }
  ],
  "source": "Adapted from the example payload 'Individual_retrieve_example_response' of the TMF632 Party Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Individual/context.jsonld"
  ]
}
```

</details>

#### Individual NGSI-LD normalized Example

Here is an example of a Individual in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Individual:42",
  "type": "Individual",
  "tmfId": {
    "type": "Property",
    "value": "42"
  },
  "tmfType": {
    "type": "Property",
    "value": "Individual"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "Party"
  },
  "birthDate": {
    "type": "Property",
    "value": "1990-01-01"
  },
  "givenName": {
    "type": "Property",
    "value": "Jane"
  },
  "preferredGivenName": {
    "type": "Property",
    "value": "Jane"
  },
  "familyName": {
    "type": "Property",
    "value": "Doe"
  },
  "formattedName": {
    "type": "Property",
    "value": "Jane Doe"
  },
  "status": {
    "type": "Property",
    "value": "validated"
  },
  "externalReference": {
    "type": "Property",
    "value": [
      {
        "name": "http://facebook.com/17263635",
        "externalIdentifierType": "facebookId",
        "@type": "ExternalIdentifier"
      },
      {
        "name": "http://google.com/17263635",
        "externalIdentifierType": "googleId",
        "@type": "ExternalIdentifier"
      }
    ]
  },
  "partyCharacteristic": {
    "type": "Property",
    "value": [
      {
        "name": "hobby",
        "value": [
          "Modern Jazz",
          "Cinema"
        ],
        "valueType": "array",
        "@type": "StringArrayCharacteristic"
      }
    ]
  },
  "individualIdentification": {
    "type": "Property",
    "value": [
      {
        "@type": "IndividualIdentification",
        "identificationType": "passport",
        "identificationId": "EXAMPLE-0001",
        "issuingAuthority": "US Government",
        "issuingDate": "2017-10-22T07:49:25.246Z",
        "validFor": {
          "startDateTime": "2017-10-22T07:49:25.246Z",
          "endDateTime": "2027-10-21T07:49:25.246Z"
        },
        "attachment": {
          "@type": "Attachment",
          "id": "6662326757667",
          "href": "https://serverRoot/tmf-api/document/v5/attachment/6662326757667",
          "attachmentType": "passportCopy",
          "name": "PassportCopy321.pdf",
          "description": "Scanned copy of the passport",
          "mimeType": "application/pdf",
          "url": "http://DocumentManager/321/PassportCopy321.pdf"
        }
      }
    ]
  },
  "taxExemptionCertificate": {
    "type": "Property",
    "value": [
      {
        "@type": "TaxExemptionCertificate",
        "id": "1",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        },
        "certificateNumber": "98765432345",
        "issuingJurisdiction": "USA",
        "taxDefinition": [
          {
            "@type": "TaxDefinitionRef",
            "id": "96",
            "name": "Value Added Tax",
            "taxType": "federalVat"
          }
        ],
        "attachment": {
          "@type": "Attachment",
          "id": "5565734535",
          "href": "https://serverRoot/tmf-api/document/v5/attachment/5565734535",
          "attachmentType": "taxExemptionCertificate",
          "name": "TaxExemptionCertificate-566655.pdf",
          "description": "Electronic version of the tax exemption certificate",
          "mimeType": "application/pdf",
          "url": "https://mycsp.com:8080/DocumentManager/666/TaxExemptionCertificate-566655.pdf"
        }
      }
    ]
  },
  "creditRating": {
    "type": "Property",
    "value": [
      {
        "@type": "CreditRating",
        "creditAgencyName": "Experian",
        "creditAgencyType": "externalAgency",
        "ratingReference": "ref123",
        "ratingScore": 680,
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "employer",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "128",
          "href": "https://serverRoot/tmf-api/party/v5/organization/128",
          "name": "Coffee Do Brazil Fair Trade Marketing Department",
          "@type": "PartyRef",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "contactMedium": {
    "type": "Property",
    "value": [
      {
        "preferred": true,
        "mediumType": "email",
        "validFor": {
          "startDateTime": "2017-03-15T07:49:25.246Z"
        },
        "@type": "EmailContactMedium",
        "emailAddress": "contact@example.com"
      },
      {
        "preferred": false,
        "mediumType": "postalAddress",
        "validFor": {
          "startDateTime": "2017-03-15T07:49:25.246Z"
        },
        "@type": "GeographicAddressContactMedium",
        "city": "Exampletown",
        "country": "USA",
        "postCode": "00000",
        "stateOrProvince": "New Jersey",
        "street1": "1 Example Street"
      }
    ]
  },
  "disability": {
    "type": "Property",
    "value": [
      {
        "disabilityCode": "BLD",
        "disabilityName": "Blind",
        "validFor": {
          "startDateTime": "1967-09-26T07:49:25.246Z"
        }
      }
    ]
  },
  "languageAbility": {
    "type": "Property",
    "value": [
      {
        "languageCode": "FR",
        "languageName": "French",
        "isFavouriteLanguage": true,
        "writingProficiency": "advanced",
        "readingProficiency": "advanced",
        "speakingProficiency": "intermediate",
        "listeningProficiency": "intermediate",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      },
      {
        "languageCode": "SP",
        "languageName": "Spanish",
        "isFavouriteLanguage": false,
        "writingProficiency": "scholar",
        "readingProficiency": "scholar",
        "speakingProficiency": "scholar",
        "listeningProficiency": "scholar",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      }
    ]
  },
  "skill": {
    "type": "Property",
    "value": [
      {
        "skillCode": "SK001",
        "skillName": "marketing",
        "evaluatedLevel": "Advanced",
        "comment": "Ten years experience",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      },
      {
        "skillCode": "SK002",
        "skillName": "Project Management",
        "evaluatedLevel": "newbie",
        "comment": "First work experience",
        "validFor": {
          "startDateTime": "2018-10-22T07:49:25.246Z"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Individual_retrieve_example_response' of the TMF632 Party Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Individual/context.jsonld"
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
