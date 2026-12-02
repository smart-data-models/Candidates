<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Loan
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **debt instrument whereby one party extends money or credit to another party (or parties) with the understanding that the borrowed money will be repaid according to the terms of the contract (FIBO Production 2026Q3 class fibo-loan-ln-ln:Loan, 'loan'. Attributes derived from the OWL restrictions on this class and its superclasses fibo-fbc-dae-dbt:CreditAgreementRepaidPeriodically, fibo-fbc-dae-dbt:CreditAgreement, fibo-fnd-agr-ctr:WrittenContract, fibo-fnd-agr-ctr:Contract, fibo-fbc-fi-fi:DebtInstrument, fibo-fbc-fi-fi:FinancialInstrument; FIBO property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Loan'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isIdentifiedBy[array]`: has an identifier that is unique within some context. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fbc-fi-fi:FinancialInstrumentIdentifier. Model: [https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy](https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy)
- `hasLender[uri]`: relates a contract, such as a debt instrument or credit agreement, to one or more parties that are financing the debt. Points to the LegalEntity playing the lender role. FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:Lender. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasLender](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasLender)
- `hasBorrower[array]`: relates a contract, such as a debt instrument or credit agreement, to one or more parties that are incurring the debt. Points to the LegalEntity entities playing the borrower role (natural persons are out of scope of this candidate). FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:Borrower. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasBorrower](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasBorrower)
- `isIssuedBy[uri]`: indicates a functional entity or party responsible for circulating, distributing, or publishing something. For a loan, normally the lender. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fbc-fi-fi:Issuer. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/isIssuedBy](https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/isIssuedBy)
- `isServicedBy[uri]`: relates a loan to the financial service provider that services it. Points to the LegalEntity playing the servicer role. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-loan-ln-ln:Servicer. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isServicedBy](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isServicedBy)
- `hasGuarantor[array]`: relates the guarantor to the contract for which they are providing a guaranty. Points to LegalEntity entities playing the guarantor role. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-fbc-dae-gty:Guarantor. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Guaranty/hasGuarantor](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Guaranty/hasGuarantor)
- `hasPrincipalAmount[object]`: indicates the nominal amount of the loan that must be paid at or before maturity. FIBO restriction: fibo-loan-ln-ln:Loan some fibo-fnd-acc-cur:MonetaryAmount. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasPrincipalAmount](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasPrincipalAmount)
  - `hasAmount[number]`: total number or quantity. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount)
  - `hasCurrency[string]`: specifies the medium of exchange value in which something, such as a monetary amount is denominated Here: ISO 4217 alphabetic code (FIBO links the ISO 4217 currency individuals). Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency)
- `isDenominatedIn[string]`: indicates the currency in which the financial instrument was issued. Here: ISO 4217 code. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fnd-acc-cur:Currency. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isDenominatedIn](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isDenominatedIn)
- `hasCurrency[string]`: specifies the medium of exchange value in which something, such as a monetary amount is denominated. Here: ISO 4217 code. FIBO restriction: fibo-fbc-dae-dbt:CreditAgreement min 0 fibo-fnd-acc-cur:Currency. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency)
- `hasNominalValue[object]`: indicates the face value of a contract. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-acc-cur:MonetaryAmount. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/hasNominalValue](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/hasNominalValue)
  - `hasAmount[number]`: total number or quantity. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount)
  - `hasCurrency[string]`: specifies the medium of exchange value in which something, such as a monetary amount is denominated Here: ISO 4217 alphabetic code (FIBO links the ISO 4217 currency individuals). Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency)
- `hasTotalClosingCosts[object]`: indicates the total the amount paid at the closing of a real estate transaction, i.e., at the time when the title to the property is conveyed (transferred) to the buyer. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-fnd-acc-cur:MonetaryAmount. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasTotalClosingCosts](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasTotalClosingCosts)
  - `hasAmount[number]`: total number or quantity. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount)
  - `hasCurrency[string]`: specifies the medium of exchange value in which something, such as a monetary amount is denominated Here: ISO 4217 alphabetic code (FIBO links the ISO 4217 currency individuals). Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency)
- `hasTotalPointsAndFees[object]`: indicates a form of pre-paid interest, charged by the lender as an alternative to charging a higher rate of interest on the mortgage loan. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-fnd-acc-cur:MonetaryAmount. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasTotalPointsAndFees](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasTotalPointsAndFees)
  - `hasAmount[number]`: total number or quantity. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasAmount)
  - `hasCurrency[string]`: specifies the medium of exchange value in which something, such as a monetary amount is denominated Here: ISO 4217 alphabetic code (FIBO links the ISO 4217 currency individuals). Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency](https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency)
- `hasInterestPaymentTerms[object]`: indicates the specific terms related to interest payments on the principal as specified in the instrument or a related contract document. FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:InterestPaymentTerms. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/hasInterestPaymentTerms](https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/hasInterestPaymentTerms)
  - `hasInterestRate[number]`: relates something, such as an agreement, or debt instrument, to the rate (typically annual) of interest that is to be paid by the debtor to the creditor on the debt Units:'P1' (percent per year). FIBO models the rate as an InterestRate object; flattened here to the nominal annual rate. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestRate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestRate)
  - `hasInterestRateCap[number]`: relates something, such as an agreement, or debt instrument, to the upper bound (ceiling) rate (typically annual) of interest on variable-rate debt that is to be paid by the debtor to the creditor on the debt Units:'P1'. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestRateCap](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestRateCap)
  - `hasAccrualBasis[string]`: identifies the convention that defines how interest accrues on something, that is the number of days in a month and days in a year that are counted when performing interest accrual calculations Here: the day count convention name, e.g. ACT/360, 30/360. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasAccrualBasis](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasAccrualBasis)
  - `hasInterestPaymentFrequency[string]`: the frequency at which interest payments must be made on the debt Here: ISO 8601 duration, e.g. P1M, P3M. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestPaymentFrequency](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestPaymentFrequency)
  - `hasCompoundingFrequency[string]`: the frequency at which interest is added to the principal of the debt over the course of the agreement Here: ISO 8601 duration. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasCompoundingFrequency](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasCompoundingFrequency)
  - `hasInitialInterestAccrualDate[date]`: the date from which interest begins to accrue. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialInterestAccrualDate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialInterestAccrualDate)
  - `hasInitialInterestPaymentDate[date]`: the date on which the first interest payment is due. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialInterestPaymentDate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialInterestPaymentDate)
  - `hasInterestPaymentDay[integer]`: the day of the month on which interest payments must be made on the debt. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestPaymentDay](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestPaymentDay)
- `hasRepaymentTerms[object]`: indicates the specific terms related to repayment of principal as specified in the instrument or a related contract document. FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:PrincipalRepaymentTerms. Model: [https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/hasRepaymentTerms](https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/hasRepaymentTerms)
  - `hasPrincipalPaymentFrequency[string]`: the frequency at which payments on the principal must be made Here: ISO 8601 duration, e.g. P1M. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalPaymentFrequency](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalPaymentFrequency)
  - `hasInitialPrincipalPaymentDate[date]`: the date on which the first payment against the principal is due. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialPrincipalPaymentDate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialPrincipalPaymentDate)
  - `hasPrincipalRepaymentDate[date]`: relates an instrument to the date by which the principal must be repaid in full. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalRepaymentDate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalRepaymentDate)
  - `hasPrincipalPaymentDay[integer]`: the day of the month on which payments on the principal must be made. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalPaymentDay](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalPaymentDay)
  - `hasBalloonPayment[boolean]`: indicates whether the contractual terms include or would have included repayment of the outstanding principal sum at the end of a loan period, prior to which only partial or no payments were made on the principal. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasBalloonPayment](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasBalloonPayment)
  - `isInitiallyPayable[boolean]`: indicates whether the obligation arising from the covered loan was, or in the case of an application, would have been initially payable to the financial institution. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isInitiallyPayable](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isInitiallyPayable)
- `isInterestOnly[boolean]`: indicates whether the contractual terms include or would have included interest only payments. FIBO restriction: fibo-loan-ln-ln:Loan min 0 xsd:boolean. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isInterestOnly](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isInterestOnly)
- `hasNegativeAmortization[boolean]`: indicates whether the contractual terms include or would have included a feature that allows unpaid interest to be added to the balance of unpaid principal. FIBO restriction: fibo-loan-ln-ln:Loan min 0 xsd:boolean. Model: [https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasNegativeAmortization](https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasNegativeAmortization)
- `hasExecutionDate[date]`: indicates the date a contract has been signed by all the necessary parties. FIBO restriction: fibo-fnd-agr-ctr:WrittenContract min 0 cmns-dt:Date. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/hasExecutionDate](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/hasExecutionDate)
- `hasEffectiveDate[date]`: indicates the date a contract, relationship, or policy comes into force. FIBO restriction: fibo-fnd-agr-ctr:Contract min 0 cmns-dt:Date. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/hasEffectiveDate](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/hasEffectiveDate)
- `hasInitialExchangeDate[date]`: indicates the specific date when the initial exchange of assets or funds takes place. FIBO restriction: fibo-fbc-dae-dbt:CreditAgreement min 0 cmns-dt:ExplicitDate. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialExchangeDate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialExchangeDate)
- `hasMaturityDate[date]`: indicates the date on which the principal amount of an instrument is due to be repaid to the investor and interest or coupon payments stop, and/or the date on which the instrument may be redeemed. FIBO restriction: fibo-loan-ln-ln:Loan min 0 cmns-dt:ExplicitDate; fibo-fbc-dae-dbt:CreditAgreement min 0 cmns-dt:ExplicitDate. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasMaturityDate](https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasMaturityDate)
- `isAssignable[boolean]`: indicates whether the contract and the rights thereunder may be assigned by one of the signatories to some other party. FIBO restriction: fibo-fnd-agr-ctr:WrittenContract exactly 1 xsd:boolean. Model: [https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isAssignable](https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isAssignable)
- `isNegotiable[boolean]`: specifies whether a particular financial instrument is or is not transferable. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument exactly 1 xsd:boolean. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isNegotiable](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isNegotiable)
- `isLegallyRecordedIn[string]`: jurisdiction (country, county, state, province, city) in which the financial instrument is legally recorded for regulatory and/or tax purposes. Here: ISO 3166-1 alpha-2 or ISO 3166-2 code. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 cmns-rga:Jurisdiction. Model: [https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isLegallyRecordedIn](https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isLegallyRecordedIn)
- `isClassifiedBy[array]`: is systematically grouped based on characteristics by. E.g. the lender lien position (classifierClass fibo-loan-ln-ln:LenderLienPosition, hasTag fibo-loan-ln-ln:PrimaryLienPosition or fibo-loan-ln-ln:SubordinateLienPosition) or a CFI code. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-loan-ln-ln:LenderLienPosition; fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-sec-sec-cls:FinancialInstrumentClassifier; fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-arr-cls:IndustrySectorClassifier. Model: [https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy](https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasBorrower`
- `hasInterestPaymentTerms`
- `hasLender`
- `hasPrincipalAmount`
- `hasRepaymentTerms`
- `id`
- `isAssignable`
- `isDenominatedIn`
- `isIssuedBy`
- `isNegotiable`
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
Loan:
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
      - Loan
      description: NGSI-LD Entity type. It must be equal to 'Loan'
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
      description: 'has an identifier that is unique within some context. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fbc-fi-fi:FinancialInstrumentIdentifier.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Identifiers/isIdentifiedBy
    hasLender:
      type: string
      format: uri
      description: 'relates a contract, such as a debt instrument or credit agreement, to one or more parties that are financing the debt. Points to the LegalEntity playing the lender role. FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:Lender.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasLender
    hasBorrower:
      type: array
      items:
        type: string
        format: uri
      description: 'relates a contract, such as a debt instrument or credit agreement, to one or more parties that are incurring the debt. Points to the LegalEntity entities playing the borrower role (natural persons are out of scope of this candidate). FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:Borrower.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasBorrower
    isIssuedBy:
      type: string
      format: uri
      description: 'indicates a functional entity or party responsible for circulating, distributing, or publishing something. For a loan, normally the lender. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fbc-fi-fi:Issuer.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Relations/Relations/isIssuedBy
    isServicedBy:
      type: string
      format: uri
      description: 'relates a loan to the financial service provider that services it. Points to the LegalEntity playing the servicer role. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-loan-ln-ln:Servicer.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isServicedBy
    hasGuarantor:
      type: array
      items:
        type: string
        format: uri
      description: 'relates the guarantor to the contract for which they are providing a guaranty. Points to LegalEntity entities playing the guarantor role. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-fbc-dae-gty:Guarantor.'
      x-ngsi:
        type: Relationship
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Guaranty/hasGuarantor
    hasPrincipalAmount:
      type: object
      required:
      - hasAmount
      - hasCurrency
      description: 'indicates the nominal amount of the loan that must be paid at or before maturity. FIBO restriction: fibo-loan-ln-ln:Loan some fibo-fnd-acc-cur:MonetaryAmount.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasPrincipalAmount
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
    isDenominatedIn:
      type: string
      pattern: ^[A-Z]{3}$
      description: 'indicates the currency in which the financial instrument was issued. Here: ISO 4217 code. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument some fibo-fnd-acc-cur:Currency.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isDenominatedIn
    hasCurrency:
      type: string
      pattern: ^[A-Z]{3}$
      description: 'specifies the medium of exchange value in which something, such as a monetary amount is denominated. Here: ISO 4217 code. FIBO restriction: fibo-fbc-dae-dbt:CreditAgreement min 0 fibo-fnd-acc-cur:Currency.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Accounting/CurrencyAmount/hasCurrency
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
    hasTotalClosingCosts:
      type: object
      required:
      - hasAmount
      - hasCurrency
      description: 'indicates the total the amount paid at the closing of a real estate transaction, i.e., at the time when the title to the property is conveyed (transferred) to the buyer. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-fnd-acc-cur:MonetaryAmount.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasTotalClosingCosts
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
    hasTotalPointsAndFees:
      type: object
      required:
      - hasAmount
      - hasCurrency
      description: 'indicates a form of pre-paid interest, charged by the lender as an alternative to charging a higher rate of interest on the mortgage loan. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-fnd-acc-cur:MonetaryAmount.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasTotalPointsAndFees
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
    hasInterestPaymentTerms:
      type: object
      description: 'indicates the specific terms related to interest payments on the principal as specified in the instrument or a related contract document. FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:InterestPaymentTerms.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/hasInterestPaymentTerms
      properties:
        hasInterestRate:
          type: number
          description: relates something, such as an agreement, or debt instrument, to the rate (typically annual) of interest that is to be paid by the debtor to the creditor on the debt Units:'P1' (percent per year). FIBO models the rate as an InterestRate object; flattened here to the nominal annual rate.
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestRate
        hasInterestRateCap:
          type: number
          description: relates something, such as an agreement, or debt instrument, to the upper bound (ceiling) rate (typically annual) of interest on variable-rate debt that is to be paid by the debtor to the creditor on the debt Units:'P1'.
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestRateCap
        hasAccrualBasis:
          type: string
          description: 'identifies the convention that defines how interest accrues on something, that is the number of days in a month and days in a year that are counted when performing interest accrual calculations Here: the day count convention name, e.g. ACT/360, 30/360.'
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasAccrualBasis
        hasInterestPaymentFrequency:
          type: string
          description: 'the frequency at which interest payments must be made on the debt Here: ISO 8601 duration, e.g. P1M, P3M.'
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestPaymentFrequency
        hasCompoundingFrequency:
          type: string
          description: 'the frequency at which interest is added to the principal of the debt over the course of the agreement Here: ISO 8601 duration.'
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasCompoundingFrequency
        hasInitialInterestAccrualDate:
          type: string
          format: date
          description: the date from which interest begins to accrue
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialInterestAccrualDate
        hasInitialInterestPaymentDate:
          type: string
          format: date
          description: the date on which the first interest payment is due
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialInterestPaymentDate
        hasInterestPaymentDay:
          type: integer
          minimum: 1
          maximum: 31
          description: the day of the month on which interest payments must be made on the debt
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInterestPaymentDay
    hasRepaymentTerms:
      type: object
      description: 'indicates the specific terms related to repayment of principal as specified in the instrument or a related contract document. FIBO restriction: fibo-fbc-fi-fi:DebtInstrument some fibo-fbc-dae-dbt:PrincipalRepaymentTerms.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/SEC/Debt/DebtInstruments/hasRepaymentTerms
      properties:
        hasPrincipalPaymentFrequency:
          type: string
          description: 'the frequency at which payments on the principal must be made Here: ISO 8601 duration, e.g. P1M.'
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalPaymentFrequency
        hasInitialPrincipalPaymentDate:
          type: string
          format: date
          description: the date on which the first payment against the principal is due
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialPrincipalPaymentDate
        hasPrincipalRepaymentDate:
          type: string
          format: date
          description: relates an instrument to the date by which the principal must be repaid in full
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalRepaymentDate
        hasPrincipalPaymentDay:
          type: integer
          minimum: 1
          maximum: 31
          description: the day of the month on which payments on the principal must be made
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasPrincipalPaymentDay
        hasBalloonPayment:
          type: boolean
          description: indicates whether the contractual terms include or would have included repayment of the outstanding principal sum at the end of a loan period, prior to which only partial or no payments were made on the principal
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasBalloonPayment
        isInitiallyPayable:
          type: boolean
          description: indicates whether the obligation arising from the covered loan was, or in the case of an application, would have been initially payable to the financial institution
          x-ngsi:
            model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isInitiallyPayable
    isInterestOnly:
      type: boolean
      description: 'indicates whether the contractual terms include or would have included interest only payments. FIBO restriction: fibo-loan-ln-ln:Loan min 0 xsd:boolean.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/isInterestOnly
    hasNegativeAmortization:
      type: boolean
      description: 'indicates whether the contractual terms include or would have included a feature that allows unpaid interest to be added to the balance of unpaid principal. FIBO restriction: fibo-loan-ln-ln:Loan min 0 xsd:boolean.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/LOAN/LoansGeneral/Loans/hasNegativeAmortization
    hasExecutionDate:
      type: string
      format: date
      description: 'indicates the date a contract has been signed by all the necessary parties. FIBO restriction: fibo-fnd-agr-ctr:WrittenContract min 0 cmns-dt:Date.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/hasExecutionDate
    hasEffectiveDate:
      type: string
      format: date
      description: 'indicates the date a contract, relationship, or policy comes into force. FIBO restriction: fibo-fnd-agr-ctr:Contract min 0 cmns-dt:Date.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/hasEffectiveDate
    hasInitialExchangeDate:
      type: string
      format: date
      description: 'indicates the specific date when the initial exchange of assets or funds takes place. FIBO restriction: fibo-fbc-dae-dbt:CreditAgreement min 0 cmns-dt:ExplicitDate.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasInitialExchangeDate
    hasMaturityDate:
      type: string
      format: date
      description: 'indicates the date on which the principal amount of an instrument is due to be repaid to the investor and interest or coupon payments stop, and/or the date on which the instrument may be redeemed. FIBO restriction: fibo-loan-ln-ln:Loan min 0 cmns-dt:ExplicitDate; fibo-fbc-dae-dbt:CreditAgreement min 0 cmns-dt:ExplicitDate.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/DebtAndEquities/Debt/hasMaturityDate
    isAssignable:
      type: boolean
      description: 'indicates whether the contract and the rights thereunder may be assigned by one of the signatories to some other party. FIBO restriction: fibo-fnd-agr-ctr:WrittenContract exactly 1 xsd:boolean.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FND/Agreements/Contracts/isAssignable
    isNegotiable:
      type: boolean
      description: 'specifies whether a particular financial instrument is or is not transferable. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument exactly 1 xsd:boolean.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isNegotiable
    isLegallyRecordedIn:
      type: string
      pattern: ^[A-Z]{2}(-[A-Z0-9]{1,3})?$
      description: 'jurisdiction (country, county, state, province, city) in which the financial instrument is legally recorded for regulatory and/or tax purposes. Here: ISO 3166-1 alpha-2 or ISO 3166-2 code. FIBO restriction: fibo-fbc-fi-fi:FinancialInstrument min 0 cmns-rga:Jurisdiction.'
      x-ngsi:
        type: Property
        model: https://spec.edmcouncil.org/fibo/ontology/FBC/FinancialInstruments/FinancialInstruments/isLegallyRecordedIn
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
      description: 'is systematically grouped based on characteristics by. E.g. the lender lien position (classifierClass fibo-loan-ln-ln:LenderLienPosition, hasTag fibo-loan-ln-ln:PrimaryLienPosition or fibo-loan-ln-ln:SubordinateLienPosition) or a CFI code. FIBO restriction: fibo-loan-ln-ln:Loan min 0 fibo-loan-ln-ln:LenderLienPosition; fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-sec-sec-cls:FinancialInstrumentClassifier; fibo-fbc-fi-fi:FinancialInstrument min 0 fibo-fnd-arr-cls:IndustrySectorClassifier.'
      x-ngsi:
        type: Property
        model: https://www.omg.org/spec/Commons/Classifiers/isClassifiedBy
  type: object
  description: debt instrument whereby one party extends money or credit to another party (or parties) with the understanding that the borrowed money will be repaid according to the terms of the contract (FIBO Production 2026Q3 class fibo-loan-ln-ln:Loan, 'loan'. Attributes derived from the OWL restrictions on this class and its superclasses fibo-fbc-dae-dbt:CreditAgreementRepaidPeriodically, fibo-fbc-dae-dbt:CreditAgreement, fibo-fnd-agr-ctr:WrittenContract, fibo-fnd-agr-ctr:Contract, fibo-fbc-fi-fi:DebtInstrument, fibo-fbc-fi-fi:FinancialInstrument; FIBO property names verbatim.)
  required:
  - id
  - type
  - hasLender
  - hasBorrower
  - isIssuedBy
  - hasPrincipalAmount
  - isDenominatedIn
  - hasInterestPaymentTerms
  - hasRepaymentTerms
  - isAssignable
  - isNegotiable
  x-version: 0.0.1
  x-model-tags: FIBO,EDMCouncil,Finance,Loan,Credit
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/Loan/schema.json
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

#### Loan NGSI-v2 key-values Example

Here is an example of a Loan in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Loan:example-bank-2026-000123",
  "type": "Loan",
  "isIdentifiedBy": [
    {
      "identifierClass": "cmns-id:Identifier",
      "hasTag": "2026-000123",
      "isRegisteredIn": "Example Bank AG loan book"
    }
  ],
  "hasLender": "urn:ngsi-ld:LegalEntity:example-bank-ag",
  "hasBorrower": [
    "urn:ngsi-ld:LegalEntity:example-manufacturing-ag"
  ],
  "isIssuedBy": "urn:ngsi-ld:LegalEntity:example-bank-ag",
  "hasPrincipalAmount": {
    "hasAmount": 5000000.0,
    "hasCurrency": "EUR"
  },
  "isDenominatedIn": "EUR",
  "hasInterestPaymentTerms": {
    "hasInterestRate": 4.25,
    "hasAccrualBasis": "ACT/360",
    "hasInterestPaymentFrequency": "P3M",
    "hasInitialInterestAccrualDate": "2026-07-01",
    "hasInitialInterestPaymentDate": "2026-09-30"
  },
  "hasRepaymentTerms": {
    "hasPrincipalPaymentFrequency": "P3M",
    "hasInitialPrincipalPaymentDate": "2027-03-31",
    "hasBalloonPayment": false
  },
  "isInterestOnly": false,
  "hasNegativeAmortization": false,
  "hasExecutionDate": "2026-06-24",
  "hasEffectiveDate": "2026-07-01",
  "hasInitialExchangeDate": "2026-07-01",
  "hasMaturityDate": "2031-06-30",
  "isAssignable": true,
  "isNegotiable": false,
  "isLegallyRecordedIn": "DE",
  "isClassifiedBy": [
    {
      "classifierClass": "fibo-loan-ln-ln:LenderLienPosition",
      "hasTag": "fibo-loan-ln-ln:PrimaryLienPosition"
    }
  ],
  "source": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT."
}
```

</details>

#### Loan NGSI-v2 normalized Example

Here is an example of a Loan in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Loan:example-bank-2026-000123",
  "type": "Loan",
  "isIdentifiedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "identifierClass": "cmns-id:Identifier",
        "hasTag": "2026-000123",
        "isRegisteredIn": "Example Bank AG loan book"
      }
    ]
  },
  "hasLender": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:example-bank-ag"
  },
  "hasBorrower": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalEntity:example-manufacturing-ag"
    ]
  },
  "isIssuedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalEntity:example-bank-ag"
  },
  "hasPrincipalAmount": {
    "type": "StructuredValue",
    "value": {
      "hasAmount": 5000000.0,
      "hasCurrency": "EUR"
    }
  },
  "isDenominatedIn": {
    "type": "Text",
    "value": "EUR"
  },
  "hasInterestPaymentTerms": {
    "type": "StructuredValue",
    "value": {
      "hasInterestRate": 4.25,
      "hasAccrualBasis": "ACT/360",
      "hasInterestPaymentFrequency": "P3M",
      "hasInitialInterestAccrualDate": "2026-07-01",
      "hasInitialInterestPaymentDate": "2026-09-30"
    }
  },
  "hasRepaymentTerms": {
    "type": "StructuredValue",
    "value": {
      "hasPrincipalPaymentFrequency": "P3M",
      "hasInitialPrincipalPaymentDate": "2027-03-31",
      "hasBalloonPayment": false
    }
  },
  "isInterestOnly": {
    "type": "Boolean",
    "value": false
  },
  "hasNegativeAmortization": {
    "type": "Boolean",
    "value": false
  },
  "hasExecutionDate": {
    "type": "DateTime",
    "value": "2026-06-24"
  },
  "hasEffectiveDate": {
    "type": "DateTime",
    "value": "2026-07-01"
  },
  "hasInitialExchangeDate": {
    "type": "DateTime",
    "value": "2026-07-01"
  },
  "hasMaturityDate": {
    "type": "DateTime",
    "value": "2031-06-30"
  },
  "isAssignable": {
    "type": "Boolean",
    "value": true
  },
  "isNegotiable": {
    "type": "Boolean",
    "value": false
  },
  "isLegallyRecordedIn": {
    "type": "Text",
    "value": "DE"
  },
  "isClassifiedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "classifierClass": "fibo-loan-ln-ln:LenderLienPosition",
        "hasTag": "fibo-loan-ln-ln:PrimaryLienPosition"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT."
  }
}
```

</details>

#### Loan NGSI-LD key-values Example

Here is an example of a Loan in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Loan:example-bank-2026-000123",
  "type": "Loan",
  "isIdentifiedBy": [
    {
      "identifierClass": "cmns-id:Identifier",
      "hasTag": "2026-000123",
      "isRegisteredIn": "Example Bank AG loan book"
    }
  ],
  "hasLender": "urn:ngsi-ld:LegalEntity:example-bank-ag",
  "hasBorrower": [
    "urn:ngsi-ld:LegalEntity:example-manufacturing-ag"
  ],
  "isIssuedBy": "urn:ngsi-ld:LegalEntity:example-bank-ag",
  "hasPrincipalAmount": {
    "hasAmount": 5000000.0,
    "hasCurrency": "EUR"
  },
  "isDenominatedIn": "EUR",
  "hasInterestPaymentTerms": {
    "hasInterestRate": 4.25,
    "hasAccrualBasis": "ACT/360",
    "hasInterestPaymentFrequency": "P3M",
    "hasInitialInterestAccrualDate": "2026-07-01",
    "hasInitialInterestPaymentDate": "2026-09-30"
  },
  "hasRepaymentTerms": {
    "hasPrincipalPaymentFrequency": "P3M",
    "hasInitialPrincipalPaymentDate": "2027-03-31",
    "hasBalloonPayment": false
  },
  "isInterestOnly": false,
  "hasNegativeAmortization": false,
  "hasExecutionDate": "2026-06-24",
  "hasEffectiveDate": "2026-07-01",
  "hasInitialExchangeDate": "2026-07-01",
  "hasMaturityDate": "2031-06-30",
  "isAssignable": true,
  "isNegotiable": false,
  "isLegallyRecordedIn": "DE",
  "isClassifiedBy": [
    {
      "classifierClass": "fibo-loan-ln-ln:LenderLienPosition",
      "hasTag": "fibo-loan-ln-ln:PrimaryLienPosition"
    }
  ],
  "source": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/Loan/context.jsonld"
  ]
}
```

</details>

#### Loan NGSI-LD normalized Example

Here is an example of a Loan in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Loan:example-bank-2026-000123",
  "type": "Loan",
  "isIdentifiedBy": {
    "type": "Property",
    "value": [
      {
        "identifierClass": "cmns-id:Identifier",
        "hasTag": "2026-000123",
        "isRegisteredIn": "Example Bank AG loan book"
      }
    ]
  },
  "hasLender": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:example-bank-ag"
  },
  "hasBorrower": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalEntity:example-manufacturing-ag"
    ]
  },
  "isIssuedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalEntity:example-bank-ag"
  },
  "hasPrincipalAmount": {
    "type": "Property",
    "value": {
      "hasAmount": 5000000.0,
      "hasCurrency": "EUR"
    }
  },
  "isDenominatedIn": {
    "type": "Property",
    "value": "EUR"
  },
  "hasInterestPaymentTerms": {
    "type": "Property",
    "value": {
      "hasInterestRate": 4.25,
      "hasAccrualBasis": "ACT/360",
      "hasInterestPaymentFrequency": "P3M",
      "hasInitialInterestAccrualDate": "2026-07-01",
      "hasInitialInterestPaymentDate": "2026-09-30"
    }
  },
  "hasRepaymentTerms": {
    "type": "Property",
    "value": {
      "hasPrincipalPaymentFrequency": "P3M",
      "hasInitialPrincipalPaymentDate": "2027-03-31",
      "hasBalloonPayment": false
    }
  },
  "isInterestOnly": {
    "type": "Property",
    "value": false
  },
  "hasNegativeAmortization": {
    "type": "Property",
    "value": false
  },
  "hasExecutionDate": {
    "type": "Property",
    "value": "2026-06-24"
  },
  "hasEffectiveDate": {
    "type": "Property",
    "value": "2026-07-01"
  },
  "hasInitialExchangeDate": {
    "type": "Property",
    "value": "2026-07-01"
  },
  "hasMaturityDate": {
    "type": "Property",
    "value": "2031-06-30"
  },
  "isAssignable": {
    "type": "Property",
    "value": true
  },
  "isNegotiable": {
    "type": "Property",
    "value": false
  },
  "isLegallyRecordedIn": {
    "type": "Property",
    "value": "DE"
  },
  "isClassifiedBy": {
    "type": "Property",
    "value": [
      {
        "classifierClass": "fibo-loan-ln-ln:LenderLienPosition",
        "hasTag": "fibo-loan-ln-ln:PrimaryLienPosition"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (fictitious companies, amounts and terms; no real identifiers). Vocabulary: FIBO Production 2026Q3, EDM Council, MIT."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/fibo/models/Loan/context.jsonld"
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
