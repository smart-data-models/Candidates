<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Award
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An award for the given procurement. There can be more than one award per contracting process e.g. because the contract is split among different providers, or because it is a standing offer. (Open Contracting Data Standard 1.1.5, Award: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award. Field names are kept verbatim except 'id' -&gt; 'ocdsId' and 'value' -&gt; 'ocdsValue'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD). Built from the OCDS identifiers, see the model notes.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Award'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `ocid[string]`: Open Contracting ID. A globally unique identifier for this Open Contracting Process. Composed of an ocid prefix and an identifier for the contracting process. For more information see the [Open Contracting Identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) Not a field of this OCDS object: added so that the entity can be found by contracting process (in OCDS the object is nested in a release that carries the ocid). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/properties/ocid](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/properties/ocid)
- `ocdsId[*]`: Award ID. The identifier for this award. It must be unique and must not change within the Open Contracting Process it is part of (defined by a single ocid). See the [identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) for further details. OCDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/id](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/id)
- `title[string]`: Title. Award title. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/title](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/title)
- `description[string]`: Description. Award description. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/description](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/description)
- `status[string]`: Award status. The current status of the award, from the closed [awardStatus](https://standard.open-contracting.org/1.1/en/schema/codelists/#award-status) codelist. (OCDS closed codelist awardStatus.csv.). Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/status](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/status)
- `date[date-time]`: Award date. The date of the contract award. This is usually the date on which a decision to award was made. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/date](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/date)
- `ocdsValue[object]`: Value. The total value of this award. In the case of a framework contract this may be the total estimated lifetime value, or maximum value, of the agreement. There may be more than one award per procurement. A negative value indicates that the award may involve payments from the supplier to the buyer (commonly used in concession contracts). OCDS field 'value', renamed because 'value' is reserved in NGSI-LD. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/value](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/value)
  - `amount[number]`: Amount as a number.
  - `currency[string]`: The currency of the amount, from the closed [currency](https://standard.open-contracting.org/1.1/en/schema/codelists/#currency) codelist. (OCDS closed codelist currency.csv.)
- `suppliers[array]`: Suppliers. The suppliers awarded this award. If different suppliers have been awarded different items or values, these should be split into separate award blocks. In OCDS this is an embedded OrganizationReference; here it points to the Organization entities. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/suppliers](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/suppliers)
- `items[array]`: Items awarded. The goods and services awarded in this award, broken into line items wherever possible. Items should not be duplicated, but the quantity specified instead. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/items](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/items)
- `contractPeriod[object]`: Contract period. The period for which the contract has been awarded. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/contractPeriod](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/contractPeriod)
  - `startDate[date-time]`: The start date for the period. When known, a precise start date must be provided.
  - `endDate[date-time]`: The end date for the period. When known, a precise end date must be provided.
  - `maxExtentDate[date-time]`: The period cannot be extended beyond this date. This field can be used to express the maximum available date for extension or renewal of this period.
  - `durationInDays[integer]`: The maximum duration of this period in days. A user interface can collect or display this data in months or years as appropriate, and then convert it into days when storing this field. This field can be used when exact dates are not known. If a startDate and endDate are set, this field, if used, should be equal to the difference between startDate and endDate. Otherwise, if a startDate and maxExtentDate are set, this field, if used, should be equal to the difference between startDate and maxExtentDate.
- `documents[array]`: Documents. All documents and attachments related to the award, including any notices. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/documents](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/documents)
- `amendments[array]`: Amendments. An award amendment is a formal change to the details of the award, and generally involves the publication of a new award notice/release. The rationale and a description of the changes made can be provided here. Model: [https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/amendments](https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/amendments)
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
Award:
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
      - Award
      description: NGSI-LD Entity type. It must be equal to 'Award'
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
      description: Award ID. The identifier for this award. It must be unique and must not change within the Open Contracting Process it is part of (defined by a single ocid). See the [identifier guidance](https://standard.open-contracting.org/1.1/en/schema/identifiers/) for further details. OCDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/id
      type:
      - string
      - integer
      minLength: 1
    title:
      description: Title. Award title
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/title
      type: string
    description:
      description: Description. Award description
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/description
      type: string
    status:
      description: Award status. The current status of the award, from the closed [awardStatus](https://standard.open-contracting.org/1.1/en/schema/codelists/#award-status) codelist. (OCDS closed codelist awardStatus.csv.)
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/status
      type: string
      enum:
      - pending
      - active
      - cancelled
      - unsuccessful
    date:
      description: Award date. The date of the contract award. This is usually the date on which a decision to award was made.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/date
      type: string
      format: date-time
    ocdsValue:
      description: Value. The total value of this award. In the case of a framework contract this may be the total estimated lifetime value, or maximum value, of the agreement. There may be more than one award per procurement. A negative value indicates that the award may involve payments from the supplier to the buyer (commonly used in concession contracts). OCDS field 'value', renamed because 'value' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/value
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
    suppliers:
      type: array
      items:
        type: string
        format: uri
      description: Suppliers. The suppliers awarded this award. If different suppliers have been awarded different items or values, these should be split into separate award blocks. In OCDS this is an embedded OrganizationReference; here it points to the Organization entities.
      x-ngsi:
        type: Relationship
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/suppliers
    items:
      description: Items awarded. The goods and services awarded in this award, broken into line items wherever possible. Items should not be duplicated, but the quantity specified instead.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/items
      type: array
      minItems: 1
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
    contractPeriod:
      description: Contract period. The period for which the contract has been awarded.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/contractPeriod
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
    documents:
      description: Documents. All documents and attachments related to the award, including any notices.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/documents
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
      uniqueItems: true
    amendments:
      description: Amendments. An award amendment is a formal change to the details of the award, and generally involves the publication of a new award notice/release. The rationale and a description of the changes made can be provided here.
      x-ngsi:
        type: Property
        model: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award/properties/amendments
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
  description: 'An award for the given procurement. There can be more than one award per contracting process e.g. because the contract is split among different providers, or because it is a standing offer. (Open Contracting Data Standard 1.1.5, Award: https://standard.open-contracting.org/schema/1__1__5/release-schema.json#/definitions/Award. Field names are kept verbatim except ''id'' -> ''ocdsId'' and ''value'' -> ''ocdsValue''.)'
  required:
  - id
  - type
  - ocdsId
  - ocid
  x-version: 0.0.1
  x-model-tags: OCDS,OpenContracting,PublicProcurement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Award/schema.json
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

#### Award NGSI-v2 key-values Example

Here is an example of a Award in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Award:ocds-h6vhtk-07bc1b:108186-2026-P1932-1",
  "type": "Award",
  "ocid": "ocds-h6vhtk-07bc1b",
  "ocdsId": "108186-2026-P1932-1",
  "title": "Lift Consultancy Services",
  "status": "active",
  "suppliers": [
    "urn:ngsi-ld:Organization:GB-COH-OC300389"
  ],
  "source": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out."
}
```

</details>

#### Award NGSI-v2 normalized Example

Here is an example of a Award in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Award:ocds-h6vhtk-07bc1b:108186-2026-P1932-1",
  "type": "Award",
  "ocid": {
    "type": "Text",
    "value": "ocds-h6vhtk-07bc1b"
  },
  "ocdsId": {
    "type": "Text",
    "value": "108186-2026-P1932-1"
  },
  "title": {
    "type": "Text",
    "value": "Lift Consultancy Services"
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "suppliers": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Organization:GB-COH-OC300389"
    ]
  },
  "source": {
    "type": "Text",
    "value": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out."
  }
}
```

</details>

#### Award NGSI-LD key-values Example

Here is an example of a Award in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Award:ocds-h6vhtk-07bc1b:108186-2026-P1932-1",
  "type": "Award",
  "ocid": "ocds-h6vhtk-07bc1b",
  "ocdsId": "108186-2026-P1932-1",
  "title": "Lift Consultancy Services",
  "status": "active",
  "suppliers": [
    "urn:ngsi-ld:Organization:GB-COH-OC300389"
  ],
  "source": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Award/context.jsonld"
  ]
}
```

</details>

#### Award NGSI-LD normalized Example

Here is an example of a Award in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Award:ocds-h6vhtk-07bc1b:108186-2026-P1932-1",
  "type": "Award",
  "ocid": {
    "type": "Property",
    "value": "ocds-h6vhtk-07bc1b"
  },
  "ocdsId": {
    "type": "Property",
    "value": "108186-2026-P1932-1"
  },
  "title": {
    "type": "Property",
    "value": "Lift Consultancy Services"
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "suppliers": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Organization:GB-COH-OC300389"
    ]
  },
  "source": {
    "type": "Property",
    "value": "UK Find a Tender Service, OCDS release 108186-2026 of ocds-h6vhtk-07bc1b (https://www.find-tender.service.gov.uk/Notice/108186-2026), Open Government Licence v3.0. Only OCDS 1.1.5 core fields are kept; extension fields are left out."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/ocds/models/Award/context.jsonld"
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
