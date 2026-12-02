<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: LegalEntityIdentifierRegistryEntry
==========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **entry in a legal entity identifier registry that conforms to ISO 17442 and the Global Legal Entity Identifier Foundation (GLEIF) Common Data Format (CDF) (FIBO Production 2026Q3 class fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry, 'legal entity identifier registry entry'. Attributes derived from the OWL restrictions on this class and its superclasses fibo-fbc-fct-breg:BusinessRegistryEntry, cmns-ra:RegistryEntry, cmns-col:Constituent; FIBO property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'LegalEntityIdentifierRegistryEntry'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `comprises[object]`: includes, consists of, or contains, especially within a particular scope. Here: the legal entity identifier (identifierClass fibo-be-le-lei:LegalEntityIdentifier, hasTag = the LEI, identifies = the LegalEntity). FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry some fibo-be-le-lei:LegalEntityIdentifier; fibo-fbc-fct-breg:BusinessRegistryEntry some fibo-be-le-cb:RegistrationIdentifier; cmns-ra:RegistryEntry min 0 cmns-ra:RegisteredIdentifier. Model: [https://www.omg.org/spec/Commons/Collections/comprises](https://www.omg.org/spec/Commons/Collections/comprises)
  - `identifierClass[string]`: Not a FIBO term (Smart Data Models addition, stands for rdf:type): the FIBO/Commons class of the identifier: fibo-be-le-lei:LegalEntityIdentifier (legal entity identifier); fibo-be-le-cb:RegistrationIdentifier (registration identifier); fibo-fbc-fct-breg:BusinessRegisterIdentifier (business register identifier); fibo-fbc-fct-fse:BusinessIdentifierCode (business identifier code); fibo-be-le-fbo:ValueAddedTaxIdentificationNumber (value-added tax identification number); fibo-fnd-pty-pty:TaxIdentifier (tax identifier); fibo-sec-sec-id:InternationalSecuritiesIdentificationNumber (international securities identification number); fibo-fbc-fi-fi:FinancialInstrumentIdentifier (financial instrument identifier); fibo-fbc-pas-caa:AccountIdentifier (account identifier); cmns-id:Identifier (identifier).
  - `hasTag[string]`: associates unique combination of alphanumeric characters corresponding to a designator for something Here: the identifier code itself (e.g. the 20-character LEI, the ISIN, the register number). Model: [https://www.omg.org/spec/Commons/Designators/hasTag](https://www.omg.org/spec/Commons/Designators/hasTag)
  - `isRegisteredIn[string]`: indicates the registry that something is registered in Here: the registry, given by its GLEIF Registration Authorities List code (e.g. RA000304) or name. Model: [https://www.omg.org/spec/Commons/RegistrationAuthorities/isRegisteredIn](https://www.omg.org/spec/Commons/RegistrationAuthorities/isRegisteredIn)
  - `identifies[uri]`: recognizes or establishes identity within some context Here: the NGSI-LD id of the identified entity, when it is in the same system. Model: [https://www.omg.org/spec/Commons/Identifiers/identifies](https://www.omg.org/spec/Commons/Identifiers/identifies)
- `hasRegistrationStatus[string]`: indicates the status of a specific registration, such as for an identifier or license. Values: FIBO individuals of fibo-fbc-fct-breg:RegistrationStatus as compact IRIs: fibo-fbc-fct-breg:AnnulledStatus (annulled status, GLEIF code ANNULLED); fibo-fbc-fct-breg:CancelledStatus (cancelled status, GLEIF code CANCELLED); fibo-fbc-fct-breg:DuplicateStatus (duplicate status, GLEIF code DUPLICATE); fibo-fbc-fct-breg:IssuedStatus (issued status, GLEIF code ISSUED); fibo-fbc-fct-breg:LapsedStatus (lapsed status, GLEIF code LAPSED); fibo-fbc-fct-breg:MergedStatus (merged status, GLEIF code MERGED); fibo-fbc-fct-breg:PendingArchivalStatus (pending archival status, GLEIF code PENDING_ARCHIVAL); fibo-fbc-fct-breg:PendingTransferStatus (pending transfer status, GLEIF code PENDING_TRANSFER); fibo-fbc-fct-breg:PendingValidationStatus (pending validation status, GLEIF code PENDING_VALIDATION); fibo-fbc-fct-breg:RetiredStatus (retired status, GLEIF code RETIRED); fibo-fbc-fct-breg:TransferredStatus (transferred status, GLEIF code TRANSFERRED). FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry some fibo-fbc-fct-breg:RegistrationStatus; fibo-fbc-fct-breg:BusinessRegistryEntry max 1 fibo-fbc-fct-breg:RegistrationStatus. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRegistrationStatus](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRegistrationStatus)
- `hasInitialRegistrationDate[date-time]`: indicates the date on which an identifier or other registered item was created and/or first registered. GLEIF CDF InitialRegistrationDate. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasInitialRegistrationDate](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasInitialRegistrationDate)
- `hasRegistrationRevisionDate[date-time]`: indicates the date that the status of a specific registration in the registry was revised. GLEIF CDF LastUpdateDate. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRegistrationRevisionDate](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRegistrationRevisionDate)
- `hasRenewalDate[date-time]`: indicates the date by which a specific registration in the registry must be renewed or updated. GLEIF CDF NextRenewalDate. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRenewalDate](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRenewalDate)
- `hasValidationDate[date-time]`: indicates the date that a specific registration in the registry was most recently reviewed and validated. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationDate](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationDate)
- `hasValidationLevel[string]`: indicates the level of validation performed by the registrar with respect to the legal entity. Values: FIBO individuals of fibo-fbc-fct-breg:EntityValidationLevel as compact IRIs: fibo-fbc-fct-breg:EntityValidationLevelEntitySuppliedOnly (entity validation level - entity-supplied only, GLEIF code ENTITY_SUPPLIED_ONLY); fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated (entity validation level - fully corroborated, GLEIF code FULLY_CORROBORATED); fibo-fbc-fct-breg:EntityValidationLevelPartiallyCorroborated (entity validation level - partially corroborated, GLEIF code PARTIALLY_CORROBORATED). GLEIF CDF ValidationSources. FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry some fibo-fbc-fct-breg:EntityValidationLevel. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationLevel](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationLevel)
- `hasValidationAuthority[array]`: identifies the business registration authority for the legal entity, used by the Local Operating Unit (LOU) as the basis for validation, as defined in the GLEIF Registration Authorities List. Here: GLEIF Registration Authorities List codes (CDF ValidationAuthorityID), e.g. RA000304. FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry min 0 fibo-fbc-fct-breg:BusinessRegistrationAuthority. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationAuthority](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationAuthority)
- `hasManagingLocalOperatingUnit[object]`: relates a legal entity identification record to the identifier for the local operating unit that registered the relevant legal entity identifier. Here: the LEI of the managing LOU (GLEIF CDF ManagingLOU), as an Identifier. FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry only fibo-be-le-lei:LegalEntityIdentifier. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasManagingLocalOperatingUnit](https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasManagingLocalOperatingUnit)
  - `identifierClass[string]`: Not a FIBO term (Smart Data Models addition, stands for rdf:type): the FIBO/Commons class of the identifier: fibo-be-le-lei:LegalEntityIdentifier (legal entity identifier); fibo-be-le-cb:RegistrationIdentifier (registration identifier); fibo-fbc-fct-breg:BusinessRegisterIdentifier (business register identifier); fibo-fbc-fct-fse:BusinessIdentifierCode (business identifier code); fibo-be-le-fbo:ValueAddedTaxIdentificationNumber (value-added tax identification number); fibo-fnd-pty-pty:TaxIdentifier (tax identifier); fibo-sec-sec-id:InternationalSecuritiesIdentificationNumber (international securities identification number); fibo-fbc-fi-fi:FinancialInstrumentIdentifier (financial instrument identifier); fibo-fbc-pas-caa:AccountIdentifier (account identifier); cmns-id:Identifier (identifier).
  - `hasTag[string]`: associates unique combination of alphanumeric characters corresponding to a designator for something Here: the identifier code itself (e.g. the 20-character LEI, the ISIN, the register number). Model: [https://www.omg.org/spec/Commons/Designators/hasTag](https://www.omg.org/spec/Commons/Designators/hasTag)
  - `isRegisteredIn[string]`: indicates the registry that something is registered in Here: the registry, given by its GLEIF Registration Authorities List code (e.g. RA000304) or name. Model: [https://www.omg.org/spec/Commons/RegistrationAuthorities/isRegisteredIn](https://www.omg.org/spec/Commons/RegistrationAuthorities/isRegisteredIn)
  - `identifies[uri]`: recognizes or establishes identity within some context Here: the NGSI-LD id of the identified entity, when it is in the same system. Model: [https://www.omg.org/spec/Commons/Identifiers/identifies](https://www.omg.org/spec/Commons/Identifiers/identifies)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `comprises`
- `hasInitialRegistrationDate`
- `hasRegistrationStatus`
- `hasValidationLevel`
- `id`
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
LegalEntityIdentifierRegistryEntry:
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
      - LegalEntityIdentifierRegistryEntry
      description: NGSI-LD Entity type. It must be equal to 'LegalEntityIdentifierRegistryEntry'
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
    comprises:
      type: object
      required:
      - hasTag
      description: 'includes, consists of, or contains, especially within a particular scope. Here: the legal entity identifier (identifierClass fibo-be-le-lei:LegalEntityIdentifier, hasTag = the LEI, identifies = the LegalEntity). FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry some fibo-be-le-lei:LegalEntityIdentifier; fibo-fbc-fct-breg:BusinessRegistryEntry some fibo-be-le-cb:RegistrationIdentifier; cmns-ra:RegistryEntry min 0 cmns-ra:RegisteredIdentifier.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Collections/comprises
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
    hasRegistrationStatus:
      type: string
      enum:
      - fibo-fbc-fct-breg:AnnulledStatus
      - fibo-fbc-fct-breg:CancelledStatus
      - fibo-fbc-fct-breg:DuplicateStatus
      - fibo-fbc-fct-breg:IssuedStatus
      - fibo-fbc-fct-breg:LapsedStatus
      - fibo-fbc-fct-breg:MergedStatus
      - fibo-fbc-fct-breg:PendingArchivalStatus
      - fibo-fbc-fct-breg:PendingTransferStatus
      - fibo-fbc-fct-breg:PendingValidationStatus
      - fibo-fbc-fct-breg:RetiredStatus
      - fibo-fbc-fct-breg:TransferredStatus
      description: 'indicates the status of a specific registration, such as for an identifier or license. Values: FIBO individuals of fibo-fbc-fct-breg:RegistrationStatus as compact IRIs: fibo-fbc-fct-breg:AnnulledStatus (annulled status, GLEIF code ANNULLED); fibo-fbc-fct-breg:CancelledStatus (cancelled status, GLEIF code CANCELLED); fibo-fbc-fct-breg:DuplicateStatus (duplicate status, GLEIF code DUPLICATE); fibo-fbc-fct-breg:IssuedStatus (issued status, GLEIF code ISSUED); fibo-fbc-fct-breg:LapsedStatus (lapsed status, GLEIF code LAPSED); fibo-fbc-fct-breg:MergedStatus (merged status, GLEIF code MERGED); fibo-fbc-fct-breg:PendingArchivalStatus (pending archival status, GLEIF code PENDING_ARCHIVAL); fibo-fbc-fct-breg:PendingTransferStatus (pending transfer status, GLEIF code PENDING_TRANSFER); fibo-fbc-fct-breg:PendingValidationStatus (pending validation status, GLEIF code PENDING_VALIDATION); fibo-fbc-fct-breg:RetiredStatus (retired status, GLEIF code RETIRED); fibo-fbc-fct-breg:TransferredStatus (transferred status, GLEIF code TRANSFERRED). FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry some fibo-fbc-fct-breg:RegistrationStatus; fibo-fbc-fct-breg:BusinessRegistryEntry max 1 fibo-fbc-fct-breg:RegistrationStatus.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRegistrationStatus
    hasInitialRegistrationDate:
      type: string
      format: date-time
      description: 'indicates the date on which an identifier or other registered item was created and/or first registered. GLEIF CDF InitialRegistrationDate. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasInitialRegistrationDate
    hasRegistrationRevisionDate:
      type: string
      format: date-time
      description: 'indicates the date that the status of a specific registration in the registry was revised. GLEIF CDF LastUpdateDate. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRegistrationRevisionDate
    hasRenewalDate:
      type: string
      format: date-time
      description: 'indicates the date by which a specific registration in the registry must be renewed or updated. GLEIF CDF NextRenewalDate. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasRenewalDate
    hasValidationDate:
      type: string
      format: date-time
      description: 'indicates the date that a specific registration in the registry was most recently reviewed and validated. FIBO restriction on cmns-ra:hasRegistrationDate, of which this is a FIBO sub-property: fibo-fbc-fct-breg:BusinessRegistryEntry some cmns-dt:CombinedDateTime.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationDate
    hasValidationLevel:
      type: string
      enum:
      - fibo-fbc-fct-breg:EntityValidationLevelEntitySuppliedOnly
      - fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated
      - fibo-fbc-fct-breg:EntityValidationLevelPartiallyCorroborated
      description: 'indicates the level of validation performed by the registrar with respect to the legal entity. Values: FIBO individuals of fibo-fbc-fct-breg:EntityValidationLevel as compact IRIs: fibo-fbc-fct-breg:EntityValidationLevelEntitySuppliedOnly (entity validation level - entity-supplied only, GLEIF code ENTITY_SUPPLIED_ONLY); fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated (entity validation level - fully corroborated, GLEIF code FULLY_CORROBORATED); fibo-fbc-fct-breg:EntityValidationLevelPartiallyCorroborated (entity validation level - partially corroborated, GLEIF code PARTIALLY_CORROBORATED). GLEIF CDF ValidationSources. FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry some fibo-fbc-fct-breg:EntityValidationLevel.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationLevel
    hasValidationAuthority:
      type: array
      items:
        type: string
        pattern: ^RA[0-9]{6}$|^RA888888$
      description: 'identifies the business registration authority for the legal entity, used by the Local Operating Unit (LOU) as the basis for validation, as defined in the GLEIF Registration Authorities List. Here: GLEIF Registration Authorities List codes (CDF ValidationAuthorityID), e.g. RA000304. FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry min 0 fibo-fbc-fct-breg:BusinessRegistrationAuthority.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasValidationAuthority
    hasManagingLocalOperatingUnit:
      type: object
      required:
      - hasTag
      description: 'relates a legal entity identification record to the identifier for the local operating unit that registered the relevant legal entity identifier. Here: the LEI of the managing LOU (GLEIF CDF ManagingLOU), as an Identifier. FIBO restriction: fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry only fibo-be-le-lei:LegalEntityIdentifier.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FunctionalEntities/BusinessRegistries/hasManagingLocalOperatingUnit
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
  type: object
  description: entry in a legal entity identifier registry that conforms to ISO 17442 and the Global Legal Entity Identifier Foundation (GLEIF) Common Data Format (CDF) (FIBO Production 2026Q3 class fibo-fbc-fct-breg:LegalEntityIdentifierRegistryEntry, 'legal entity identifier registry entry'. Attributes derived from the OWL restrictions on this class and its superclasses fibo-fbc-fct-breg:BusinessRegistryEntry, cmns-ra:RegistryEntry, cmns-col:Constituent; FIBO property names verbatim.)
  required:
  - id
  - type
  - comprises
  - hasRegistrationStatus
  - hasInitialRegistrationDate
  - hasValidationLevel
  x-version: 0.0.1
  x-model-tags: FIBO,EDMCouncil,Finance,LEI,GLEIF,Registry
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/LegalEntityIdentifierRegistryEntry/schema.json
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

#### LegalEntityIdentifierRegistryEntry NGSI-v2 key-values Example

Here is an example of a LegalEntityIdentifierRegistryEntry in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntityIdentifierRegistryEntry:529900QBVWXMWANH7H45",
  "type": "LegalEntityIdentifierRegistryEntry",
  "comprises": {
    "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
    "hasTag": "529900QBVWXMWANH7H45",
    "identifies": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45"
  },
  "hasRegistrationStatus": "fibo-fbc-fct-breg:IssuedStatus",
  "hasInitialRegistrationDate": "2018-02-13T15:53:47Z",
  "hasRegistrationRevisionDate": "2026-01-16T11:22:50Z",
  "hasRenewalDate": "2027-03-05T11:01:05Z",
  "hasValidationLevel": "fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated",
  "hasValidationAuthority": [
    "RA000304"
  ],
  "hasManagingLocalOperatingUnit": {
    "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
    "hasTag": "5299000J2N45DDNE4Y28",
    "identifies": "urn:ngsi-ld:LegalEntity:5299000J2N45DDNE4Y28"
  },
  "source": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). Managing LOU 5299000J2N45DDNE4Y28 is WM Datenservice (Herausgebergemeinschaft Wertpapier-Mitteilungen Keppler, Lehmann GmbH & Co. KG)."
}
```

</details>

#### LegalEntityIdentifierRegistryEntry NGSI-v2 normalized Example

Here is an example of a LegalEntityIdentifierRegistryEntry in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntityIdentifierRegistryEntry:529900QBVWXMWANH7H45",
  "type": "LegalEntityIdentifierRegistryEntry",
  "comprises": {
    "type": "StructuredValue",
    "value": {
      "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
      "hasTag": "529900QBVWXMWANH7H45",
      "identifies": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45"
    }
  },
  "hasRegistrationStatus": {
    "type": "Text",
    "value": "fibo-fbc-fct-breg:IssuedStatus"
  },
  "hasInitialRegistrationDate": {
    "type": "DateTime",
    "value": "2018-02-13T15:53:47Z"
  },
  "hasRegistrationRevisionDate": {
    "type": "DateTime",
    "value": "2026-01-16T11:22:50Z"
  },
  "hasRenewalDate": {
    "type": "DateTime",
    "value": "2027-03-05T11:01:05Z"
  },
  "hasValidationLevel": {
    "type": "Text",
    "value": "fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated"
  },
  "hasValidationAuthority": {
    "type": "StructuredValue",
    "value": [
      "RA000304"
    ]
  },
  "hasManagingLocalOperatingUnit": {
    "type": "StructuredValue",
    "value": {
      "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
      "hasTag": "5299000J2N45DDNE4Y28",
      "identifies": "urn:ngsi-ld:LegalEntity:5299000J2N45DDNE4Y28"
    }
  },
  "source": {
    "type": "Text",
    "value": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). Managing LOU 5299000J2N45DDNE4Y28 is WM Datenservice (Herausgebergemeinschaft Wertpapier-Mitteilungen Keppler, Lehmann GmbH & Co. KG)."
  }
}
```

</details>

#### LegalEntityIdentifierRegistryEntry NGSI-LD key-values Example

Here is an example of a LegalEntityIdentifierRegistryEntry in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntityIdentifierRegistryEntry:529900QBVWXMWANH7H45",
  "type": "LegalEntityIdentifierRegistryEntry",
  "comprises": {
    "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
    "hasTag": "529900QBVWXMWANH7H45",
    "identifies": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45"
  },
  "hasRegistrationStatus": "fibo-fbc-fct-breg:IssuedStatus",
  "hasInitialRegistrationDate": "2018-02-13T15:53:47Z",
  "hasRegistrationRevisionDate": "2026-01-16T11:22:50Z",
  "hasRenewalDate": "2027-03-05T11:01:05Z",
  "hasValidationLevel": "fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated",
  "hasValidationAuthority": [
    "RA000304"
  ],
  "hasManagingLocalOperatingUnit": {
    "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
    "hasTag": "5299000J2N45DDNE4Y28",
    "identifies": "urn:ngsi-ld:LegalEntity:5299000J2N45DDNE4Y28"
  },
  "source": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). Managing LOU 5299000J2N45DDNE4Y28 is WM Datenservice (Herausgebergemeinschaft Wertpapier-Mitteilungen Keppler, Lehmann GmbH & Co. KG).",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/LegalEntityIdentifierRegistryEntry/context.jsonld"
  ]
}
```

</details>

#### LegalEntityIdentifierRegistryEntry NGSI-LD normalized Example

Here is an example of a LegalEntityIdentifierRegistryEntry in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:LegalEntityIdentifierRegistryEntry:529900QBVWXMWANH7H45",
  "type": "LegalEntityIdentifierRegistryEntry",
  "comprises": {
    "type": "Property",
    "value": {
      "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
      "hasTag": "529900QBVWXMWANH7H45",
      "identifies": "urn:ngsi-ld:LegalEntity:529900QBVWXMWANH7H45"
    }
  },
  "hasRegistrationStatus": {
    "type": "Property",
    "value": "fibo-fbc-fct-breg:IssuedStatus"
  },
  "hasInitialRegistrationDate": {
    "type": "Property",
    "value": "2018-02-13T15:53:47Z"
  },
  "hasRegistrationRevisionDate": {
    "type": "Property",
    "value": "2026-01-16T11:22:50Z"
  },
  "hasRenewalDate": {
    "type": "Property",
    "value": "2027-03-05T11:01:05Z"
  },
  "hasValidationLevel": {
    "type": "Property",
    "value": "fibo-fbc-fct-breg:EntityValidationLevelFullyCorroborated"
  },
  "hasValidationAuthority": {
    "type": "Property",
    "value": [
      "RA000304"
    ]
  },
  "hasManagingLocalOperatingUnit": {
    "type": "Property",
    "value": {
      "identifierClass": "fibo-be-le-lei:LegalEntityIdentifier",
      "hasTag": "5299000J2N45DDNE4Y28",
      "identifies": "urn:ngsi-ld:LegalEntity:5299000J2N45DDNE4Y28"
    }
  },
  "source": {
    "type": "Property",
    "value": "GLEIF Global LEI Index, LEI record 529900QBVWXMWANH7H45 (https://api.gleif.org/api/v1/lei-records/529900QBVWXMWANH7H45), golden copy of 2026-11-13, CC0 1.0 (GLEIF LEI data terms of use). Mapped to FIBO Production 2026Q3 (EDM Council, MIT). Managing LOU 5299000J2N45DDNE4Y28 is WM Datenservice (Herausgebergemeinschaft Wertpapier-Mitteilungen Keppler, Lehmann GmbH & Co. KG)."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/LegalEntityIdentifierRegistryEntry/context.jsonld"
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
