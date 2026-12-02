<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LegalEntity
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **legal person that is a partnership, corporation, or other organization having the capacity to negotiate contracts, assume financial obligations, and pay off debts, organized under the laws of some jurisdiction (FIBO Production 2026Q3 class cmns-org:LegalEntity, 'legal entity'. Attributes derived from the OWL restrictions on this class and its superclasses cmns-org:LegalPerson, cmns-pts:Party, cmns-pts:Agent, cmns-org:FormalOrganization, cmns-org:Organization; FIBO property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LegalEntity'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasLegalName[string]`: specifies the name used to refer to a party in legal communications. GLEIF CDF LegalName. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/hasLegalName](https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/hasLegalName)
- `hasAlternativeLanguageLegalName[array]`: denotes a registered legal name for the entity in an alternative language used in the legal jurisdiction in which the entity is registered. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasAlternativeLanguageLegalName](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasAlternativeLanguageLegalName)
- `hasPreferredTransliteratedLegalName[string]`: denotes a preferred ASCII-transliterated representation of the legal name for the entity. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasPreferredTransliteratedLegalName](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasPreferredTransliteratedLegalName)
- `hasAutomaticallyTransliteratedLegalName[string]`: denotes an auto-generated ASCII-transliterated representation of the legal name for the entity. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasAutomaticallyTransliteratedLegalName](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasAutomaticallyTransliteratedLegalName)
- `hasTradingOrOperationalName[array]`: denotes a 'trading as', 'brand name', 'doing business as', or 'operating under' name currently used by the entity in addition to, but not replacing, the (primary) legal, official registered name. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasTradingOrOperationalName](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasTradingOrOperationalName)
- `hasPriorLegalName[array]`: denotes a primary legal name that was used previously for the entity. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasPriorLegalName](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasPriorLegalName)
- `isIdentifiedBy[array]`: has an identifier that is unique within some context. Holds the LEI (identifierClass fibo-be-le-lei:LegalEntityIdentifier) and other identifiers such as the business register number (fibo-be-le-cb:RegistrationIdentifier, with isRegisteredIn = the GLEIF Registration Authority code) or the BIC. FIBO restriction: cmns-org:LegalPerson min 0 fibo-be-le-lei:LegalEntityIdentifier. Model: [https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy](https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy)
- `hasLegalAddress[object]`: indicates the legal address for the entity, in the jurisdiction in which the entity is established, used for registration purposes with respect to obtaining an LEI. FIBO restriction: cmns-org:LegalEntity exactly 1 fibo-fnd-plc-adr:ConventionalStreetAddress. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalAddress](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalAddress)
  - `hasAddressLine1[string]`: the first line of the street address. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1)
  - `hasAddressLine2[string]`: the second line of the street address. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2)
  - `hasAddressLine3[string]`: the third line of the street address. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3)
  - `hasCityName[string]`: indicates the name of a typically large, permanent, and densely settled place. Model: [https://www.omg.org/spec/Commons/Locations/hasCityName](https://www.omg.org/spec/Commons/Locations/hasCityName)
  - `hasPostalCode[string]`: the postal code of this address as specified by the local postal service. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode)
  - `hasSubdivision[string]`: identifies a country subdivision (state, province, region, etc.) Here: ISO 3166-2 code. Model: [https://www.omg.org/spec/Commons/Locations/hasSubdivision](https://www.omg.org/spec/Commons/Locations/hasSubdivision)
  - `hasCountry[string]`: indicates a country, such as one that is recognized by the United Nations Here: ISO 3166-1 alpha-2 code. Model: [https://www.omg.org/spec/Commons/Locations/hasCountry](https://www.omg.org/spec/Commons/Locations/hasCountry)
- `hasHeadquartersAddress[object]`: indicates the main address at which communications may be delivered for the organization. FIBO restriction: cmns-org:LegalEntity min 0 fibo-fnd-plc-adr:PhysicalAddress. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/hasHeadquartersAddress](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/hasHeadquartersAddress)
  - `hasAddressLine1[string]`: the first line of the street address. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1)
  - `hasAddressLine2[string]`: the second line of the street address. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2)
  - `hasAddressLine3[string]`: the third line of the street address. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3)
  - `hasCityName[string]`: indicates the name of a typically large, permanent, and densely settled place. Model: [https://www.omg.org/spec/Commons/Locations/hasCityName](https://www.omg.org/spec/Commons/Locations/hasCityName)
  - `hasPostalCode[string]`: the postal code of this address as specified by the local postal service. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode)
  - `hasSubdivision[string]`: identifies a country subdivision (state, province, region, etc.) Here: ISO 3166-2 code. Model: [https://www.omg.org/spec/Commons/Locations/hasSubdivision](https://www.omg.org/spec/Commons/Locations/hasSubdivision)
  - `hasCountry[string]`: indicates a country, such as one that is recognized by the United Nations Here: ISO 3166-1 alpha-2 code. Model: [https://www.omg.org/spec/Commons/Locations/hasCountry](https://www.omg.org/spec/Commons/Locations/hasCountry)
- `hasAddress[array]`: indicates a means by which something (in the case of a network address) or some entity may be located or contacted or may receive correspondence. FIBO restriction: cmns-pts:Party min 0 fibo-fnd-plc-adr:PhysicalAddress. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddress](https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddress)
- `hasMailingAddress[array]`: identifies a physical address where an independent party can receive communications, including letters and packages. FIBO restriction: cmns-pts:Party min 0 fibo-fnd-plc-adr:PhysicalAddress. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/hasMailingAddress](https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/hasMailingAddress)
- `isOrganizedIn[string]`: indicates the jurisdiction whose laws a legal entity is organized under. Here: the jurisdiction as ISO 3166-1 alpha-2 or ISO 3166-2 code (GLEIF CDF LegalJurisdiction). FIBO restriction: cmns-org:LegalEntity exactly 1 cmns-rga:Jurisdiction. Model: [https://www.omg.org/spec/Commons/RegulatoryAgencies/isOrganizedIn](https://www.omg.org/spec/Commons/RegulatoryAgencies/isOrganizedIn)
- `isRecognizedIn[array]`: indicates the jurisdiction in which a legal person is considered competent to enter into a contract, conduct business, or participate in other activities, or in which an agreement may be acknowledged and possibly enforceable. Here: ISO 3166-1 alpha-2 or ISO 3166-2 codes. FIBO restriction: cmns-org:LegalPerson some cmns-rga:Jurisdiction; cmns-org:LegalPerson min 0 cmns-rga:Jurisdiction. Model: [https://www.omg.org/spec/Commons/RegulatoryAgencies/isRecognizedIn](https://www.omg.org/spec/Commons/RegulatoryAgencies/isRecognizedIn)
- `isDomiciledIn[string]`: indicates the principal place where an entity conducts business within some country, such as where its headquarters is located. Here: ISO 3166-1 alpha-2 or ISO 3166-2 code. FIBO restriction: cmns-org:FormalOrganization min 0 cmns-loc:GeopoliticalEntity. Model: [https://www.omg.org/spec/Commons/Organizations/isDomiciledIn](https://www.omg.org/spec/Commons/Organizations/isDomiciledIn)
- `hasLegalForm[object]`: indicates the nature of the entity as defined from a legal or regulatory perspective in a given jurisdiction. FIBO restriction: cmns-org:LegalEntity max 1 fibo-be-le-lei:EntityLegalForm. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalForm](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalForm)
  - `hasTag[string]`: associates unique combination of alphanumeric characters corresponding to a designator for something Here: the ISO 20275 Entity Legal Form (ELF) code. Model: [https://www.omg.org/spec/Commons/Designators/hasTag](https://www.omg.org/spec/Commons/Designators/hasTag)
  - `hasTextualName[string]`: associates a name, reference name, or appellation with an individual concept. Model: [https://www.omg.org/spec/Commons/Designators/hasTextualName](https://www.omg.org/spec/Commons/Designators/hasTextualName)
  - `hasTransliteratedName[string]`: a transliterated (i.e., in Latin or Romanized ASCII) representation of a name for the entity. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasTransliteratedName](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasTransliteratedName)
  - `hasLegalFormAbbreviation[string]`: the precise abbreviation for the entity legal form as defined in the jurisdiction in which it is registered, for example LLC, LLP, Ltd, PLC, Corp. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalFormAbbreviation](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalFormAbbreviation)
  - `hasTransliteratedLegalFormAbbreviation[string]`: a transliterated (i.e., in Latin or Romanized ASCII) representation of the abbreviation for the entity legal form. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasTransliteratedLegalFormAbbreviation](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasTransliteratedLegalFormAbbreviation)
- `hasEntityStatus[string]`: indicates the status of the entity (i.e., active, inactive). Values: FIBO individuals of fibo-fbc-fct-breg:EntityStatus as compact IRIs: fibo-fbc-fct-breg:ActiveStatus (active status, GLEIF code ACTIVE); fibo-fbc-fct-breg:InactiveStatus (inactive status, GLEIF code INACTIVE). FIBO restriction: cmns-org:LegalEntity max 1 fibo-fbc-fct-breg:EntityStatus. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityStatus](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityStatus)
- `hasEntityExpirationDate[date-time]`: indicates the date on which an entity ceases(d) to exist. FIBO restriction: cmns-org:LegalEntity max 1 cmns-dt:CombinedDateTime. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityExpirationDate](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityExpirationDate)
- `hasEntityExpirationReason[string]`: indicates the reason that an entity ceased to exist (i.e., disolved, merged with another entity, etc.). Values: FIBO individuals of fibo-fbc-fct-breg:EntityExpirationReason as compact IRIs: fibo-fbc-fct-breg:EntityExpirationReasonCorporateAction (entity expiration reason - corporate action, GLEIF code CORPORATE_ACTION); fibo-fbc-fct-breg:EntityExpirationReasonDissolved (entity expiration reason - disolved, GLEIF code DISSOLVED); fibo-fbc-fct-breg:EntityExpirationReasonOther (entity expiration reason - other, GLEIF code OTHER). FIBO restriction: cmns-org:LegalEntity max 1 fibo-fbc-fct-breg:EntityExpirationReason. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityExpirationReason](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityExpirationReason)
- `hasDateOfIncorporation[date]`: indicates the formal date of incorporation as stated in filing documents. GLEIF CDF EntityCreationDate. (no restriction; FIBO property without domain (BE/LegalEntities/CorporateBodies), added for the GLEIF entity creation date.). Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/hasDateOfIncorporation](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/hasDateOfIncorporation)
- `isClassifiedBy[array]`: is systematically grouped based on characteristics by. Industry classifications (NAICS, SIC or other industry sector classifier codes). FIBO restriction: cmns-org:LegalEntity min 0 fibo-fbc-fct-breg:NorthAmericanIndustryClassificationSystemCode; cmns-org:LegalEntity min 0 fibo-fnd-arr-cls:IndustrySectorClassifier; cmns-org:LegalEntity min 0 fibo-fbc-fct-breg:StandardIndustrialClassificationCode; cmns-org:FormalOrganization min 0 fibo-fbc-fct-breg:NorthAmericanIndustryClassificationSystemCode; cmns-org:FormalOrganization min 0 fibo-fbc-fct-breg:StandardIndustrialClassificationCode. Model: [https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy](https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy)
- `precedes[array]`: associates based on prior spatial or temporal proximity; occurs before in a logical order or sequence. Points to successor LegalEntity entities (GLEIF CDF SuccessorEntity). FIBO restriction: cmns-org:LegalEntity min 0 cmns-org:LegalEntity. Model: [https://www.omg.org/spec/Commons/DatesAndTimes/precedes](https://www.omg.org/spec/Commons/DatesAndTimes/precedes)
- `isDirectlyConsolidatedBy[uri]`: indicates that the entity considered the 'end node' or consolidating entity (parent) fully consolidates the accounting of the 'start node' (child) per the accounting rules specified, and is the closest consolidating entity to that child in any applicable ownership hierarchy. GLEIF Level 2 direct parent (IS_DIRECTLY_CONSOLIDATED_BY). Points to a LegalEntity; the RelationshipRecord entity carries the details. (no restriction; FIBO LEI property (range LegalEntity, no domain), added for GLEIF Level 2 data.). Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isDirectlyConsolidatedBy](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isDirectlyConsolidatedBy)
- `isUltimatelyConsolidatedBy[uri]`: indicates that the entity considered the 'end node' or consolidating entity (parent) fully consolidates the accounting of the 'start node' (child) per the accounting rules specified, and is the most distant consolidating entity to that child in any applicable ownership hierarchy. GLEIF Level 2 ultimate parent (IS_ULTIMATELY_CONSOLIDATED_BY). Points to a LegalEntity. (no restriction; FIBO LEI property (range LegalEntity, no domain), added for GLEIF Level 2 data.). Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isUltimatelyConsolidatedBy](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isUltimatelyConsolidatedBy)
- `isInternationalBranchOf[uri]`: indicates that the entity considered the 'start node' or consolidated entity (child) is an international subsidiary of the 'end node' (parent) in the jurisdiction of the child. GLEIF IS_INTERNATIONAL_BRANCH_OF. Points to a LegalEntity. (no restriction; FIBO LEI property (range LegalEntity, no domain), added for GLEIF data.). Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isInternationalBranchOf](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isInternationalBranchOf)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasLegalAddress`
- `id`
- `isOrganizedIn`
- `isRecognizedIn`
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
LegalEntity:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - LegalEntity
      description: NGSI-LD Entity type. It must be equal to 'LegalEntity'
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
    hasLegalName:
      type: string
      description: 'specifies the name used to refer to a party in legal communications. GLEIF CDF LegalName. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/hasLegalName
    hasAlternativeLanguageLegalName:
      type: array
      items:
        type: string
      description: 'denotes a registered legal name for the entity in an alternative language used in the legal jurisdiction in which the entity is registered. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasAlternativeLanguageLegalName
    hasPreferredTransliteratedLegalName:
      type: string
      description: 'denotes a preferred ASCII-transliterated representation of the legal name for the entity. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasPreferredTransliteratedLegalName
    hasAutomaticallyTransliteratedLegalName:
      type: string
      description: 'denotes an auto-generated ASCII-transliterated representation of the legal name for the entity. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasAutomaticallyTransliteratedLegalName
    hasTradingOrOperationalName:
      type: array
      items:
        type: string
      description: 'denotes a ''trading as'', ''brand name'', ''doing business as'', or ''operating under'' name currently used by the entity in addition to, but not replacing, the (primary) legal, official registered name. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasTradingOrOperationalName
    hasPriorLegalName:
      type: array
      items:
        type: string
      description: 'denotes a primary legal name that was used previously for the entity. FIBO restriction on cmns-dsg:hasTextualName, of which this is a FIBO sub-property: cmns-pts:Agent min 0 cmns-txt:Text.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasPriorLegalName
    isIdentifiedBy:
      type: array
      items:
        type: object
        required:
        - hasTag
        description: 'FIBO / OMG Commons identifier (cmns-id:Identifier and its subclasses), nested. FIBO pattern: the identifier is an individual of its class whose code is given by cmns-dsg:hasTag and which cmns-id:identifies the thing.'
        properties:
          identifierClass:
            type: string
            enum:
            - fibo-be-le-lei:LegalEntityIdentifier
            - fibo-be-le-cb:RegistrationIdentifier
            - fibo-fbc-fct-breg:BusinessRegisterIdentifier
            - fibo-fbc-fct-fse:BusinessIdentifierCode
            - fibo-be-le-fbo:ValueAddedTaxIdentificationNumber
            - fibo-fnd-pty-pty:TaxIdentifier
            - fibo-sec-sec-id:InternationalSecuritiesIdentificationNumber
            - fibo-fbc-fi-fi:FinancialInstrumentIdentifier
            - fibo-fbc-pas-caa:AccountIdentifier
            - cmns-id:Identifier
            description: 'Not a FIBO term (Smart Data Models addition, stands for rdf:type): the FIBO/Commons class of the identifier: fibo-be-le-lei:LegalEntityIdentifier (legal entity identifier); fibo-be-le-cb:RegistrationIdentifier (registration identifier); fibo-fbc-fct-breg:BusinessRegisterIdentifier (business register identifier); fibo-fbc-fct-fse:BusinessIdentifierCode (business identifier code); fibo-be-le-fbo:ValueAddedTaxIdentificationNumber (value-added tax identification number); fibo-fnd-pty-pty:TaxIdentifier (tax identifier); fibo-sec-sec-id:InternationalSecuritiesIdentificationNumber (international securities identification number); fibo-fbc-fi-fi:FinancialInstrumentIdentifier (financial instrument identifier); fibo-fbc-pas-caa:AccountIdentifier (account identifier); cmns-id:Identifier (identifier).'
          hasTag:
            type: string
            description: 'associates unique combination of alphanumeric characters corresponding to a designator for something Here: the identifier code itself (e.g. the 20-character LEI, the ISIN, the register number).'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Designators/hasTag
          isRegisteredIn:
            type: string
            description: 'indicates the registry that something is registered in Here: the registry, given by its GLEIF Registration Authorities List code (e.g. RA000304) or name.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/RegistrationAuthorities/isRegisteredIn
          identifies:
            type: string
            format: uri
            description: 'recognizes or establishes identity within some context Here: the NGSI-LD id of the identified entity, when it is in the same system.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Identifiers/identifies
      description: 'has an identifier that is unique within some context. Holds the LEI (identifierClass fibo-be-le-lei:LegalEntityIdentifier) and other identifiers such as the business register number (fibo-be-le-cb:RegistrationIdentifier, with isRegisteredIn = the GLEIF Registration Authority code) or the BIC. FIBO restriction: cmns-org:LegalPerson min 0 fibo-be-le-lei:LegalEntityIdentifier.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy
    hasLegalAddress:
      type: object
      description: 'indicates the legal address for the entity, in the jurisdiction in which the entity is established, used for registration purposes with respect to obtaining an LEI. FIBO restriction: cmns-org:LegalEntity exactly 1 fibo-fnd-plc-adr:ConventionalStreetAddress.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalAddress
      properties:
        hasAddressLine1:
          type: string
          description: the first line of the street address
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1
        hasAddressLine2:
          type: string
          description: the second line of the street address
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2
        hasAddressLine3:
          type: string
          description: the third line of the street address
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3
        hasCityName:
          type: string
          description: indicates the name of a typically large, permanent, and densely settled place
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Locations/hasCityName
        hasPostalCode:
          type: string
          description: the postal code of this address as specified by the local postal service
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode
        hasSubdivision:
          type: string
          pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
          description: 'identifies a country subdivision (state, province, region, etc.) Here: ISO 3166-2 code.'
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Locations/hasSubdivision
        hasCountry:
          type: string
          pattern: ^[A-Z]{2}$
          description: 'indicates a country, such as one that is recognized by the United Nations Here: ISO 3166-1 alpha-2 code.'
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Locations/hasCountry
    hasHeadquartersAddress:
      type: object
      description: 'indicates the main address at which communications may be delivered for the organization. FIBO restriction: cmns-org:LegalEntity min 0 fibo-fnd-plc-adr:PhysicalAddress.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/FormalBusinessOrganizations/hasHeadquartersAddress
      properties:
        hasAddressLine1:
          type: string
          description: the first line of the street address
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1
        hasAddressLine2:
          type: string
          description: the second line of the street address
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2
        hasAddressLine3:
          type: string
          description: the third line of the street address
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3
        hasCityName:
          type: string
          description: indicates the name of a typically large, permanent, and densely settled place
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Locations/hasCityName
        hasPostalCode:
          type: string
          description: the postal code of this address as specified by the local postal service
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode
        hasSubdivision:
          type: string
          pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
          description: 'identifies a country subdivision (state, province, region, etc.) Here: ISO 3166-2 code.'
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Locations/hasSubdivision
        hasCountry:
          type: string
          pattern: ^[A-Z]{2}$
          description: 'indicates a country, such as one that is recognized by the United Nations Here: ISO 3166-1 alpha-2 code.'
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Locations/hasCountry
    hasAddress:
      type: array
      items:
        type: object
        description: FIBO fibo-fnd-plc-adr:ConventionalStreetAddress / PhysicalAddress, nested. Properties from the restrictions of PhysicalAddress (hasCityName, hasCountry, hasSubdivision, hasIndividualPostcode) and the address lines used in FIBO's own examples. Countries and subdivisions are ISO 3166-1 alpha-2 / ISO 3166-2 codes (FIBO links LCC individuals).
        properties:
          hasAddressLine1:
            type: string
            description: the first line of the street address
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1
          hasAddressLine2:
            type: string
            description: the second line of the street address
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2
          hasAddressLine3:
            type: string
            description: the third line of the street address
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3
          hasCityName:
            type: string
            description: indicates the name of a typically large, permanent, and densely settled place
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Locations/hasCityName
          hasPostalCode:
            type: string
            description: the postal code of this address as specified by the local postal service
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode
          hasSubdivision:
            type: string
            pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
            description: 'identifies a country subdivision (state, province, region, etc.) Here: ISO 3166-2 code.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Locations/hasSubdivision
          hasCountry:
            type: string
            pattern: ^[A-Z]{2}$
            description: 'indicates a country, such as one that is recognized by the United Nations Here: ISO 3166-1 alpha-2 code.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Locations/hasCountry
      description: 'indicates a means by which something (in the case of a network address) or some entity may be located or contacted or may receive correspondence. FIBO restriction: cmns-pts:Party min 0 fibo-fnd-plc-adr:PhysicalAddress.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddress
    hasMailingAddress:
      type: array
      items:
        type: object
        description: FIBO fibo-fnd-plc-adr:ConventionalStreetAddress / PhysicalAddress, nested. Properties from the restrictions of PhysicalAddress (hasCityName, hasCountry, hasSubdivision, hasIndividualPostcode) and the address lines used in FIBO's own examples. Countries and subdivisions are ISO 3166-1 alpha-2 / ISO 3166-2 codes (FIBO links LCC individuals).
        properties:
          hasAddressLine1:
            type: string
            description: the first line of the street address
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine1
          hasAddressLine2:
            type: string
            description: the second line of the street address
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine2
          hasAddressLine3:
            type: string
            description: the third line of the street address
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasAddressLine3
          hasCityName:
            type: string
            description: indicates the name of a typically large, permanent, and densely settled place
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Locations/hasCityName
          hasPostalCode:
            type: string
            description: the postal code of this address as specified by the local postal service
            x-ngsi:
              model: https://spec.edmcouncil.org/fibo/ontology/FND/Places/Addresses/hasPostalCode
          hasSubdivision:
            type: string
            pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
            description: 'identifies a country subdivision (state, province, region, etc.) Here: ISO 3166-2 code.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Locations/hasSubdivision
          hasCountry:
            type: string
            pattern: ^[A-Z]{2}$
            description: 'indicates a country, such as one that is recognized by the United Nations Here: ISO 3166-1 alpha-2 code.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Locations/hasCountry
      description: 'identifies a physical address where an independent party can receive communications, including letters and packages. FIBO restriction: cmns-pts:Party min 0 fibo-fnd-plc-adr:PhysicalAddress.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Parties/Parties/hasMailingAddress
    isOrganizedIn:
      type: string
      pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
      description: 'indicates the jurisdiction whose laws a legal entity is organized under. Here: the jurisdiction as ISO 3166-1 alpha-2 or ISO 3166-2 code (GLEIF CDF LegalJurisdiction). FIBO restriction: cmns-org:LegalEntity exactly 1 cmns-rga:Jurisdiction.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/RegulatoryAgencies/isOrganizedIn
    isRecognizedIn:
      type: array
      items:
        type: string
        pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
      description: 'indicates the jurisdiction in which a legal person is considered competent to enter into a contract, conduct business, or participate in other activities, or in which an agreement may be acknowledged and possibly enforceable. Here: ISO 3166-1 alpha-2 or ISO 3166-2 codes. FIBO restriction: cmns-org:LegalPerson some cmns-rga:Jurisdiction; cmns-org:LegalPerson min 0 cmns-rga:Jurisdiction.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/RegulatoryAgencies/isRecognizedIn
    isDomiciledIn:
      type: string
      pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
      description: 'indicates the principal place where an entity conducts business within some country, such as where its headquarters is located. Here: ISO 3166-1 alpha-2 or ISO 3166-2 code. FIBO restriction: cmns-org:FormalOrganization min 0 cmns-loc:GeopoliticalEntity.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Organizations/isDomiciledIn
    hasLegalForm:
      type: object
      description: 'indicates the nature of the entity as defined from a legal or regulatory perspective in a given jurisdiction. FIBO restriction: cmns-org:LegalEntity max 1 fibo-be-le-lei:EntityLegalForm.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalForm
      properties:
        hasTag:
          type: string
          pattern: ^[A-Z0-9]{4}$
          description: 'associates unique combination of alphanumeric characters corresponding to a designator for something Here: the ISO 20275 Entity Legal Form (ELF) code.'
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Designators/hasTag
        hasTextualName:
          type: string
          description: associates a name, reference name, or appellation with an individual concept
          x-ngsi:
            model: https://www.omg.org/spec/Commons/Designators/hasTextualName
        hasTransliteratedName:
          type: string
          description: a transliterated (i.e., in Latin or Romanized ASCII) representation of a name for the entity
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasTransliteratedName
        hasLegalFormAbbreviation:
          type: string
          description: the precise abbreviation for the entity legal form as defined in the jurisdiction in which it is registered, for example LLC, LLP, Ltd, PLC, Corp.
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasLegalFormAbbreviation
        hasTransliteratedLegalFormAbbreviation:
          type: string
          description: a transliterated (i.e., in Latin or Romanized ASCII) representation of the abbreviation for the entity legal form
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/hasTransliteratedLegalFormAbbreviation
    hasEntityStatus:
      type: string
      enum:
      - fibo-fbc-fct-breg:ActiveStatus
      - fibo-fbc-fct-breg:InactiveStatus
      description: 'indicates the status of the entity (i.e., active, inactive). Values: FIBO individuals of fibo-fbc-fct-breg:EntityStatus as compact IRIs: fibo-fbc-fct-breg:ActiveStatus (active status, GLEIF code ACTIVE); fibo-fbc-fct-breg:InactiveStatus (inactive status, GLEIF code INACTIVE). FIBO restriction: cmns-org:LegalEntity max 1 fibo-fbc-fct-breg:EntityStatus.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityStatus
    hasEntityExpirationDate:
      type: string
      format: date-time
      description: 'indicates the date on which an entity ceases(d) to exist. FIBO restriction: cmns-org:LegalEntity max 1 cmns-dt:CombinedDateTime.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityExpirationDate
    hasEntityExpirationReason:
      type: string
      enum:
      - fibo-fbc-fct-breg:EntityExpirationReasonCorporateAction
      - fibo-fbc-fct-breg:EntityExpirationReasonDissolved
      - fibo-fbc-fct-breg:EntityExpirationReasonOther
      description: 'indicates the reason that an entity ceased to exist (i.e., disolved, merged with another entity, etc.). Values: FIBO individuals of fibo-fbc-fct-breg:EntityExpirationReason as compact IRIs: fibo-fbc-fct-breg:EntityExpirationReasonCorporateAction (entity expiration reason - corporate action, GLEIF code CORPORATE_ACTION); fibo-fbc-fct-breg:EntityExpirationReasonDissolved (entity expiration reason - disolved, GLEIF code DISSOLVED); fibo-fbc-fct-breg:EntityExpirationReasonOther (entity expiration reason - other, GLEIF code OTHER). FIBO restriction: cmns-org:LegalEntity max 1 fibo-fbc-fct-breg:EntityExpirationReason.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasEntityExpirationReason
    hasDateOfIncorporation:
      type: string
      format: date
      description: indicates the formal date of incorporation as stated in filing documents. GLEIF CDF EntityCreationDate. (no restriction; FIBO property without domain (BE/LegalEntities/CorporateBodies), added for the GLEIF entity creation date.)
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/hasDateOfIncorporation
    isClassifiedBy:
      type: array
      items:
        type: object
        required:
        - hasTag
        description: 'OMG Commons cmns-cls:Classifier (and FIBO subclasses), nested: a code from a classification scheme.'
        properties:
          classifierClass:
            type: string
            description: 'Not a FIBO term (Smart Data Models addition, stands for rdf:type): the FIBO class of the classifier as a compact IRI, e.g. fibo-fbc-fct-breg:NorthAmericanIndustryClassificationSystemCode, fibo-sec-sec-cls:FinancialInstrumentClassifier (ISO 10962 CFI), fibo-loan-ln-ln:LenderLienPosition.'
          hasTag:
            type: string
            description: 'associates unique combination of alphanumeric characters corresponding to a designator for something Here: the code, or the FIBO individual (compact IRI) when FIBO enumerates the values.'
            x-ngsi:
              model: https://www.omg.org/spec/Commons/Designators/hasTag
      description: 'is systematically grouped based on characteristics by. Industry classifications (NAICS, SIC or other industry sector classifier codes). FIBO restriction: cmns-org:LegalEntity min 0 fibo-fbc-fct-breg:NorthAmericanIndustryClassificationSystemCode; cmns-org:LegalEntity min 0 fibo-fnd-arr-cls:IndustrySectorClassifier; cmns-org:LegalEntity min 0 fibo-fbc-fct-breg:StandardIndustrialClassificationCode; cmns-org:FormalOrganization min 0 fibo-fbc-fct-breg:NorthAmericanIndustryClassificationSystemCode; cmns-org:FormalOrganization min 0 fibo-fbc-fct-breg:StandardIndustrialClassificationCode.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy
    precedes:
      type: array
      items:
        type: string
        format: uri
      description: 'associates based on prior spatial or temporal proximity; occurs before in a logical order or sequence. Points to successor LegalEntity entities (GLEIF CDF SuccessorEntity). FIBO restriction: cmns-org:LegalEntity min 0 cmns-org:LegalEntity.'
      x-ngsi:
        type: Relationship
        model: https://www.omg.org/spec/Commons/DatesAndTimes/precedes
    isDirectlyConsolidatedBy:
      type: string
      format: uri
      description: indicates that the entity considered the 'end node' or consolidating entity (parent) fully consolidates the accounting of the 'start node' (child) per the accounting rules specified, and is the closest consolidating entity to that child in any applicable ownership hierarchy. GLEIF Level 2 direct parent (IS_DIRECTLY_CONSOLIDATED_BY). Points to a LegalEntity; the RelationshipRecord entity carries the details. (no restriction; FIBO LEI property (range LegalEntity, no domain), added for GLEIF Level 2 data.)
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isDirectlyConsolidatedBy
    isUltimatelyConsolidatedBy:
      type: string
      format: uri
      description: indicates that the entity considered the 'end node' or consolidating entity (parent) fully consolidates the accounting of the 'start node' (child) per the accounting rules specified, and is the most distant consolidating entity to that child in any applicable ownership hierarchy. GLEIF Level 2 ultimate parent (IS_ULTIMATELY_CONSOLIDATED_BY). Points to a LegalEntity. (no restriction; FIBO LEI property (range LegalEntity, no domain), added for GLEIF Level 2 data.)
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isUltimatelyConsolidatedBy
    isInternationalBranchOf:
      type: string
      format: uri
      description: indicates that the entity considered the 'start node' or consolidated entity (child) is an international subsidiary of the 'end node' (parent) in the jurisdiction of the child. GLEIF IS_INTERNATIONAL_BRANCH_OF. Points to a LegalEntity. (no restriction; FIBO LEI property (range LegalEntity, no domain), added for GLEIF data.)
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/LEIEntities/isInternationalBranchOf
  type: object
  description: legal person that is a partnership, corporation, or other organization having the capacity to negotiate contracts, assume financial obligations, and pay off debts, organized under the laws of some jurisdiction (FIBO Production 2026Q3 class cmns-org:LegalEntity, 'legal entity'. Attributes derived from the OWL restrictions on this class and its superclasses cmns-org:LegalPerson, cmns-pts:Party, cmns-pts:Agent, cmns-org:FormalOrganization, cmns-org:Organization; FIBO property names verbatim.)
  required:
  - id
  - type
  - hasLegalAddress
  - isOrganizedIn
  - isRecognizedIn
  x-version: 0.0.1
  x-model-tags: FIBO,EDMCouncil,Finance,LegalEntity,LEI,GLEIF
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/LegalEntity/schema.json
  x-license-url: https://spdx.org/licenses/MIT.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### LegalEntity NGSI-v2 key-values Example

Here is an example of a LegalEntity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45",
  "type": "LegalEntity",
  "hasLegalName": "Siemens Healthineers AG",
  "isIdentifiedBy": [
    {
      "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
      "hasTag": "529900QBVWXMWANH7H45"
    },
    {
      "identifierClass": "fibo-be-le-cb:RegistrationIdentifier",
      "hasTag": "HRB 237558",
      "isRegisteredIn": "RA000304"
    },
    {
      "identifierClass": "fibo-fbc-fct-fse:BusinessIdentifierCode",
      "hasTag": "SIHCDE8EXXX"
    }
  ],
  "hasLegalAddress": {
    "hasAddressLine1": "n.a",
    "hasCityName": "München",
    "hasPostalCode": "80331",
    "hasSubdivision": "DE-BY",
    "hasCountry": "DE"
  },
  "hasHeadquartersAddress": {
    "hasAddressLine1": "Siemensstr. 3",
    "hasCityName": "Forchheim",
    "hasPostalCode": "91301",
    "hasSubdivision": "DE-BY",
    "hasCountry": "DE"
  },
  "isOrganizedIn": "DE",
  "isRecognizedIn": [
    "DE"
  ],
  "hasLegalForm": {
    "hasTag": "6QQB",
    "hasTextualName": "Aktiengesellschaft",
    "hasLegalFormAbbreviation": "AG"
  },
  "hasEntityStatus": "fibo-fbc-fct-breg:ActiveStatus",
  "hasDateOfIncorporation": "2017-12-12",
  "isDirectlyConsolidatedBy": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32",
  "isUltimatelyConsolidatedBy": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32",
  "source": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). ELF code 6QQB = German Aktiengesellschaft (ISO 20275 ELF code list). hasDateOfIncorporation is GLEIF EntityCreationDate 2017-12-11T23:00:00Z, i.e. 2017-12-12 in German local time. The legal address line 'n.a' is as published by GLEIF."
}
```

</details>

#### LegalEntity NGSI-v2 normalized Example

Here is an example of a LegalEntity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45",
  "type": "LegalEntity",
  "hasLegalName": {
    "type": "Text",
    "value": "Siemens Healthineers AG"
  },
  "isIdentifiedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
        "hasTag": "529900QBVWXMWANH7H45"
      },
      {
        "identifierClass": "fibo-be-le-cb:RegistrationIdentifier",
        "hasTag": "HRB 237558",
        "isRegisteredIn": "RA000304"
      },
      {
        "identifierClass": "fibo-fbc-fct-fse:BusinessIdentifierCode",
        "hasTag": "SIHCDE8EXXX"
      }
    ]
  },
  "hasLegalAddress": {
    "type": "StructuredValue",
    "value": {
      "hasAddressLine1": "n.a",
      "hasCityName": "München",
      "hasPostalCode": "80331",
      "hasSubdivision": "DE-BY",
      "hasCountry": "DE"
    }
  },
  "hasHeadquartersAddress": {
    "type": "StructuredValue",
    "value": {
      "hasAddressLine1": "Siemensstr. 3",
      "hasCityName": "Forchheim",
      "hasPostalCode": "91301",
      "hasSubdivision": "DE-BY",
      "hasCountry": "DE"
    }
  },
  "isOrganizedIn": {
    "type": "Text",
    "value": "DE"
  },
  "isRecognizedIn": {
    "type": "StructuredValue",
    "value": [
      "DE"
    ]
  },
  "hasLegalForm": {
    "type": "StructuredValue",
    "value": {
      "hasTag": "6QQB",
      "hasTextualName": "Aktiengesellschaft",
      "hasLegalFormAbbreviation": "AG"
    }
  },
  "hasEntityStatus": {
    "type": "Text",
    "value": "fibo-fbc-fct-breg:ActiveStatus"
  },
  "hasDateOfIncorporation": {
    "type": "DateTime",
    "value": "2017-12-12"
  },
  "isDirectlyConsolidatedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32"
  },
  "isUltimatelyConsolidatedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32"
  },
  "source": {
    "type": "Text",
    "value": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). ELF code 6QQB = German Aktiengesellschaft (ISO 20275 ELF code list). hasDateOfIncorporation is GLEIF EntityCreationDate 2017-12-11T23:00:00Z, i.e. 2017-12-12 in German local time. The legal address line 'n.a' is as published by GLEIF."
  }
}
```

</details>

#### LegalEntity NGSI-LD key-values Example

Here is an example of a LegalEntity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45",
  "type": "LegalEntity",
  "hasLegalName": "Siemens Healthineers AG",
  "isIdentifiedBy": [
    {
      "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
      "hasTag": "529900QBVWXMWANH7H45"
    },
    {
      "identifierClass": "fibo-be-le-cb:RegistrationIdentifier",
      "hasTag": "HRB 237558",
      "isRegisteredIn": "RA000304"
    },
    {
      "identifierClass": "fibo-fbc-fct-fse:BusinessIdentifierCode",
      "hasTag": "SIHCDE8EXXX"
    }
  ],
  "hasLegalAddress": {
    "hasAddressLine1": "n.a",
    "hasCityName": "München",
    "hasPostalCode": "80331",
    "hasSubdivision": "DE-BY",
    "hasCountry": "DE"
  },
  "hasHeadquartersAddress": {
    "hasAddressLine1": "Siemensstr. 3",
    "hasCityName": "Forchheim",
    "hasPostalCode": "91301",
    "hasSubdivision": "DE-BY",
    "hasCountry": "DE"
  },
  "isOrganizedIn": "DE",
  "isRecognizedIn": [
    "DE"
  ],
  "hasLegalForm": {
    "hasTag": "6QQB",
    "hasTextualName": "Aktiengesellschaft",
    "hasLegalFormAbbreviation": "AG"
  },
  "hasEntityStatus": "fibo-fbc-fct-breg:ActiveStatus",
  "hasDateOfIncorporation": "2017-12-12",
  "isDirectlyConsolidatedBy": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32",
  "isUltimatelyConsolidatedBy": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32",
  "source": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). ELF code 6QQB = German Aktiengesellschaft (ISO 20275 ELF code list). hasDateOfIncorporation is GLEIF EntityCreationDate 2017-12-11T23:00:00Z, i.e. 2017-12-12 in German local time. The legal address line 'n.a' is as published by GLEIF.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/LegalEntity/context.jsonld"
  ]
}
```

</details>

#### LegalEntity NGSI-LD normalized Example

Here is an example of a LegalEntity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45",
  "type": "LegalEntity",
  "hasLegalName": {
    "type": "Property",
    "value": "Siemens Healthineers AG"
  },
  "isIdentifiedBy": {
    "type": "Property",
    "value": [
      {
        "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
        "hasTag": "529900QBVWXMWANH7H45"
      },
      {
        "identifierClass": "fibo-be-le-cb:RegistrationIdentifier",
        "hasTag": "HRB 237558",
        "isRegisteredIn": "RA000304"
      },
      {
        "identifierClass": "fibo-fbc-fct-fse:BusinessIdentifierCode",
        "hasTag": "SIHCDE8EXXX"
      }
    ]
  },
  "hasLegalAddress": {
    "type": "Property",
    "value": {
      "hasAddressLine1": "n.a",
      "hasCityName": "München",
      "hasPostalCode": "80331",
      "hasSubdivision": "DE-BY",
      "hasCountry": "DE"
    }
  },
  "hasHeadquartersAddress": {
    "type": "Property",
    "value": {
      "hasAddressLine1": "Siemensstr. 3",
      "hasCityName": "Forchheim",
      "hasPostalCode": "91301",
      "hasSubdivision": "DE-BY",
      "hasCountry": "DE"
    }
  },
  "isOrganizedIn": {
    "type": "Property",
    "value": "DE"
  },
  "isRecognizedIn": {
    "type": "Property",
    "value": [
      "DE"
    ]
  },
  "hasLegalForm": {
    "type": "Property",
    "value": {
      "hasTag": "6QQB",
      "hasTextualName": "Aktiengesellschaft",
      "hasLegalFormAbbreviation": "AG"
    }
  },
  "hasEntityStatus": {
    "type": "Property",
    "value": "fibo-fbc-fct-breg:ActiveStatus"
  },
  "hasDateOfIncorporation": {
    "type": "Property",
    "value": "2017-12-12"
  },
  "isDirectlyConsolidatedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32"
  },
  "isUltimatelyConsolidatedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:W38RGI023J3WT1HWRP32"
  },
  "source": {
    "type": "Property",
    "value": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). ELF code 6QQB = German Aktiengesellschaft (ISO 20275 ELF code list). hasDateOfIncorporation is GLEIF EntityCreationDate 2017-12-11T23:00:00Z, i.e. 2017-12-12 in German local time. The legal address line 'n.a' is as published by GLEIF."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/LegalEntity/context.jsonld"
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
