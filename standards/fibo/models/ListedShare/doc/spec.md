<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ListedShare
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **share that is listed on at least one platform (FIBO Production 2026Q3 class fibo-sec-eq-eq:ListedShare, 'listed share'. Attributes derived from the OWL restrictions on this class and its superclasses fibo-sec-eq-eq:Share, fibo-fbc-fi-fi:EquityInstrument, fibo-fbc-fi-fi:Security, fibo-fbc-fi-fi:FinancialInstrument, fibo-sec-sec-lst:ListedSecurity, fibo-sec-sec-lst:RegisteredSecurity; FIBO property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ListedShare'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isIdentifiedBy[array]`: has an identifier that is unique within some context. E.g. the ISIN (identifierClass fibo-sec-sec-id:InternationalSecuritiesIdentificationNumber). FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fbc-fi-fi:FinancialInstrumentIdentifier. Model: [https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy](https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy)
- `hasFinancialInstrumentShortName[string]`: relates a security to its ISO 18774-compliant short name, which includes an issuer short name, abbreviated instrument characteristics, and abbreviated instrument description per the ISO standard. Here: the ISO 18774 FISN as text. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-sec-sec-iss:FinancialInstrumentShortName. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/hasFinancialInstrumentShortName](https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/hasFinancialInstrumentShortName)
- `hasShareClass[string]`: indicates the class to which the share belongs, typically differentiated by privileges, such as voting rights. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:string. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasShareClass](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasShareClass)
- `isIssuedBy[uri]`: indicates a functional entity or party responsible for circulating, distributing, or publishing something. Points to the issuing LegalEntity (FIBO: some Issuer, a role played by the legal entity). FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fbc-fi-fi:Issuer. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/isIssuedBy](https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/isIssuedBy)
- `isDenominatedIn[string]`: indicates the currency in which the financial instrument was issued. Here: ISO 4217 code. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fnd-acc-cur:Currency. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isDenominatedIn](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isDenominatedIn)
- `isLegallyRecordedIn[string]`: jurisdiction (country, county, state, province, city) in which the financial instrument is legally recorded for regulatory and/or tax purposes. Here: ISO 3166-1 alpha-2 or ISO 3166-2 code. FIBO restriction: fibo-fbc-fi-fi:Security exactly 1 cmns-rga:Jurisdiction; fibo-fbc-fi-fi:FinancialInstrument min 0 cmns-rga:Jurisdiction. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isLegallyRecordedIn](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isLegallyRecordedIn)
- `isNegotiable[boolean]`: specifies whether a particular financial instrument is or is not transferable. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument exactly 1 xsd:boolean. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isNegotiable](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isNegotiable)
- `isClassifiedBy[array]`: is systematically grouped based on characteristics by. E.g. the ISO 10962 CFI code (classifierClass fibo-sec-sec-cls:FinancialInstrumentClassifier). FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-sec-sec-cls:FinancialInstrumentClassifier; fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-arr-cls:IndustrySectorClassifier. Model: [https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy](https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy)
- `isIssuedInForm[string]`: indicates the form in which the security is issued, typically in registered form. Values: FIBO individuals of fibo-sec-sec-iss:SecurityForm as compact IRIs: fibo-sec-sec-iss:BearerAndRegisteredForm (bearer and registered form); fibo-sec-sec-iss:BearerForm (bearer form); fibo-sec-sec-iss:BookEntryForm (book entry form); fibo-sec-sec-iss:MiscellaneousForm (miscellaneous form); fibo-sec-sec-iss:RegisteredForm (registered form). FIBO restriction: fibo-fbc-fi-fi:Security min 0 fibo-sec-sec-iss:SecurityForm; fibo-sec-sec-lst:RegisteredSecurity some {fibo-sec-sec-iss:BearerAndRegisteredForm, fibo-sec-sec-iss:BookEntryForm, fibo-sec-sec-iss:RegisteredForm}. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/isIssuedInForm](https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/isIssuedInForm)
- `isRegisteredWith[string]`: indicates the registration authority for a given security, i.e., in the name of the owner on the books of the issuer, with the issuer's registrar, with a third-party transfer agent, with a broker-dealer, or other competent party. Here: the name of the registration authority. FIBO restriction: fibo-fbc-fi-fi:Security min 0 cmns-ra:RegistrationAuthority; fibo-sec-sec-lst:RegisteredSecurity some cmns-ra:RegistrationAuthority. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/isRegisteredWith](https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/isRegisteredWith)
- `hasRegistrationDate[date-time]`: indicates the date or date and time on which something is registered. FIBO restriction: fibo-sec-sec-lst:RegisteredSecurity some cmns-dt:CombinedDateTime. Model: [https://www.omg.org/spec/Commons/RegistrationAuthorities/hasRegistrationDate](https://www.omg.org/spec/Commons/RegistrationAuthorities/hasRegistrationDate)
- `hasHomeExchange[string]`: indicates the exchange that is considered the primary market for a security; typically, but not always, in the country in which the security was originally issued. Here: the ISO 10383 Market Identifier Code (MIC) of the exchange. FIBO restriction: fibo-sec-sec-lst:ListedSecurity exactly 1 fibo-fbc-fct-mkt:Exchange. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/hasHomeExchange](https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/hasHomeExchange)
- `hasOriginalPlaceOfListing[string]`: indicates the original exchange that listed the security. Here: ISO 10383 MIC. FIBO restriction: fibo-sec-sec-lst:ListedSecurity exactly 1 fibo-fbc-fct-mkt:Exchange. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/hasOriginalPlaceOfListing](https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/hasOriginalPlaceOfListing)
- `hasNominalValue[object]`: indicates the face value of a contract. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-acc-cur:MonetaryAmount. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/hasNominalValue](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/hasNominalValue)
  - `hasAmount[number]`: total number or quantity. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount)
  - `hasCurrency[string]`: specifies the medium of exchange value in which something, such as a monetary amount is denominated Here: ISO 4217 alphabetic code (FIBO links the ISO 4217 currency individuals). Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency)
- `hasSharesAuthorized[integer]`: indicates the maximum number of shares that are permitted to be issued, as established by the board of directors. FIBO restriction: fibo-sec-eq-eq:Share some xsd:nonNegativeInteger. Model: [https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/hasSharesAuthorized](https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/hasSharesAuthorized)
- `hasSharesIssued[integer]`: indicates the actual number of shares held by shareholders (i.e., shares outstanding) and treasury shares. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharesIssued](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharesIssued)
- `hasSharesOutstanding[integer]`: indicates the number of shares currently held by shareholders, including those held by retail investors, institutional investors and insiders, and typically available for trading. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharesOutstanding](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharesOutstanding)
- `hasTreasuryShares[integer]`: indicates the number of shares issued but not outstanding, including those that were available in the market at one time but have been repurchased by the company. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasTreasuryShares](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasTreasuryShares)
- `hasAvailableShares[integer]`: indicates the number of shares outstanding less those shares that are restricted, i.e., those that are available for trading. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasAvailableShares](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasAvailableShares)
- `hasFloatingStock[integer]`: indicates the number of shares that are available for trading, i.e., the number of shares outstanding less closely held shares (those held by insiders) and restricted shares. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasFloatingStock](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasFloatingStock)
- `confersNumberOfVotesPerShare[number]`: grants the right to vote on a per share basis to the shareholder. FIBO restriction: fibo-sec-eq-eq:Share some xsd:decimal. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/confersNumberOfVotesPerShare](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/confersNumberOfVotesPerShare)
- `hasVotingRestriction[string]`: specifies restrictions on voting rights, if any. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:string. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasVotingRestriction](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasVotingRestriction)
- `hasSharePaymentStatus[string]`: indicates the payment status for shares issued. Values: FIBO individuals of fibo-sec-eq-eq:SharePaymentStatus as compact IRIs: fibo-sec-eq-eq:FullyPaidShareStatus (fully paid share status); fibo-sec-eq-eq:NilPaidShareStatus (nil paid share status); fibo-sec-eq-eq:PartiallyPaidShareStatus (partially paid share status). FIBO restriction: fibo-sec-eq-eq:Share some fibo-sec-eq-eq:SharePaymentStatus. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharePaymentStatus](https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharePaymentStatus)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `confersNumberOfVotesPerShare`
- `hasHomeExchange`
- `hasOriginalPlaceOfListing`
- `hasRegistrationDate`
- `hasSharePaymentStatus`
- `hasSharesAuthorized`
- `id`
- `isDenominatedIn`
- `isIssuedBy`
- `isIssuedInForm`
- `isLegallyRecordedIn`
- `isNegotiable`
- `isRegisteredWith`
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
ListedShare:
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
      - ListedShare
      description: NGSI-LD Entity type. It must be equal to 'ListedShare'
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
      description: 'has an identifier that is unique within some context. E.g. the ISIN (identifierClass fibo-sec-sec-id:InternationalSecuritiesIdentificationNumber). FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fbc-fi-fi:FinancialInstrumentIdentifier.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy
    hasFinancialInstrumentShortName:
      type: string
      description: 'relates a security to its ISO 18774-compliant short name, which includes an issuer short name, abbreviated instrument characteristics, and abbreviated instrument description per the ISO standard. Here: the ISO 18774 FISN as text. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-sec-sec-iss:FinancialInstrumentShortName.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/hasFinancialInstrumentShortName
    hasShareClass:
      type: string
      description: 'indicates the class to which the share belongs, typically differentiated by privileges, such as voting rights. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:string.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasShareClass
    isIssuedBy:
      type: string
      format: uri
      description: 'indicates a functional entity or party responsible for circulating, distributing, or publishing something. Points to the issuing LegalEntity (FIBO: some Issuer, a role played by the legal entity). FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fbc-fi-fi:Issuer.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/isIssuedBy
    isDenominatedIn:
      type: string
      pattern: ^[A-Z]{3}$
      description: 'indicates the currency in which the financial instrument was issued. Here: ISO 4217 code. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fnd-acc-cur:Currency.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isDenominatedIn
    isLegallyRecordedIn:
      type: string
      pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
      description: 'jurisdiction (country, county, state, province, city) in which the financial instrument is legally recorded for regulatory and/or tax purposes. Here: ISO 3166-1 alpha-2 or ISO 3166-2 code. FIBO restriction: fibo-fbc-fi-fi:Security exactly 1 cmns-rga:Jurisdiction; fibo-fbc-fi-fi:FinancialInstrument min 0 cmns-rga:Jurisdiction.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isLegallyRecordedIn
    isNegotiable:
      type: boolean
      description: 'specifies whether a particular financial instrument is or is not transferable. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument exactly 1 xsd:boolean.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isNegotiable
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
      description: 'is systematically grouped based on characteristics by. E.g. the ISO 10962 CFI code (classifierClass fibo-sec-sec-cls:FinancialInstrumentClassifier). FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-sec-sec-cls:FinancialInstrumentClassifier; fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-arr-cls:IndustrySectorClassifier.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy
    isIssuedInForm:
      type: string
      enum:
      - fibo-sec-sec-iss:BearerAndRegisteredForm
      - fibo-sec-sec-iss:BearerForm
      - fibo-sec-sec-iss:BookEntryForm
      - fibo-sec-sec-iss:MiscellaneousForm
      - fibo-sec-sec-iss:RegisteredForm
      description: 'indicates the form in which the security is issued, typically in registered form. Values: FIBO individuals of fibo-sec-sec-iss:SecurityForm as compact IRIs: fibo-sec-sec-iss:BearerAndRegisteredForm (bearer and registered form); fibo-sec-sec-iss:BearerForm (bearer form); fibo-sec-sec-iss:BookEntryForm (book entry form); fibo-sec-sec-iss:MiscellaneousForm (miscellaneous form); fibo-sec-sec-iss:RegisteredForm (registered form). FIBO restriction: fibo-fbc-fi-fi:Security min 0 fibo-sec-sec-iss:SecurityForm; fibo-sec-sec-lst:RegisteredSecurity some {fibo-sec-sec-iss:BearerAndRegisteredForm, fibo-sec-sec-iss:BookEntryForm, fibo-sec-sec-iss:RegisteredForm}.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/isIssuedInForm
    isRegisteredWith:
      type: string
      description: 'indicates the registration authority for a given security, i.e., in the name of the owner on the books of the issuer, with the issuer''s registrar, with a third-party transfer agent, with a broker-dealer, or other competent party. Here: the name of the registration authority. FIBO restriction: fibo-fbc-fi-fi:Security min 0 cmns-ra:RegistrationAuthority; fibo-sec-sec-lst:RegisteredSecurity some cmns-ra:RegistrationAuthority.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesIssuance/isRegisteredWith
    hasRegistrationDate:
      type: string
      format: date-time
      description: 'indicates the date or date and time on which something is registered. FIBO restriction: fibo-sec-sec-lst:RegisteredSecurity some cmns-dt:CombinedDateTime.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/RegistrationAuthorities/hasRegistrationDate
    hasHomeExchange:
      type: string
      pattern: ^[A-Z0-9]{4}$
      description: 'indicates the exchange that is considered the primary market for a security; typically, but not always, in the country in which the security was originally issued. Here: the ISO 10383 Market Identifier Code (MIC) of the exchange. FIBO restriction: fibo-sec-sec-lst:ListedSecurity exactly 1 fibo-fbc-fct-mkt:Exchange.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/hasHomeExchange
    hasOriginalPlaceOfListing:
      type: string
      pattern: ^[A-Z0-9]{4}$
      description: 'indicates the original exchange that listed the security. Here: ISO 10383 MIC. FIBO restriction: fibo-sec-sec-lst:ListedSecurity exactly 1 fibo-fbc-fct-mkt:Exchange.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Securities/SecuritiesListings/hasOriginalPlaceOfListing
    hasNominalValue:
      type: object
      required:
      - hasAmount
      - hasCurrency
      description: 'indicates the face value of a contract. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-acc-cur:MonetaryAmount.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/hasNominalValue
      properties:
        hasAmount:
          type: number
          description: total number or quantity
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount
        hasCurrency:
          type: string
          pattern: ^[A-Z]{3}$
          description: 'specifies the medium of exchange value in which something, such as a monetary amount is denominated Here: ISO 4217 alphabetic code (FIBO links the ISO 4217 currency individuals).'
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency
    hasSharesAuthorized:
      type: integer
      minimum: 0
      description: 'indicates the maximum number of shares that are permitted to be issued, as established by the board of directors. FIBO restriction: fibo-sec-eq-eq:Share some xsd:nonNegativeInteger.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/BE/LegalEntities/CorporateBodies/hasSharesAuthorized
    hasSharesIssued:
      type: integer
      minimum: 0
      description: 'indicates the actual number of shares held by shareholders (i.e., shares outstanding) and treasury shares. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharesIssued
    hasSharesOutstanding:
      type: integer
      minimum: 0
      description: 'indicates the number of shares currently held by shareholders, including those held by retail investors, institutional investors and insiders, and typically available for trading. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharesOutstanding
    hasTreasuryShares:
      type: integer
      minimum: 0
      description: 'indicates the number of shares issued but not outstanding, including those that were available in the market at one time but have been repurchased by the company. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasTreasuryShares
    hasAvailableShares:
      type: integer
      minimum: 0
      description: 'indicates the number of shares outstanding less those shares that are restricted, i.e., those that are available for trading. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasAvailableShares
    hasFloatingStock:
      type: integer
      minimum: 0
      description: 'indicates the number of shares that are available for trading, i.e., the number of shares outstanding less closely held shares (those held by insiders) and restricted shares. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:nonNegativeInteger.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasFloatingStock
    confersNumberOfVotesPerShare:
      type: number
      minimum: 0
      description: 'grants the right to vote on a per share basis to the shareholder. FIBO restriction: fibo-sec-eq-eq:Share some xsd:decimal.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/confersNumberOfVotesPerShare
    hasVotingRestriction:
      type: string
      description: 'specifies restrictions on voting rights, if any. FIBO restriction: fibo-sec-eq-eq:Share min 0 xsd:string.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasVotingRestriction
    hasSharePaymentStatus:
      type: string
      enum:
      - fibo-sec-eq-eq:FullyPaidShareStatus
      - fibo-sec-eq-eq:NilPaidShareStatus
      - fibo-sec-eq-eq:PartiallyPaidShareStatus
      description: 'indicates the payment status for shares issued. Values: FIBO individuals of fibo-sec-eq-eq:SharePaymentStatus as compact IRIs: fibo-sec-eq-eq:FullyPaidShareStatus (fully paid share status); fibo-sec-eq-eq:NilPaidShareStatus (nil paid share status); fibo-sec-eq-eq:PartiallyPaidShareStatus (partially paid share status). FIBO restriction: fibo-sec-eq-eq:Share some fibo-sec-eq-eq:SharePaymentStatus.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Equities/EquityInstruments/hasSharePaymentStatus
  type: object
  description: share that is listed on at least one platform (FIBO Production 2026Q3 class fibo-sec-eq-eq:ListedShare, 'listed share'. Attributes derived from the OWL restrictions on this class and its superclasses fibo-sec-eq-eq:Share, fibo-fbc-fi-fi:EquityInstrument, fibo-fbc-fi-fi:Security, fibo-fbc-fi-fi:FinancialInstrument, fibo-sec-sec-lst:ListedSecurity, fibo-sec-sec-lst:RegisteredSecurity; FIBO property names verbatim.)
  required:
  - id
  - type
  - isIssuedBy
  - isDenominatedIn
  - isLegallyRecordedIn
  - isNegotiable
  - isIssuedInForm
  - isRegisteredWith
  - hasRegistrationDate
  - hasHomeExchange
  - hasOriginalPlaceOfListing
  - hasSharesAuthorized
  - confersNumberOfVotesPerShare
  - hasSharePaymentStatus
  x-version: 0.0.1
  x-model-tags: FIBO,EDMCouncil,Finance,Security,Equity,Share
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/ListedShare/schema.json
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

#### ListedShare NGSI-v2 key-values Example

Here is an example of a ListedShare in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ListedShare:example-manufacturing-ag-ordinary",
  "type": "ListedShare",
  "hasFinancialInstrumentShortName": "EXAMPLE MANUF/SH",
  "hasShareClass": "ordinary registered shares",
  "isIssuedBy": "urn:ngsi-ld:LegalEntity:example-manufacturing-ag",
  "isDenominatedIn": "EUR",
  "isLegallyRecordedIn": "DE",
  "isNegotiable": true,
  "isClassifiedBy": [
    {
      "classifierClass": "fibo-sec-sec-cls:FinancialInstrumentClassifier",
      "hasTag": "ESVUFR"
    }
  ],
  "isIssuedInForm": "fibo-sec-sec-iss:BookEntryForm",
  "isRegisteredWith": "Example commercial register",
  "hasRegistrationDate": "2019-05-15T00:00:00Z",
  "hasHomeExchange": "XETR",
  "hasOriginalPlaceOfListing": "XFRA",
  "hasNominalValue": {
    "hasAmount": 1.0,
    "hasCurrency": "EUR"
  },
  "hasSharesAuthorized": 120000000,
  "hasSharesIssued": 100000000,
  "hasTreasuryShares": 1500000,
  "hasSharesOutstanding": 98500000,
  "hasFloatingStock": 60000000,
  "confersNumberOfVotesPerShare": 1,
  "hasSharePaymentStatus": "fibo-sec-eq-eq:FullyPaidShareStatus",
  "source": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT. The MICs XETR (Xetra) and XFRA (Frankfurt) and the CFI code ESVUFR (shares, voting, free, fully paid, registered) are real codes."
}
```

</details>

#### ListedShare NGSI-v2 normalized Example

Here is an example of a ListedShare in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ListedShare:example-manufacturing-ag-ordinary",
  "type": "ListedShare",
  "hasFinancialInstrumentShortName": {
    "type": "Text",
    "value": "EXAMPLE MANUF/SH"
  },
  "hasShareClass": {
    "type": "Text",
    "value": "ordinary registered shares"
  },
  "isIssuedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:example-manufacturing-ag"
  },
  "isDenominatedIn": {
    "type": "Text",
    "value": "EUR"
  },
  "isLegallyRecordedIn": {
    "type": "Text",
    "value": "DE"
  },
  "isNegotiable": {
    "type": "Boolean",
    "value": true
  },
  "isClassifiedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "classifierClass": "fibo-sec-sec-cls:FinancialInstrumentClassifier",
        "hasTag": "ESVUFR"
      }
    ]
  },
  "isIssuedInForm": {
    "type": "Text",
    "value": "fibo-sec-sec-iss:BookEntryForm"
  },
  "isRegisteredWith": {
    "type": "Text",
    "value": "Example commercial register"
  },
  "hasRegistrationDate": {
    "type": "DateTime",
    "value": "2019-05-15T00:00:00Z"
  },
  "hasHomeExchange": {
    "type": "Text",
    "value": "XETR"
  },
  "hasOriginalPlaceOfListing": {
    "type": "Text",
    "value": "XFRA"
  },
  "hasNominalValue": {
    "type": "StructuredValue",
    "value": {
      "hasAmount": 1.0,
      "hasCurrency": "EUR"
    }
  },
  "hasSharesAuthorized": {
    "type": "Number",
    "value": 120000000
  },
  "hasSharesIssued": {
    "type": "Number",
    "value": 100000000
  },
  "hasTreasuryShares": {
    "type": "Number",
    "value": 1500000
  },
  "hasSharesOutstanding": {
    "type": "Number",
    "value": 98500000
  },
  "hasFloatingStock": {
    "type": "Number",
    "value": 60000000
  },
  "confersNumberOfVotesPerShare": {
    "type": "Number",
    "value": 1
  },
  "hasSharePaymentStatus": {
    "type": "Text",
    "value": "fibo-sec-eq-eq:FullyPaidShareStatus"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT. The MICs XETR (Xetra) and XFRA (Frankfurt) and the CFI code ESVUFR (shares, voting, free, fully paid, registered) are real codes."
  }
}
```

</details>

#### ListedShare NGSI-LD key-values Example

Here is an example of a ListedShare in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ListedShare:example-manufacturing-ag-ordinary",
  "type": "ListedShare",
  "hasFinancialInstrumentShortName": "EXAMPLE MANUF/SH",
  "hasShareClass": "ordinary registered shares",
  "isIssuedBy": "urn:ngsi-ld:LegalEntity:example-manufacturing-ag",
  "isDenominatedIn": "EUR",
  "isLegallyRecordedIn": "DE",
  "isNegotiable": true,
  "isClassifiedBy": [
    {
      "classifierClass": "fibo-sec-sec-cls:FinancialInstrumentClassifier",
      "hasTag": "ESVUFR"
    }
  ],
  "isIssuedInForm": "fibo-sec-sec-iss:BookEntryForm",
  "isRegisteredWith": "Example commercial register",
  "hasRegistrationDate": "2019-05-15T00:00:00Z",
  "hasHomeExchange": "XETR",
  "hasOriginalPlaceOfListing": "XFRA",
  "hasNominalValue": {
    "hasAmount": 1.0,
    "hasCurrency": "EUR"
  },
  "hasSharesAuthorized": 120000000,
  "hasSharesIssued": 100000000,
  "hasTreasuryShares": 1500000,
  "hasSharesOutstanding": 98500000,
  "hasFloatingStock": 60000000,
  "confersNumberOfVotesPerShare": 1,
  "hasSharePaymentStatus": "fibo-sec-eq-eq:FullyPaidShareStatus",
  "source": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT. The MICs XETR (Xetra) and XFRA (Frankfurt) and the CFI code ESVUFR (shares, voting, free, fully paid, registered) are real codes.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/ListedShare/context.jsonld"
  ]
}
```

</details>

#### ListedShare NGSI-LD normalized Example

Here is an example of a ListedShare in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ListedShare:example-manufacturing-ag-ordinary",
  "type": "ListedShare",
  "hasFinancialInstrumentShortName": {
    "type": "Property",
    "value": "EXAMPLE MANUF/SH"
  },
  "hasShareClass": {
    "type": "Property",
    "value": "ordinary registered shares"
  },
  "isIssuedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:example-manufacturing-ag"
  },
  "isDenominatedIn": {
    "type": "Property",
    "value": "EUR"
  },
  "isLegallyRecordedIn": {
    "type": "Property",
    "value": "DE"
  },
  "isNegotiable": {
    "type": "Property",
    "value": true
  },
  "isClassifiedBy": {
    "type": "Property",
    "value": [
      {
        "classifierClass": "fibo-sec-sec-cls:FinancialInstrumentClassifier",
        "hasTag": "ESVUFR"
      }
    ]
  },
  "isIssuedInForm": {
    "type": "Property",
    "value": "fibo-sec-sec-iss:BookEntryForm"
  },
  "isRegisteredWith": {
    "type": "Property",
    "value": "Example commercial register"
  },
  "hasRegistrationDate": {
    "type": "Property",
    "value": "2019-05-15T00:00:00Z"
  },
  "hasHomeExchange": {
    "type": "Property",
    "value": "XETR"
  },
  "hasOriginalPlaceOfListing": {
    "type": "Property",
    "value": "XFRA"
  },
  "hasNominalValue": {
    "type": "Property",
    "value": {
      "hasAmount": 1.0,
      "hasCurrency": "EUR"
    }
  },
  "hasSharesAuthorized": {
    "type": "Property",
    "value": 120000000
  },
  "hasSharesIssued": {
    "type": "Property",
    "value": 100000000
  },
  "hasTreasuryShares": {
    "type": "Property",
    "value": 1500000
  },
  "hasSharesOutstanding": {
    "type": "Property",
    "value": 98500000
  },
  "hasFloatingStock": {
    "type": "Property",
    "value": 60000000
  },
  "confersNumberOfVotesPerShare": {
    "type": "Property",
    "value": 1
  },
  "hasSharePaymentStatus": {
    "type": "Property",
    "value": "fibo-sec-eq-eq:FullyPaidShareStatus"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT. The MICs XETR (Xetra) and XFRA (Frankfurt) and the CFI code ESVUFR (shares, voting, free, fully paid, registered) are real codes."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/ListedShare/context.jsonld"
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
