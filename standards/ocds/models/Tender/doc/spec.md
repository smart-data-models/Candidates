<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Tender
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Data regarding tender process - publicly inviting prospective contractors to submit bids for evaluation and selecting a winner or winners. (Open Contracting Data Standard 1.1.5, Tender: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender. Field names are kept verbatim except 'id' -&gt; 'ocdsId' and 'value' -&gt; 'ocdsValue'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD). Built from the OCDS identifiers, see the model notes.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Tender'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `ocid[string]`: Open Contracting ID. A globally unique identifier for this Open Contracting Process. Composed of an ocid prefix and an identifier for the contracting process. For more information see the [Open Contracting Identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) Not a field of this OCDS object: added so that the entity can be found by contracting process (in OCDS the object is nested in a release that carries the ocid). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/properties/ocid](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/properties/ocid)
- `ocdsId[*]`: Tender ID. An identifier for this tender process. This may be the same as the ocid, or may be an internal identifier for this tender. OCDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/id](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/id)
- `title[string]`: Tender title. A title for this tender. This will often be used by applications as a headline to attract interest, and to help analysts understand the nature of this procurement. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/title](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/title)
- `description[string]`: Tender description. A summary description of the tender. This complements any structured information provided using the items array. Descriptions should be short and easy to read. Avoid using ALL CAPS. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/description](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/description)
- `status[string]`: Tender status. The current status of the tender, from the closed [tenderStatus](https://standard.open-contracting.org/1.1/en/schema/codelists/#tender-status) codelist. (OCDS closed codelist tenderStatus.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/status](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/status)
- `procuringEntity[uri]`: Procuring entity. The entity managing the procurement. This may be different from the buyer who pays for, or uses, the items being procured. In OCDS this is an embedded OrganizationReference; here it points to the Organization entity. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procuringEntity](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procuringEntity)
- `items[array]`: Items to be procured. The goods and services to be purchased, broken into line items wherever possible. Items should not be duplicated, but the quantity specified instead. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/items](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/items)
- `ocdsValue[object]`: Value. The total upper estimated value of the procurement. A negative value indicates that the contracting process may involve payments from the supplier to the buyer (commonly used in concession contracts). OCDS field 'value', renamed because 'value' is reserved in NGSI-LD. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/value](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/value)
  - `amount[number]`: Amount as a number.
  - `currency[string]`: The currency of the amount, from the closed [currency](https://standard.open-contracting.org/1.1/en/schema/codelists/#currency) codelist. (OCDS closed codelist currency.csv.)
- `minValue[object]`: Minimum value. The minimum estimated value of the procurement. A negative value indicates that the contracting process may involve payments from the supplier to the buyer (commonly used in concession contracts). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/minValue](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/minValue)
  - `amount[number]`: Amount as a number.
  - `currency[string]`: The currency of the amount, from the closed [currency](https://standard.open-contracting.org/1.1/en/schema/codelists/#currency) codelist. (OCDS closed codelist currency.csv.)
- `procurementMethod[string]`: Procurement method. The procurement method, from the closed [method](https://standard.open-contracting.org/1.1/en/schema/codelists/#method) codelist. (OCDS closed codelist method.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethod)
- `procurementMethodDetails[string]`: Procurement method details. Additional detail on the procurement method used. This field can be used to provide the local name of the particular procurement method used. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethodDetails](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethodDetails)
- `procurementMethodRationale[string]`: Procurement method rationale. Rationale for the chosen procurement method. This is especially important to provide a justification in the case of limited tenders or direct awards. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethodRationale](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethodRationale)
- `mainProcurementCategory[string]`: Main procurement category. The primary category describing the main object of this contracting process, from the closed [procurementCategory](https://standard.open-contracting.org/1.1/en/schema/codelists/#procurement-category) codelist. (OCDS closed codelist procurementCategory.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/mainProcurementCategory](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/mainProcurementCategory)
- `additionalProcurementCategories[array]`: Additional procurement categories. Any additional categories describing the objects of this contracting process, using the open [extendedProcurementCategory](https://standard.open-contracting.org/1.1/en/schema/codelists/#extended-procurement-category) codelist. (OCDS open codelist extendedProcurementCategory.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/additionalProcurementCategories](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/additionalProcurementCategories)
- `awardCriteria[string]`: Award criteria. The award criteria for the procurement, using the open [awardCriteria](https://standard.open-contracting.org/1.1/en/schema/codelists/#award-criteria) codelist. (OCDS open codelist awardCriteria.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardCriteria](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardCriteria)
- `awardCriteriaDetails[string]`: Award criteria details. Any detailed or further information on the award or selection criteria. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardCriteriaDetails](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardCriteriaDetails)
- `submissionMethod[array]`: Submission method. The methods by which bids are submitted, using the open [submissionMethod](https://standard.open-contracting.org/1.1/en/schema/codelists/#submission-method) codelist. (OCDS open codelist submissionMethod.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/submissionMethod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/submissionMethod)
- `submissionMethodDetails[string]`: Submission method details. Any detailed or further information on the submission method. This can include the address, e-mail address or online service to which bids are submitted, and any special requirements to be followed for submissions. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/submissionMethodDetails](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/submissionMethodDetails)
- `tenderPeriod[object]`: Tender period. The period when the tender is open for submissions. The end date is the closing date for tender submissions. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/tenderPeriod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/tenderPeriod)
  - `startDate[date-time]`: The start date for the period. When known, a precise start date must be provided.
  - `endDate[date-time]`: The end date for the period. When known, a precise end date must be provided.
  - `maxExtentDate[date-time]`: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
  - `durationInDays[integer]`: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
- `enquiryPeriod[object]`: Enquiry period. The period during which potential bidders may submit questions and requests for clarification to the entity managing procurement. Details of how to submit enquiries should be provided in attached notices, or in submissionMethodDetails. Structured dates for when responses to questions will be made can be provided using tender milestones. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/enquiryPeriod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/enquiryPeriod)
  - `startDate[date-time]`: The start date for the period. When known, a precise start date must be provided.
  - `endDate[date-time]`: The end date for the period. When known, a precise end date must be provided.
  - `maxExtentDate[date-time]`: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
  - `durationInDays[integer]`: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
- `hasEnquiries[boolean]`: Has enquiries?. A true/false field to indicate whether any enquiries were received during the tender process. Structured information on enquiries that were received, and responses to them, can be provided using the enquiries extension. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/hasEnquiries](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/hasEnquiries)
- `eligibilityCriteria[string]`: Eligibility criteria. A description of any eligibility criteria for potential suppliers. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/eligibilityCriteria](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/eligibilityCriteria)
- `awardPeriod[object]`: Evaluation and award period. The period for decision making regarding the contract award. The end date should be the date on which an award decision is due to be finalized. The start date may be used to indicate the start of an evaluation period. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardPeriod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardPeriod)
  - `startDate[date-time]`: The start date for the period. When known, a precise start date must be provided.
  - `endDate[date-time]`: The end date for the period. When known, a precise end date must be provided.
  - `maxExtentDate[date-time]`: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
  - `durationInDays[integer]`: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
- `contractPeriod[object]`: Contract period. The period over which the contract is estimated or required to be active. If the tender does not specify explicit dates, the duration field may be used. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/contractPeriod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/contractPeriod)
  - `startDate[date-time]`: The start date for the period. When known, a precise start date must be provided.
  - `endDate[date-time]`: The end date for the period. When known, a precise end date must be provided.
  - `maxExtentDate[date-time]`: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
  - `durationInDays[integer]`: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
- `numberOfTenderers[integer]`: Number of tenderers. The number of parties who submit a bid. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/numberOfTenderers](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/numberOfTenderers)
- `tenderers[array]`: Tenderers. All parties who submit a bid on a tender. More detailed information on bids and the bidding organization can be provided using the bid extension. In OCDS this is an embedded OrganizationReference; here it points to the Organization entities. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/tenderers](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/tenderers)
- `documents[array]`: Documents. All documents and attachments related to the tender, including any notices. See the [documentType](https://standard.open-contracting.org/1.1/en/schema/codelists/#document-type) codelist for details of potential documents to include. Common documents include official legal notices of tender, technical specifications, evaluation criteria, and, as a tender process progresses, clarifications and replies to queries. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/documents](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/documents)
- `milestones[array]`: Milestones. A list of milestones associated with the tender. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/milestones](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/milestones)
- `amendments[array]`: Amendments. A tender amendment is a formal change to the tender, and generally involves the publication of a new tender notice/release. The rationale and a description of the changes made can be provided here. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/amendments](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/amendments)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `ocdsId`
- `ocid`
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
Tender:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity (NGSI-LD). Built from the OCDS identifiers, see the model notes.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Tender
      description: NGSI-LD Entity type. It must be equal to 'Tender'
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
    ocid:
      type: string
      description: 'Open Contracting ID. A globally unique identifier for this Open Contracting Process. Composed of an ocid prefix and an identifier for the contracting process. For more information see the [Open Contracting Identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) Not a field of this OCDS object: added so that the entity can be found by contracting process (in OCDS the object is nested in a release that carries the ocid).'
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/properties/ocid
    ocdsId:
      description: Tender ID. An identifier for this tender process. This may be the same as the ocid, or may be an internal identifier for this tender. OCDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/id
      type:
      - string
      - integer
      minLength: 1
    title:
      description: Tender title. A title for this tender. This will often be used by applications as a headline to attract interest, and to help analysts understand the nature of this procurement.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/title
      type: string
    description:
      description: Tender description. A summary description of the tender. This complements any structured information provided using the items array. Descriptions should be short and easy to read. Avoid using ALL CAPS.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/description
      type: string
    status:
      description: Tender status. The current status of the tender, from the closed [tenderStatus](https://standard.open-contracting.org/1.1/en/schema/codelists/#tender-status) codelist. (OCDS closed codelist tenderStatus.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/status
      type: string
      enum:
      - planning
      - planned
      - active
      - cancelled
      - unsuccessful
      - complete
      - withdrawn
    procuringEntity:
      type: string
      format: uri
      description: Procuring entity. The entity managing the procurement. This may be different from the buyer who pays for, or uses, the items being procured. In OCDS this is an embedded OrganizationReference; here it points to the Organization entity.
      x-ngsi:
        type: Relationship
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procuringEntity
    items:
      description: Items to be procured. The goods and services to be purchased, broken into line items wherever possible. Items should not be duplicated, but the quantity specified instead.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/items
      type: array
      items:
        title: Item
        type: object
        description: A good, service, or work to be contracted.
        required:
        - id
        properties:
          id:
            title: ID
            description: A local identifier to reference and merge the items by. Must be unique within a given array of items.
            type:
            - string
            - integer
            minLength: 1
          description:
            title: Description
            description: A description of the goods, services to be provided.
            type: string
          classification:
            title: Classification
            description: The primary classification for the item.
            type: object
            properties:
              scheme:
                title: Scheme
                description: The scheme or codelist from which the classification code is taken. For line item classifications, this uses the open [itemClassificationScheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#item-classification-scheme) codelist. (OCDS open codelist itemClassificationScheme.csv.)
                type: string
              id:
                title: ID
                description: The classification code taken from the scheme.
                type:
                - string
                - integer
              description:
                title: Description
                description: A textual description or title for the classification code.
                type: string
              uri:
                title: URI
                description: A URI to uniquely identify the classification code.
                type: string
                format: uri
          additionalClassifications:
            title: Additional classifications
            description: An array of additional classifications for the item.
            type: array
            items:
              title: Classification
              description: 'A classification consists of at least two parts: an identifier for the list (scheme) from which the classification is taken, and an identifier for the category from that list being applied. It is useful to also publish a text label and/or URI that users can draw on to interpret the classification.'
              type: object
              properties:
                scheme:
                  title: Scheme
                  description: The scheme or codelist from which the classification code is taken. For line item classifications, this uses the open [itemClassificationScheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#item-classification-scheme) codelist. (OCDS open codelist itemClassificationScheme.csv.)
                  type: string
                id:
                  title: ID
                  description: The classification code taken from the scheme.
                  type:
                  - string
                  - integer
                description:
                  title: Description
                  description: A textual description or title for the classification code.
                  type: string
                uri:
                  title: URI
                  description: A URI to uniquely identify the classification code.
                  type: string
                  format: uri
            uniqueItems: true
          quantity:
            title: Quantity
            description: The number of units to be provided.
            type: number
          unit:
            title: Unit
            description: A description of the unit in which the supplies, services or works are provided (e.g. hours, kilograms) and the unit-price.
            type: object
            properties:
              scheme:
                title: Scheme
                description: The list from which identifiers for units of measure are taken, using the open [unitClassificationScheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#unit-classification-scheme) codelist. 'UNCEFACT' is recommended. (OCDS open codelist unitClassificationScheme.csv.)
                type: string
              id:
                title: ID
                description: The identifier from the codelist referenced in the `scheme` field. Check the [unitClassificationScheme](https://standard.open-contracting.org/1.1/en/schema/codelists/#unit-classification-scheme) codelist for details of how to find and use identifiers from the scheme in use.
                type: string
              name:
                title: Name
                description: Name of the unit.
                type: string
              value:
                title: Value
                description: The monetary value of a single unit.
                type: object
                properties:
                  amount:
                    title: Amount
                    description: Amount as a number.
                    type: number
                  currency:
                    title: Currency
                    description: The currency of the amount, from the closed [currency](https://standard.open-contracting.org/1.1/en/schema/codelists/#currency) codelist. (OCDS closed codelist currency.csv.)
                    type: string
                    enum:
                    - ADP
                    - AED
                    - AFA
                    - AFN
                    - ALK
                    - ALL
                    - AMD
                    - ANG
                    - AOA
                    - AOK
                    - AON
                    - AOR
                    - ARA
                    - ARP
                    - ARS
                    - ARY
                    - ATS
                    - AUD
                    - AWG
                    - AYM
                    - AZM
                    - AZN
                    - BAD
                    - BAM
                    - BBD
                    - BDT
                    - BEC
                    - BEF
                    - BEL
                    - BGJ
                    - BGK
                    - BGL
                    - BGN
                    - BHD
                    - BIF
                    - BMD
                    - BND
                    - BOB
                    - BOP
                    - BOV
                    - BRB
                    - BRC
                    - BRE
                    - BRL
                    - BRN
                    - BRR
                    - BSD
                    - BTN
                    - BUK
                    - BWP
                    - BYB
                    - BYN
                    - BYR
                    - BZD
                    - CAD
                    - CDF
                    - CHC
                    - CHE
                    - CHF
                    - CHW
                    - CLF
                    - CLP
                    - CNY
                    - COP
                    - COU
                    - CRC
                    - CSD
                    - CSJ
                    - CSK
                    - CUC
                    - CUP
                    - CVE
                    - CYP
                    - CZK
                    - DDM
                    - DEM
                    - DJF
                    - DKK
                    - DOP
                    - DZD
                    - ECS
                    - ECV
                    - EEK
                    - EGP
                    - ERN
                    - ESA
                    - ESB
                    - ESP
                    - ETB
                    - EUR
                    - FIM
                    - FJD
                    - FKP
                    - FRF
                    - GBP
                    - GEK
                    - GEL
                    - GHC
                    - GHP
                    - GHS
                    - GIP
                    - GMD
                    - GNE
                    - GNF
                    - GNS
                    - GQE
                    - GRD
                    - GTQ
                    - GWE
                    - GWP
                    - GYD
                    - HKD
                    - HNL
                    - HRD
                    - HRK
                    - HTG
                    - HUF
                    - IDR
                    - IEP
                    - ILP
                    - ILR
                    - ILS
                    - INR
                    - IQD
                    - IRR
                    - ISJ
                    - ISK
                    - ITL
                    - JMD
                    - JOD
                    - JPY
                    - KES
                    - KGS
                    - KHR
                    - KMF
                    - KPW
                    - KRW
                    - KWD
                    - KYD
                    - KZT
                    - LAJ
                    - LAK
                    - LBP
                    - LKR
                    - LRD
                    - LSL
                    - LSM
                    - LTL
                    - LTT
                    - LUC
                    - LUF
                    - LUL
                    - LVL
                    - LVR
                    - LYD
                    - MAD
                    - MDL
                    - MGA
                    - MGF
                    - MKD
                    - MLF
                    - MMK
                    - MNT
                    - MOP
                    - MRO
                    - MRU
                    - MTL
                    - MTP
                    - MUR
                    - MVQ
                    - MVR
                    - MWK
                    - MXN
                    - MXP
                    - MXV
                    - MYR
                    - MZE
                    - MZM
                    - MZN
                    - NAD
                    - NGN
                    - NIC
                    - NIO
                    - NLG
                    - NOK
                    - NPR
                    - NZD
                    - OMR
                    - PAB
                    - PEH
                    - PEI
                    - PEN
                    - PES
                    - PGK
                    - PHP
                    - PKR
                    - PLN
                    - PLZ
                    - PTE
                    - PYG
                    - QAR
                    - RHD
                    - ROK
                    - ROL
                    - RON
                    - RSD
                    - RUB
                    - RUR
                    - RWF
                    - SAR
                    - SBD
                    - SCR
                    - SDD
                    - SDG
                    - SDP
                    - SEK
                    - SGD
                    - SHP
                    - SIT
                    - SKK
                    - SLL
                    - SOS
                    - SRD
                    - SRG
                    - SSP
                    - STD
                    - STN
                    - SUR
                    - SVC
                    - SYP
                    - SZL
                    - THB
                    - TJR
                    - TJS
                    - TMM
                    - TMT
                    - TND
                    - TOP
                    - TPE
                    - TRL
                    - TRY
                    - TTD
                    - TWD
                    - TZS
                    - UAH
                    - UAK
                    - UGS
                    - UGW
                    - UGX
                    - USD
                    - USN
                    - USS
                    - UYI
                    - UYN
                    - UYP
                    - UYU
                    - UYW
                    - UZS
                    - VEB
                    - VEF
                    - VES
                    - VNC
                    - VND
                    - VUV
                    - WST
                    - XAF
                    - XAG
                    - XAU
                    - XBA
                    - XBB
                    - XBC
                    - XBD
                    - XCD
                    - XDR
                    - XEU
                    - XFO
                    - XFU
                    - XOF
                    - XPD
                    - XPF
                    - XPT
                    - XRE
                    - XSU
                    - XTS
                    - XUA
                    - XXX
                    - YDD
                    - YER
                    - YUD
                    - YUM
                    - YUN
                    - ZAL
                    - ZAR
                    - ZMK
                    - ZMW
                    - ZRN
                    - ZRZ
                    - ZWC
                    - ZWD
                    - ZWL
                    - ZWN
                    - ZWR
              uri:
                title: URI
                description: The machine-readable URI for the unit of measure, provided by the scheme.
                format: uri
                type: string
      uniqueItems: true
    ocdsValue:
      description: Value. The total upper estimated value of the procurement. A negative value indicates that the contracting process may involve payments from the supplier to the buyer (commonly used in concession contracts). OCDS field 'value', renamed because 'value' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/value
      type: object
      properties:
        amount:
          title: Amount
          description: Amount as a number.
          type: number
        currency:
          title: Currency
          description: The currency of the amount, from the closed [currency](https://standard.open-contracting.org/1.1/en/schema/codelists/#currency) codelist. (OCDS closed codelist currency.csv.)
          type: string
          enum:
          - ADP
          - AED
          - AFA
          - AFN
          - ALK
          - ALL
          - AMD
          - ANG
          - AOA
          - AOK
          - AON
          - AOR
          - ARA
          - ARP
          - ARS
          - ARY
          - ATS
          - AUD
          - AWG
          - AYM
          - AZM
          - AZN
          - BAD
          - BAM
          - BBD
          - BDT
          - BEC
          - BEF
          - BEL
          - BGJ
          - BGK
          - BGL
          - BGN
          - BHD
          - BIF
          - BMD
          - BND
          - BOB
          - BOP
          - BOV
          - BRB
          - BRC
          - BRE
          - BRL
          - BRN
          - BRR
          - BSD
          - BTN
          - BUK
          - BWP
          - BYB
          - BYN
          - BYR
          - BZD
          - CAD
          - CDF
          - CHC
          - CHE
          - CHF
          - CHW
          - CLF
          - CLP
          - CNY
          - COP
          - COU
          - CRC
          - CSD
          - CSJ
          - CSK
          - CUC
          - CUP
          - CVE
          - CYP
          - CZK
          - DDM
          - DEM
          - DJF
          - DKK
          - DOP
          - DZD
          - ECS
          - ECV
          - EEK
          - EGP
          - ERN
          - ESA
          - ESB
          - ESP
          - ETB
          - EUR
          - FIM
          - FJD
          - FKP
          - FRF
          - GBP
          - GEK
          - GEL
          - GHC
          - GHP
          - GHS
          - GIP
          - GMD
          - GNE
          - GNF
          - GNS
          - GQE
          - GRD
          - GTQ
          - GWE
          - GWP
          - GYD
          - HKD
          - HNL
          - HRD
          - HRK
          - HTG
          - HUF
          - IDR
          - IEP
          - ILP
          - ILR
          - ILS
          - INR
          - IQD
          - IRR
          - ISJ
          - ISK
          - ITL
          - JMD
          - JOD
          - JPY
          - KES
          - KGS
          - KHR
          - KMF
          - KPW
          - KRW
          - KWD
          - KYD
          - KZT
          - LAJ
          - LAK
          - LBP
          - LKR
          - LRD
          - LSL
          - LSM
          - LTL
          - LTT
          - LUC
          - LUF
          - LUL
          - LVL
          - LVR
          - LYD
          - MAD
          - MDL
          - MGA
          - MGF
          - MKD
          - MLF
          - MMK
          - MNT
          - MOP
          - MRO
          - MRU
          - MTL
          - MTP
          - MUR
          - MVQ
          - MVR
          - MWK
          - MXN
          - MXP
          - MXV
          - MYR
          - MZE
          - MZM
          - MZN
          - NAD
          - NGN
          - NIC
          - NIO
          - NLG
          - NOK
          - NPR
          - NZD
          - OMR
          - PAB
          - PEH
          - PEI
          - PEN
          - PES
          - PGK
          - PHP
          - PKR
          - PLN
          - PLZ
          - PTE
          - PYG
          - QAR
          - RHD
          - ROK
          - ROL
          - RON
          - RSD
          - RUB
          - RUR
          - RWF
          - SAR
          - SBD
          - SCR
          - SDD
          - SDG
          - SDP
          - SEK
          - SGD
          - SHP
          - SIT
          - SKK
          - SLL
          - SOS
          - SRD
          - SRG
          - SSP
          - STD
          - STN
          - SUR
          - SVC
          - SYP
          - SZL
          - THB
          - TJR
          - TJS
          - TMM
          - TMT
          - TND
          - TOP
          - TPE
          - TRL
          - TRY
          - TTD
          - TWD
          - TZS
          - UAH
          - UAK
          - UGS
          - UGW
          - UGX
          - USD
          - USN
          - USS
          - UYI
          - UYN
          - UYP
          - UYU
          - UYW
          - UZS
          - VEB
          - VEF
          - VES
          - VNC
          - VND
          - VUV
          - WST
          - XAF
          - XAG
          - XAU
          - XBA
          - XBB
          - XBC
          - XBD
          - XCD
          - XDR
          - XEU
          - XFO
          - XFU
          - XOF
          - XPD
          - XPF
          - XPT
          - XRE
          - XSU
          - XTS
          - XUA
          - XXX
          - YDD
          - YER
          - YUD
          - YUM
          - YUN
          - ZAL
          - ZAR
          - ZMK
          - ZMW
          - ZRN
          - ZRZ
          - ZWC
          - ZWD
          - ZWL
          - ZWN
          - ZWR
    minValue:
      description: Minimum value. The minimum estimated value of the procurement. A negative value indicates that the contracting process may involve payments from the supplier to the buyer (commonly used in concession contracts).
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/minValue
      type: object
      properties:
        amount:
          title: Amount
          description: Amount as a number.
          type: number
        currency:
          title: Currency
          description: The currency of the amount, from the closed [currency](https://standard.open-contracting.org/1.1/en/schema/codelists/#currency) codelist. (OCDS closed codelist currency.csv.)
          type: string
          enum:
          - ADP
          - AED
          - AFA
          - AFN
          - ALK
          - ALL
          - AMD
          - ANG
          - AOA
          - AOK
          - AON
          - AOR
          - ARA
          - ARP
          - ARS
          - ARY
          - ATS
          - AUD
          - AWG
          - AYM
          - AZM
          - AZN
          - BAD
          - BAM
          - BBD
          - BDT
          - BEC
          - BEF
          - BEL
          - BGJ
          - BGK
          - BGL
          - BGN
          - BHD
          - BIF
          - BMD
          - BND
          - BOB
          - BOP
          - BOV
          - BRB
          - BRC
          - BRE
          - BRL
          - BRN
          - BRR
          - BSD
          - BTN
          - BUK
          - BWP
          - BYB
          - BYN
          - BYR
          - BZD
          - CAD
          - CDF
          - CHC
          - CHE
          - CHF
          - CHW
          - CLF
          - CLP
          - CNY
          - COP
          - COU
          - CRC
          - CSD
          - CSJ
          - CSK
          - CUC
          - CUP
          - CVE
          - CYP
          - CZK
          - DDM
          - DEM
          - DJF
          - DKK
          - DOP
          - DZD
          - ECS
          - ECV
          - EEK
          - EGP
          - ERN
          - ESA
          - ESB
          - ESP
          - ETB
          - EUR
          - FIM
          - FJD
          - FKP
          - FRF
          - GBP
          - GEK
          - GEL
          - GHC
          - GHP
          - GHS
          - GIP
          - GMD
          - GNE
          - GNF
          - GNS
          - GQE
          - GRD
          - GTQ
          - GWE
          - GWP
          - GYD
          - HKD
          - HNL
          - HRD
          - HRK
          - HTG
          - HUF
          - IDR
          - IEP
          - ILP
          - ILR
          - ILS
          - INR
          - IQD
          - IRR
          - ISJ
          - ISK
          - ITL
          - JMD
          - JOD
          - JPY
          - KES
          - KGS
          - KHR
          - KMF
          - KPW
          - KRW
          - KWD
          - KYD
          - KZT
          - LAJ
          - LAK
          - LBP
          - LKR
          - LRD
          - LSL
          - LSM
          - LTL
          - LTT
          - LUC
          - LUF
          - LUL
          - LVL
          - LVR
          - LYD
          - MAD
          - MDL
          - MGA
          - MGF
          - MKD
          - MLF
          - MMK
          - MNT
          - MOP
          - MRO
          - MRU
          - MTL
          - MTP
          - MUR
          - MVQ
          - MVR
          - MWK
          - MXN
          - MXP
          - MXV
          - MYR
          - MZE
          - MZM
          - MZN
          - NAD
          - NGN
          - NIC
          - NIO
          - NLG
          - NOK
          - NPR
          - NZD
          - OMR
          - PAB
          - PEH
          - PEI
          - PEN
          - PES
          - PGK
          - PHP
          - PKR
          - PLN
          - PLZ
          - PTE
          - PYG
          - QAR
          - RHD
          - ROK
          - ROL
          - RON
          - RSD
          - RUB
          - RUR
          - RWF
          - SAR
          - SBD
          - SCR
          - SDD
          - SDG
          - SDP
          - SEK
          - SGD
          - SHP
          - SIT
          - SKK
          - SLL
          - SOS
          - SRD
          - SRG
          - SSP
          - STD
          - STN
          - SUR
          - SVC
          - SYP
          - SZL
          - THB
          - TJR
          - TJS
          - TMM
          - TMT
          - TND
          - TOP
          - TPE
          - TRL
          - TRY
          - TTD
          - TWD
          - TZS
          - UAH
          - UAK
          - UGS
          - UGW
          - UGX
          - USD
          - USN
          - USS
          - UYI
          - UYN
          - UYP
          - UYU
          - UYW
          - UZS
          - VEB
          - VEF
          - VES
          - VNC
          - VND
          - VUV
          - WST
          - XAF
          - XAG
          - XAU
          - XBA
          - XBB
          - XBC
          - XBD
          - XCD
          - XDR
          - XEU
          - XFO
          - XFU
          - XOF
          - XPD
          - XPF
          - XPT
          - XRE
          - XSU
          - XTS
          - XUA
          - XXX
          - YDD
          - YER
          - YUD
          - YUM
          - YUN
          - ZAL
          - ZAR
          - ZMK
          - ZMW
          - ZRN
          - ZRZ
          - ZWC
          - ZWD
          - ZWL
          - ZWN
          - ZWR
    procurementMethod:
      description: Procurement method. The procurement method, from the closed [method](https://standard.open-contracting.org/1.1/en/schema/codelists/#method) codelist. (OCDS closed codelist method.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethod
      type: string
      enum:
      - open
      - selective
      - limited
      - direct
    procurementMethodDetails:
      description: Procurement method details. Additional detail on the procurement method used. This field can be used to provide the local name of the particular procurement method used.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethodDetails
      type: string
    procurementMethodRationale:
      description: Procurement method rationale. Rationale for the chosen procurement method. This is especially important to provide a justification in the case of limited tenders or direct awards.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/procurementMethodRationale
      type: string
    mainProcurementCategory:
      description: Main procurement category. The primary category describing the main object of this contracting process, from the closed [procurementCategory](https://standard.open-contracting.org/1.1/en/schema/codelists/#procurement-category) codelist. (OCDS closed codelist procurementCategory.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/mainProcurementCategory
      type: string
      enum:
      - goods
      - works
      - services
    additionalProcurementCategories:
      description: Additional procurement categories. Any additional categories describing the objects of this contracting process, using the open [extendedProcurementCategory](https://standard.open-contracting.org/1.1/en/schema/codelists/#extended-procurement-category) codelist. (OCDS open codelist extendedProcurementCategory.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/additionalProcurementCategories
      type: array
      items:
        type: string
    awardCriteria:
      description: Award criteria. The award criteria for the procurement, using the open [awardCriteria](https://standard.open-contracting.org/1.1/en/schema/codelists/#award-criteria) codelist. (OCDS open codelist awardCriteria.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardCriteria
      type: string
    awardCriteriaDetails:
      description: Award criteria details. Any detailed or further information on the award or selection criteria.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardCriteriaDetails
      type: string
    submissionMethod:
      description: Submission method. The methods by which bids are submitted, using the open [submissionMethod](https://standard.open-contracting.org/1.1/en/schema/codelists/#submission-method) codelist. (OCDS open codelist submissionMethod.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/submissionMethod
      type: array
      items:
        type: string
    submissionMethodDetails:
      description: Submission method details. Any detailed or further information on the submission method. This can include the address, e-mail address or online service to which bids are submitted, and any special requirements to be followed for submissions.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/submissionMethodDetails
      type: string
    tenderPeriod:
      description: Tender period. The period when the tender is open for submissions. The end date is the closing date for tender submissions.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/tenderPeriod
      type: object
      properties:
        startDate:
          title: Start date
          description: The start date for the period. When known, a precise start date must be provided.
          type: string
          format: date-time
        endDate:
          title: End date
          description: The end date for the period. When known, a precise end date must be provided.
          type: string
          format: date-time
        maxExtentDate:
          description: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
          format: date-time
          title: Maximum extent
          type: string
        durationInDays:
          description: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
          title: Duration (days)
          type: integer
    enquiryPeriod:
      description: Enquiry period. The period during which potential bidders may submit questions and requests for clarification to the entity managing procurement. Details of how to submit enquiries should be provided in attached notices, or in submissionMethodDetails. Structured dates for when responses to questions will be made can be provided using tender milestones.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/enquiryPeriod
      type: object
      properties:
        startDate:
          title: Start date
          description: The start date for the period. When known, a precise start date must be provided.
          type: string
          format: date-time
        endDate:
          title: End date
          description: The end date for the period. When known, a precise end date must be provided.
          type: string
          format: date-time
        maxExtentDate:
          description: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
          format: date-time
          title: Maximum extent
          type: string
        durationInDays:
          description: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
          title: Duration (days)
          type: integer
    hasEnquiries:
      description: Has enquiries?. A true/false field to indicate whether any enquiries were received during the tender process. Structured information on enquiries that were received, and responses to them, can be provided using the enquiries extension.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/hasEnquiries
      type: boolean
    eligibilityCriteria:
      description: Eligibility criteria. A description of any eligibility criteria for potential suppliers.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/eligibilityCriteria
      type: string
    awardPeriod:
      description: Evaluation and award period. The period for decision making regarding the contract award. The end date should be the date on which an award decision is due to be finalized. The start date may be used to indicate the start of an evaluation period.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/awardPeriod
      type: object
      properties:
        startDate:
          title: Start date
          description: The start date for the period. When known, a precise start date must be provided.
          type: string
          format: date-time
        endDate:
          title: End date
          description: The end date for the period. When known, a precise end date must be provided.
          type: string
          format: date-time
        maxExtentDate:
          description: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
          format: date-time
          title: Maximum extent
          type: string
        durationInDays:
          description: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
          title: Duration (days)
          type: integer
    contractPeriod:
      description: Contract period. The period over which the contract is estimated or required to be active. If the tender does not specify explicit dates, the duration field may be used.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/contractPeriod
      type: object
      properties:
        startDate:
          title: Start date
          description: The start date for the period. When known, a precise start date must be provided.
          type: string
          format: date-time
        endDate:
          title: End date
          description: The end date for the period. When known, a precise end date must be provided.
          type: string
          format: date-time
        maxExtentDate:
          description: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
          format: date-time
          title: Maximum extent
          type: string
        durationInDays:
          description: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
          title: Duration (days)
          type: integer
    numberOfTenderers:
      description: Number of tenderers. The number of parties who submit a bid.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/numberOfTenderers
      type: integer
    tenderers:
      type: array
      items:
        type: string
        format: uri
      description: Tenderers. All parties who submit a bid on a tender. More detailed information on bids and the bidding organization can be provided using the bid extension. In OCDS this is an embedded OrganizationReference; here it points to the Organization entities.
      x-ngsi:
        type: Relationship
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/tenderers
    documents:
      description: Documents. All documents and attachments related to the tender, including any notices. See the [documentType](https://standard.open-contracting.org/1.1/en/schema/codelists/#document-type) codelist for details of potential documents to include. Common documents include official legal notices of tender, technical specifications, evaluation criteria, and, as a tender process progresses, clarifications and replies to queries.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/documents
      type: array
      items:
        type: object
        title: Document
        description: Links to, or descriptions of, external documents can be attached at various locations within the standard. Documents can be supporting information, formal notices, downloadable forms, or any other kind of resource that ought to be made public as part of full open contracting.
        required:
        - id
        properties:
          id:
            title: ID
            description: A local, unique identifier for this document. This field is used to keep track of multiple revisions of a document through the compilation from release to record mechanism.
            type:
            - string
            - integer
            minLength: 1
          documentType:
            title: Document type
            description: A classification of the document described, using the open [documentType](https://standard.open-contracting.org/1.1/en/schema/codelists/#document-type) codelist. (OCDS open codelist documentType.csv.)
            type: string
          title:
            title: Title
            description: The document title.
            type: string
          description:
            title: Description
            description: A short description of the document. Descriptions are recommended to not exceed 250 words. In the event the document is not accessible online, the description field can be used to describe arrangements for obtaining a copy of the document.
            type: string
          url:
            title: URL
            description: A direct link to the document or attachment. The server providing access to this document ought to be configured to correctly report the document mime type.
            type: string
            format: uri
          datePublished:
            title: Date published
            description: The date on which the document was first published. This is particularly important for legally important documents such as notices of a tender.
            type: string
            format: date-time
          dateModified:
            title: Date modified
            description: Date that the document was last modified
            type: string
            format: date-time
          format:
            title: Format
            description: The format of the document, using the open [IANA Media Types](http://www.iana.org/assignments/media-types/) codelist (see the values in the 'Template' column), or using the 'offline/print' code if the described document is published offline. For example, web pages have a format of 'text/html'.
            type: string
          language:
            title: Language
            description: The language of the linked document using either two-letter [ISO639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes), or extended [BCP47 language tags](http://www.w3.org/International/articles/language-tags/). The use of lowercase two-letter codes from [ISO639-1](https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes) is recommended unless there is a clear user need for distinguishing the language subtype.
            type: string
    milestones:
      description: Milestones. A list of milestones associated with the tender.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/milestones
      type: array
      items:
        title: Milestone
        description: The milestone block can be used to represent a wide variety of events in the lifetime of a contracting process.
        type: object
        required:
        - id
        properties:
          id:
            title: ID
            description: A local identifier for this milestone, unique within this block. This field is used to keep track of multiple revisions of a milestone through the compilation from release to record mechanism.
            type:
            - string
            - integer
            minLength: 1
          title:
            title: Title
            description: Milestone title
            type: string
          type:
            title: Milestone type
            description: The nature of the milestone, using the open [milestoneType](https://standard.open-contracting.org/1.1/en/schema/codelists/#milestone-type) codelist. (OCDS open codelist milestoneType.csv.)
            type: string
          description:
            title: Description
            description: A description of the milestone.
            type: string
          code:
            title: Milestone code
            description: Milestone codes can be used to track specific events that take place for a particular kind of contracting process. For example, a code of 'approvalLetter' can be used to allow applications to understand this milestone represents the date an approvalLetter is due or signed.
            type: string
          dueDate:
            title: Due date
            description: The date the milestone is due.
            type: string
            format: date-time
          dateMet:
            format: date-time
            title: Date met
            description: The date on which the milestone was met.
            type: string
          dateModified:
            title: Date modified
            description: The date the milestone was last reviewed or modified and the status was altered or confirmed to still be correct.
            type: string
            format: date-time
          status:
            title: Status
            description: The status that was realized on the date provided in `dateModified`, from the closed [milestoneStatus](https://standard.open-contracting.org/1.1/en/schema/codelists/#milestone-status) codelist. (OCDS closed codelist milestoneStatus.csv.)
            type: string
            enum:
            - scheduled
            - met
            - notMet
            - partiallyMet
    amendments:
      description: Amendments. A tender amendment is a formal change to the tender, and generally involves the publication of a new tender notice/release. The rationale and a description of the changes made can be provided here.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender/properties/amendments
      type: array
      items:
        title: Amendment
        type: object
        description: Amendment information
        properties:
          date:
            title: Amendment date
            description: The date of this amendment.
            type: string
            format: date-time
          rationale:
            title: Rationale
            description: An explanation for the amendment.
            type: string
          id:
            description: 'An identifier for this amendment: often the amendment number'
            type: string
            title: ID
          description:
            description: A free text, or semi-structured, description of the changes made in this amendment.
            type: string
            title: Description
          amendsReleaseID:
            description: Provide the identifier (release.id) of the OCDS release (from this contracting process) that provides the values for this contracting process **before** the amendment was made.
            type: string
            title: Amended release (identifier)
          releaseID:
            description: Provide the identifier (release.id) of the OCDS release (from this contracting process) that provides the values for this contracting process **after** the amendment was made.
            type: string
            title: Amending release (identifier)
  type: object
  description: 'Data regarding tender process - publicly inviting prospective contractors to submit bids for evaluation and selecting a winner or winners. (Open Contracting Data Standard 1.1.5, Tender: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Tender. Field names are kept verbatim except ''id'' -> ''ocdsId'' and ''value'' -> ''ocdsValue''.)'
  required:
  - id
  - type
  - ocdsId
  - ocid
  x-version: 0.0.1
  x-model-tags: OCDS,OpenContracting,PublicProcurement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Tender/schema.json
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

#### Tender NGSI-v2 key-values Example

Here is an example of a Tender in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tender:ocds-h6vhtk-07bc1b",
  "type": "Tender",
  "ocid": "ocds-h6vhtk-07bc1b",
  "ocdsId": "ocds-h6vhtk-07bc1b",
  "title": "Lift Consultancy Services",
  "description": "This contract will cover all of Citizen's consultancy requirements for lifting equipment across group. The contract includes monthly maintenance audits and other ad-hoc services.",
  "status": "complete",
  "items": [
    {
      "id": "1",
      "classification": {
        "scheme": "CPV",
        "id": "71315100",
        "description": "Building-fabric consultancy services"
      }
    }
  ],
  "procurementMethod": "limited",
  "procurementMethodDetails": "Award procedure without prior publication of a call for competition",
  "procurementMethodRationale": "This contract has been procured via direct award through the Fusion21 framework: Lift Framework, lot 5 Lift Consultancy. This framework was procured under Public Contract Regulations 2015, and this call-off will be governed by the same regulations. This is a compliant call-off procedure and is inline with Public Contract Regulations 2015.",
  "mainProcurementCategory": "services",
  "source": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The tender-level CPV classification (an extension field) is given on the tender's item, where OCDS core puts it."
}
```

</details>

#### Tender NGSI-v2 normalized Example

Here is an example of a Tender in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tender:ocds-h6vhtk-07bc1b",
  "type": "Tender",
  "ocid": {
    "type": "Text",
    "value": "ocds-h6vhtk-07bc1b"
  },
  "ocdsId": {
    "type": "Text",
    "value": "ocds-h6vhtk-07bc1b"
  },
  "title": {
    "type": "Text",
    "value": "Lift Consultancy Services"
  },
  "description": {
    "type": "Text",
    "value": "This contract will cover all of Citizen's consultancy requirements for lifting equipment across group. The contract includes monthly maintenance audits and other ad-hoc services."
  },
  "status": {
    "type": "Text",
    "value": "complete"
  },
  "items": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "classification": {
          "scheme": "CPV",
          "id": "71315100",
          "description": "Building-fabric consultancy services"
        }
      }
    ]
  },
  "procurementMethod": {
    "type": "Text",
    "value": "limited"
  },
  "procurementMethodDetails": {
    "type": "Text",
    "value": "Award procedure without prior publication of a call for competition"
  },
  "procurementMethodRationale": {
    "type": "Text",
    "value": "This contract has been procured via direct award through the Fusion21 framework: Lift Framework, lot 5 Lift Consultancy. This framework was procured under Public Contract Regulations 2015, and this call-off will be governed by the same regulations. This is a compliant call-off procedure and is inline with Public Contract Regulations 2015."
  },
  "mainProcurementCategory": {
    "type": "Text",
    "value": "services"
  },
  "source": {
    "type": "Text",
    "value": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The tender-level CPV classification (an extension field) is given on the tender's item, where OCDS core puts it."
  }
}
```

</details>

#### Tender NGSI-LD key-values Example

Here is an example of a Tender in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tender:ocds-h6vhtk-07bc1b",
  "type": "Tender",
  "ocid": "ocds-h6vhtk-07bc1b",
  "ocdsId": "ocds-h6vhtk-07bc1b",
  "title": "Lift Consultancy Services",
  "description": "This contract will cover all of Citizen's consultancy requirements for lifting equipment across group. The contract includes monthly maintenance audits and other ad-hoc services.",
  "status": "complete",
  "items": [
    {
      "id": "1",
      "classification": {
        "scheme": "CPV",
        "id": "71315100",
        "description": "Building-fabric consultancy services"
      }
    }
  ],
  "procurementMethod": "limited",
  "procurementMethodDetails": "Award procedure without prior publication of a call for competition",
  "procurementMethodRationale": "This contract has been procured via direct award through the Fusion21 framework: Lift Framework, lot 5 Lift Consultancy. This framework was procured under Public Contract Regulations 2015, and this call-off will be governed by the same regulations. This is a compliant call-off procedure and is inline with Public Contract Regulations 2015.",
  "mainProcurementCategory": "services",
  "source": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The tender-level CPV classification (an extension field) is given on the tender's item, where OCDS core puts it.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Tender/context.jsonld"
  ]
}
```

</details>

#### Tender NGSI-LD normalized Example

Here is an example of a Tender in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Tender:ocds-h6vhtk-07bc1b",
  "type": "Tender",
  "ocid": {
    "type": "Property",
    "value": "ocds-h6vhtk-07bc1b"
  },
  "ocdsId": {
    "type": "Property",
    "value": "ocds-h6vhtk-07bc1b"
  },
  "title": {
    "type": "Property",
    "value": "Lift Consultancy Services"
  },
  "description": {
    "type": "Property",
    "value": "This contract will cover all of Citizen's consultancy requirements for lifting equipment across group. The contract includes monthly maintenance audits and other ad-hoc services."
  },
  "status": {
    "type": "Property",
    "value": "complete"
  },
  "items": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "classification": {
          "scheme": "CPV",
          "id": "71315100",
          "description": "Building-fabric consultancy services"
        }
      }
    ]
  },
  "procurementMethod": {
    "type": "Property",
    "value": "limited"
  },
  "procurementMethodDetails": {
    "type": "Property",
    "value": "Award procedure without prior publication of a call for competition"
  },
  "procurementMethodRationale": {
    "type": "Property",
    "value": "This contract has been procured via direct award through the Fusion21 framework: Lift Framework, lot 5 Lift Consultancy. This framework was procured under Public Contract Regulations 2015, and this call-off will be governed by the same regulations. This is a compliant call-off procedure and is inline with Public Contract Regulations 2015."
  },
  "mainProcurementCategory": {
    "type": "Property",
    "value": "services"
  },
  "source": {
    "type": "Property",
    "value": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out. The tender-level CPV classification (an extension field) is given on the tender's item, where OCDS core puts it."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Tender/context.jsonld"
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
