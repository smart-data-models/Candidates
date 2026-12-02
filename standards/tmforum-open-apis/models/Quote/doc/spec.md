<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Quote
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Quote can be used to negotiate service and product acquisition or modification between a customer and a service provider. Quote contain list of quote items, a reference to customer (partyRole), a list of productOffering and attached prices and conditions. (TM Forum TMF648 Quote 4.0.0, Swagger definition Quote; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Quote:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Quote'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Quote:&lt;tmfId&gt;. Unique identifier - attributed by quoting system. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/id](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/id)
- `href[string]`: Hyperlink to access the quote. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/href](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/href)
- `category[string]`: Used to categorize the quote from a business perspective that can be useful for the CRM system (e.g. enterprise, residential, ...). Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/category](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/category)
- `description[string]`: Description of the quote. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/description](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/description)
- `effectiveQuoteCompletionDate[date-time]`: Date when the quote has been completed. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/effectiveQuoteCompletionDate](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/effectiveQuoteCompletionDate)
- `expectedFulfillmentStartDate[date-time]`: this is the date wished by the requester to have the requested quote item delivered. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/expectedFulfillmentStartDate](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/expectedFulfillmentStartDate)
- `expectedQuoteCompletionDate[date-time]`: This is expected date - from quote supplier - to be able to send back a response for this quote. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/expectedQuoteCompletionDate](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/expectedQuoteCompletionDate)
- `externalId[string]`: ID given by the consumer and only understandable by him (to facilitate his searches afterwards). Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/externalId](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/externalId)
- `instantSyncQuote[boolean]`: An indicator which when the value is true means that requester expects to get quoting result immediately in the response. If the indicator is true then the response code of 200 indicates the operation is successful otherwise a task is created with a response 201. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/instantSyncQuote](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/instantSyncQuote)
- `quoteDate[date-time]`: Date and time when the quote was created. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteDate](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteDate)
- `requestedQuoteCompletionDate[date-time]`: This is requested date - from quote requester - to get a complete response for this quote. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/requestedQuoteCompletionDate](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/requestedQuoteCompletionDate)
- `version[string]`: Quote version - if the customer rejected the quote but negotiations still open a new version of the quote is managed. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/version](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/version)
- `agreement[array]`: A reference to an agreement defining the context of the quote. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/agreement](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/agreement)
- `authorization[array]`: An authorization provided for the quote. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/authorization](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/authorization)
- `billingAccount[array]`: A reference to a billing account to provide quote context information. In TMF this is an array of BillingAccountRef objects; here the NGSI-LD ids of the referenced BillingAccount entities (urn:ngsi-ld:BillingAccount:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/billingAccount](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/billingAccount)
- `contactMedium[array]`: Information contact related to the quote requester. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/contactMedium](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/contactMedium)
- `note[array]`: Free form text associated with the quote. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/note](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/note)
- `productOfferingQualification[array]`: A reference to a previously done product offering qualification. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/productOfferingQualification](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/productOfferingQualification)
- `quoteItem[array]`: An item of the quote - it is used to descirbe an operation on a product to be quoted. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteItem](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteItem)
- `quoteTotalPrice[array]`: Quote total price. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteTotalPrice](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteTotalPrice)
- `relatedParty[array]`: A reference to a party playing a role in this quote (customer, seller, requester, etc.). Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/relatedParty](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/relatedParty)
- `state[string]`: State of the quote : described in the state-machine diagram. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/state](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/state)
- `validFor[object]`: Quote validity period. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/validFor](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@baseType](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@schemaLocation](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Quote' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@type](https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `quoteItem`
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
Quote:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Quote:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Quote
      description: NGSI-LD Entity type. It must be equal to 'Quote'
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
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Quote:<tmfId>. Unique identifier - attributed by quoting system
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/id
    href:
      type: string
      description: Hyperlink to access the quote
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/href
    category:
      type: string
      description: Used to categorize the quote from a business perspective that can be useful for the CRM system (e.g. enterprise, residential, ...)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/category
    description:
      type: string
      description: Description of the quote
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/description
    effectiveQuoteCompletionDate:
      type: string
      format: date-time
      description: Date when the quote has been completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/effectiveQuoteCompletionDate
    expectedFulfillmentStartDate:
      type: string
      format: date-time
      description: this is the date wished by the requester to have the requested quote item delivered
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/expectedFulfillmentStartDate
    expectedQuoteCompletionDate:
      type: string
      format: date-time
      description: This is expected date - from quote supplier - to be able to send back a response for this quote
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/expectedQuoteCompletionDate
    externalId:
      type: string
      description: ID given by the consumer and only understandable by him (to facilitate his searches afterwards)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/externalId
    instantSyncQuote:
      type: boolean
      description: An indicator which when the value is true means that requester expects to get quoting result immediately in the response. If the indicator is true then the response code of 200 indicates the operation is successful otherwise a task is created with a response 201.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/instantSyncQuote
    quoteDate:
      type: string
      format: date-time
      description: Date and time when the quote was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteDate
    requestedQuoteCompletionDate:
      type: string
      format: date-time
      description: This is requested date - from quote requester - to get a complete response for this quote
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/requestedQuoteCompletionDate
    version:
      type: string
      description: Quote version - if the customer rejected the quote but negotiations still open a new version of the quote is managed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/version
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: A reference to an agreement defining the context of the quote. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/agreement
    authorization:
      type: array
      items:
        type: object
        description: If special discount or special product offering price or specific condition need an approval for ISP sale representative it is described here.
        properties:
          givenDate:
            type: string
            format: date-time
            description: Date when the authorization (approved or declined) was done
          name:
            type: string
            description: Name of the required authorization
          requestedDate:
            type: string
            format: date-time
            description: Date when the authorization is requested for
          signatureRepresentation:
            type: string
            description: To describe a digital or manual signature
          state:
            type: string
            description: 'State of the authorization, such as: approved or declined'
          approver:
            type: array
            items:
              type: object
              description: Related Entity reference. A related party defines party or party role linked to a specific entity.
              required:
              - '@referredType'
              - id
              properties:
                id:
                  type: string
                  description: Unique identifier of a related entity.
                href:
                  type: string
                  description: Reference of the related entity.
                name:
                  type: string
                  description: Name of the related entity.
                role:
                  type: string
                  description: Role played by the related party
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: An authorization provided for the quote
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/authorization
    billingAccount:
      type: array
      items:
        type: string
        format: uri
      description: A reference to a billing account to provide quote context information. In TMF this is an array of BillingAccountRef objects; here the NGSI-LD ids of the referenced BillingAccount entities (urn:ngsi-ld:BillingAccount:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/billingAccount
    contactMedium:
      type: array
      items:
        type: object
        description: Indicates the contact medium that could be used to contact the party.
        properties:
          mediumType:
            type: string
            description: 'Type of the contact medium, such as: email address, telephone number, postal address'
          preferred:
            type: boolean
            description: If true, indicates that is the preferred contact medium
          characteristic:
            type: object
            description: Any additional characteristic(s) of this contact medium
            properties:
              city:
                type: string
                description: The city
              contactType:
                type: string
                description: 'The type of contact, for example: phone number such as mobile, fixed home, fixed office. postal address such as shipping instalation…'
              country:
                type: string
                description: The country
              emailAddress:
                type: string
                description: Full email address in standard format
              faxNumber:
                type: string
                description: The fax number of the contact
              phoneNumber:
                type: string
                description: The primary phone number of the contact
              postCode:
                type: string
                description: Postcode
              socialNetworkId:
                type: string
                description: Identifier as a member of a social network
              stateOrProvince:
                type: string
                description: State or province
              street1:
                type: string
                description: Describes the street
              street2:
                type: string
                description: Complementary street description
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
          validFor:
            type: object
            description: The time period that the contact medium is valid for
            properties:
              endDateTime:
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Information contact related to the quote requester
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/contactMedium
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        required:
        - text
        - id
        properties:
          id:
            type: string
            description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
          author:
            type: string
            description: Author of the note
          date:
            type: string
            format: date-time
            description: Date of the note
          text:
            type: string
            description: Text of the note
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Free form text associated with the quote
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/note
    productOfferingQualification:
      type: array
      items:
        type: object
        description: It's a productOfferingQualification that has been executed previously
        required:
        - id
        properties:
          id:
            type: string
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
          name:
            type: string
            description: Name of the related entity.
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: A reference to a previously done product offering qualification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/productOfferingQualification
    quoteItem:
      type: array
      items:
        type: object
        description: A quote items describe an action to be performed on a productOffering or a product in order to get pricing elements and condition.
        properties:
          id:
            type: string
            description: Identifier of the quote item (generally it is a sequence number 01, 02, 03, ...)
          action:
            type: string
            description: Action to be performed on this quote item (add, modify, remove, etc.)
          quantity:
            type: integer
            description: Quantity asked for this quote item
          state:
            type: string
            description: 'State of the quote item : described in the state machine diagram'
          appointment:
            type: array
            items:
              type: object
              description: Refers an appointment, such as a Customer presentation or internal meeting or site visit
              properties:
                id:
                  type: string
                  description: The identifier of the referred appointment
                href:
                  type: string
                  description: The reference of the appointment
                description:
                  type: string
                  description: An explanatory text regarding the appointment made with a party
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation
              required:
              - id
            description: A reference to appointment(s) associated with this quote item
          attachment:
            type: array
            items:
              type: object
              description: An attachment by value or by reference. For AttachmentRefOrValue, the attribute type,schemaLocation and referredType are related to the contained entity and not to AttchmentRefOrValue itself
              properties:
                id:
                  type: string
                  description: Unique identifier for this particular attachment
                href:
                  type: string
                  description: URI for this Attachment
                attachmentType:
                  type: string
                  description: Attachment type such as video, picture
                content:
                  type: string
                  description: The actual contents of the attachment object, if embedded, encoded as base64
                description:
                  type: string
                  description: A narrative text describing the content of the attachment
                mimeType:
                  type: string
                  description: Attachment mime type such as extension file for video, picture and document
                name:
                  type: string
                  description: The name of the attachment
                url:
                  type: string
                  description: Uniform Resource Locator, is a web page address (a subset of URI)
                size:
                  type: object
                  description: The size of the attachment.
                  properties:
                    amount:
                      default: 1
                      type: number
                      format: float
                      description: Numeric value in a given unit
                    units:
                      type: string
                      description: Unit
                validFor:
                  type: object
                  description: The period of time for which the attachment is valid
                  properties:
                    endDateTime:
                      type: string
                      format: date-time
                      description: End of the time period, using IETC-RFC-3339 format
                    startDateTime:
                      type: string
                      format: date-time
                      description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            description: A reference to attachment(s) associated with this quote item
          note:
            type: array
            items:
              type: object
              description: Extra information about a given entity
              required:
              - text
              - id
              properties:
                id:
                  type: string
                  description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
                author:
                  type: string
                  description: Author of the note
                date:
                  type: string
                  format: date-time
                  description: Date of the note
                text:
                  type: string
                  description: Text of the note
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
            description: Free form text associated with the quote item
          product:
            type: object
            description: A product to be created defined by value or existing defined by reference. The polymorphic attributes @type, @schemaLocation & @referredType are related to the product entity and not the RelatedProductRefOrValue class itself
            properties:
              id:
                type: string
                description: Unique identifier of the product
              href:
                type: string
                description: Reference of the product
              description:
                type: string
                description: Is the description of the product. It could be copied from the description of the Product Offering.
              isBundle:
                type: boolean
                description: If true, the product is a ProductBundle which is an instantiation of a BundledProductOffering. If false, the product is a ProductComponent which is an instantiation of a SimpleProductOffering.
              isCustomerVisible:
                type: boolean
                description: If true, the product is visible by the customer.
              name:
                type: string
                description: Name of the product. It could be the same as the name of the product offering
              orderDate:
                type: string
                format: date-time
                description: Is the date when the product was ordered
              productSerialNumber:
                type: string
                description: Is the serial number for the product. This is typically applicable to tangible products e.g. Broadband Router.
              startDate:
                type: string
                format: date-time
                description: Is the date from which the product starts
              terminationDate:
                type: string
                format: date-time
                description: Is the date when the product was terminated
              agreement:
                type: array
                items:
                  type: object
                  description: Agreement reference. An agreement represents a contract or arrangement, either written or verbal and sometimes enforceable by law, such as a service level agreement or a customer price agreement. An agreement involves a number of other business entities, such as products, services, and resources and/or their specifications.
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    agreementItemId:
                      type: string
                      description: Identifier of the agreement
                    name:
                      type: string
                      description: Name of the related entity.
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
              billingAccount:
                type: object
                description: BillingAccount reference. A BillingAccount is a detailed description of a bill structure.
                required:
                - id
                properties:
                  id:
                    type: string
                    description: Unique identifier of the billing account
                  href:
                    type: string
                    description: Reference of the billing account
                  name:
                    type: string
                    description: Name of the billing account
                  '@baseType':
                    type: string
                    description: When sub-classing, this defines the super-class
                  '@schemaLocation':
                    type: string
                    format: uri
                    description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  '@type':
                    type: string
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
              place:
                type: array
                items:
                  type: object
                  description: Related Entity reference. A related place defines a place described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the place entity and not the RelatedPlaceRefOrValue class itself
                  required:
                  - role
                  properties:
                    id:
                      type: string
                      description: Unique identifier of the place
                    href:
                      type: string
                      description: Unique reference of the place
                    name:
                      type: string
                      description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
                    role:
                      type: string
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
              product:
                type: array
                items:
                  $ref: '#/$defs/ProductRefOrValue'
              productCharacteristic:
                type: array
                items:
                  type: object
                  description: Describes a given characteristic of an object or entity through a name/value pair.
                  required:
                  - name
                  - value
                  properties:
                    name:
                      type: string
                      description: Name of the characteristic
                    valueType:
                      type: string
                      description: Data type of the value of the characteristic
                    value:
                      $ref: '#/$defs/Any'
                      description: The value of the characteristic
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              productOffering:
                type: object
                description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
                properties:
                  id:
                    type: string
                    description: Unique identifier of a related entity.
                  href:
                    type: string
                    description: Reference of the related entity.
                  name:
                    type: string
                    description: Name of the related entity.
                  '@baseType':
                    type: string
                    description: When sub-classing, this defines the super-class
                  '@schemaLocation':
                    type: string
                    format: uri
                    description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  '@type':
                    type: string
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              productOrderItem:
                type: array
                items:
                  type: object
                  description: RelatedProductOrderItem (ProductOrder item) .The product order item which triggered product creation/change/termination.
                  required:
                  - orderItemId
                  - productOrderId
                  properties:
                    orderItemAction:
                      type: string
                      description: Action of the order item for this product
                    orderItemId:
                      type: string
                      description: Identifier of the order item where the product was managed
                    productOrderHref:
                      type: string
                      description: Reference of the related entity.
                    productOrderId:
                      type: string
                      description: Unique identifier of a related entity.
                    role:
                      type: string
                      description: role of the product order item for this product
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
              productPrice:
                type: array
                items:
                  type: object
                  description: An amount, usually of money, that represents the actual price paid by a Customer for a purchase, a rent or a lease of a Product. The price is valid for a defined period of time.
                  required:
                  - price
                  - priceType
                  properties:
                    description:
                      type: string
                      description: A narrative that explains in detail the semantics of this product price.
                    name:
                      type: string
                      description: A short descriptive name such as Subscription price.
                    priceType:
                      type: string
                      description: A category that describes the price, such as recurring, discount, allowance, penalty, and so forth.
                    recurringChargePeriod:
                      type: string
                      description: Could be month, week...
                    unitOfMeasure:
                      type: string
                      description: Could be minutes, GB...
                    billingAccount:
                      $ref: '#/$defs/BillingAccountRef'
                    price:
                      $ref: '#/$defs/Price'
                    productOfferingPrice:
                      $ref: '#/$defs/ProductOfferingPriceRef'
                    productPriceAlteration:
                      type: array
                      items: {}
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              productRelationship:
                type: array
                items:
                  type: object
                  description: Linked products to the one instantiate, such as [bundled] if the product is a bundle and you want to describe the bundled products inside this bundle; [reliesOn] if the product needs another already owned product to rely on (e.g. an option on an already owned mobile access product) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
                  required:
                  - product
                  - relationshipType
                  properties:
                    relationshipType:
                      type: string
                      description: Type of the product relationship, such as [bundled] if the product is a bundle and you want to describe the bundled products inside this bundle; [reliesOn] if the product needs another already owned product to rely on (e.g. an option on an already owned mobile access product) [targets] or [isTargeted] (depending on the way of expressing the link) for any other kind of links that may be useful
                    product:
                      $ref: '#/$defs/ProductRefOrValue'
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              productSpecification:
                type: object
                description: 'Product specification reference: A ProductSpecification is a detailed description of a tangible or intangible object made available externally in the form of a ProductOffering to customers or other parties playing a party role.'
                properties:
                  id:
                    type: string
                    description: Unique identifier of a related entity.
                  href:
                    type: string
                    description: Reference of the related entity.
                  name:
                    type: string
                    description: Name of the related entity.
                  version:
                    type: string
                    description: Version of the product specification
                  targetProductSchema:
                    $ref: '#/$defs/TargetProductSchema'
                    description: A target product schema reference. The reference object to the schema and type of target product which is described by product specification.
                  '@baseType':
                    type: string
                    description: When sub-classing, this defines the super-class
                  '@schemaLocation':
                    type: string
                    format: uri
                    description: A URI to a JSON-Schema file that defines additional attributes and relationships
                  '@type':
                    type: string
                    description: When sub-classing, this defines the sub-class entity name
                  '@referredType':
                    type: string
                    description: The actual type of the target instance when needed for disambiguation.
                required:
                - id
              productTerm:
                type: array
                items:
                  type: object
                  description: Description of a productTerm linked to this product. This represent a commitment with a duration
                  properties:
                    description:
                      type: string
                      description: Description of the productTerm
                    name:
                      type: string
                      description: Name of the productTerm
                    duration:
                      $ref: '#/$defs/Quantity'
                      description: Duration of the productTerm
                    validFor:
                      $ref: '#/$defs/TimePeriod'
                      description: productTerm validity period
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
              realizingResource:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    name:
                      type: string
                      description: Name of the resource
                    value:
                      type: string
                      description: 'The resource value that can be used to identify a resource with a public key (e.g.: a tel nr, an msisdn)'
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
              realizingService:
                type: array
                items:
                  type: object
                  description: Service reference, for when Service is used by other entities
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    name:
                      type: string
                      description: Name of the related entity.
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
              relatedParty:
                type: array
                items:
                  type: object
                  description: Related Entity reference. A related party defines party or party role linked to a specific entity.
                  required:
                  - '@referredType'
                  - id
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    name:
                      type: string
                      description: Name of the related entity.
                    role:
                      type: string
                      description: Role played by the related party
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
              status:
                type: string
                description: Is the lifecycle status of the product.
                enum:
                - created
                - pendingActive
                - cancelled
                - active
                - pendingTerminate
                - terminated
                - suspended
                - aborted
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          productOffering:
            type: object
            description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
            properties:
              id:
                type: string
                description: Unique identifier of a related entity.
              href:
                type: string
                description: Reference of the related entity.
              name:
                type: string
                description: Name of the related entity.
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
            required:
            - id
          productOfferingQualificationItem:
            type: object
            description: A reference to a previously done POQ with item specified
            required:
            - id
            - productOfferingQualificationId
            properties:
              id:
                type: string
                description: Id of an item of a product offering qualification
              href:
                type: string
                description: Reference of the related entity.
              name:
                type: string
                description: Name of the related entity.
              productOfferingQualificationHref:
                type: string
                description: Reference of the related entity.
              productOfferingQualificationId:
                type: string
                description: Unique identifier of a related entity.
              productOfferingQualificationName:
                type: string
                description: Name of the related entity.
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          quoteItem:
            type: array
            items:
              $ref: '#/$defs/QuoteItem'
            description: A structure to embedded quote item within quote item
          quoteItemAuthorization:
            type: array
            items:
              type: object
              description: If special discount or special product offering price or specific condition need an approval for ISP sale representative it is described here.
              properties:
                givenDate:
                  type: string
                  format: date-time
                  description: Date when the authorization (approved or declined) was done
                name:
                  type: string
                  description: Name of the required authorization
                requestedDate:
                  type: string
                  format: date-time
                  description: Date when the authorization is requested for
                signatureRepresentation:
                  type: string
                  description: To describe a digital or manual signature
                state:
                  type: string
                  description: 'State of the authorization, such as: approved or declined'
                approver:
                  type: array
                  items:
                    type: object
                    description: Related Entity reference. A related party defines party or party role linked to a specific entity.
                    required:
                    - '@referredType'
                    - id
                    properties:
                      id:
                        type: string
                        description: Unique identifier of a related entity.
                      href:
                        type: string
                        description: Reference of the related entity.
                      name:
                        type: string
                        description: Name of the related entity.
                      role:
                        type: string
                        description: Role played by the related party
                      '@baseType':
                        type: string
                        description: When sub-classing, this defines the super-class
                      '@schemaLocation':
                        type: string
                        format: uri
                        description: A URI to a JSON-Schema file that defines additional attributes and relationships
                      '@type':
                        type: string
                        description: When sub-classing, this defines the sub-class entity name
                      '@referredType':
                        type: string
                        description: The actual type of the target instance when needed for disambiguation.
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
            description: Authorization related to this quote item
          quoteItemPrice:
            type: array
            items:
              type: object
              description: Description of price and discount awarded
              properties:
                description:
                  type: string
                  description: Description of the quote/quote item price
                name:
                  type: string
                  description: Name of the quote /quote item price
                priceType:
                  type: string
                  description: indicate if the price is for recurrent or no-recurrent charge
                recurringChargePeriod:
                  type: string
                  description: Used for recurring charge to indicate period (month, week, etc..)
                unitOfMeasure:
                  type: string
                  description: Unit of Measure if price depending on it (Gb, SMS volume, etc..)
                price:
                  type: object
                  description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                  properties:
                    percentage:
                      type: number
                      format: float
                      description: Percentage to apply for ProdOfferPriceAlteration
                    taxRate:
                      type: number
                      format: float
                      description: Tax rate
                    dutyFreeAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes excluded amount (expressed in the given currency)
                    taxIncludedAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes included amount (expressed in the given currency)
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                priceAlteration:
                  type: array
                  items:
                    type: object
                    description: Is an amount, usually of money, that modifies the price charged for an order item.
                    required:
                    - price
                    - priceType
                    properties:
                      applicationDuration:
                        type: integer
                        description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                      description:
                        type: string
                        description: A narrative that explains in detail the semantics of this order item price alteration
                      name:
                        type: string
                        description: Name of the order item price alteration
                      priceType:
                        type: string
                        description: A category that describes the price such as recurring, one time and usage.
                      priority:
                        type: integer
                        description: Priority level for applying this alteration among all the defined alterations on the order item price
                      recurringChargePeriod:
                        type: string
                        description: Could be month, week...
                      unitOfMeasure:
                        type: string
                        description: Could be minutes, GB...
                      price:
                        $ref: '#/$defs/Price'
                      productOfferingPrice:
                        $ref: '#/$defs/ProductOfferingPriceRef'
                      '@baseType':
                        type: string
                        description: When sub-classing, this defines the super-class
                      '@schemaLocation':
                        type: string
                        format: uri
                        description: A URI to a JSON-Schema file that defines additional attributes and relationships
                      '@type':
                        type: string
                        description: When sub-classing, this defines the sub-class entity name
                productOfferingPrice:
                  type: object
                  description: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time.
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    name:
                      type: string
                      description: Name of the related entity.
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
            description: Price for this quote item
          quoteItemRelationship:
            type: array
            items:
              type: object
              description: Used to describe relationship between quote item. These relationship could have an impact on pricing and conditions
              properties:
                id:
                  type: string
                  description: ID of the related order item (must be in the same quote)
                relationshipType:
                  type: string
                  description: Relationship type as relies on, bundles, etc...
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
            description: A relationship from item within a quote
          relatedParty:
            type: array
            items:
              type: object
              description: Related Entity reference. A related party defines party or party role linked to a specific entity.
              required:
              - '@referredType'
              - id
              properties:
                id:
                  type: string
                  description: Unique identifier of a related entity.
                href:
                  type: string
                  description: Reference of the related entity.
                name:
                  type: string
                  description: Name of the related entity.
                role:
                  type: string
                  description: Role played by the related party
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
            description: A reference to a party playing a role in this quote item
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      minItems: 1
      description: An item of the quote - it is used to descirbe an operation on a product to be quoted
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteItem
    quoteTotalPrice:
      type: array
      items:
        type: object
        description: Description of price and discount awarded
        properties:
          description:
            type: string
            description: Description of the quote/quote item price
          name:
            type: string
            description: Name of the quote /quote item price
          priceType:
            type: string
            description: indicate if the price is for recurrent or no-recurrent charge
          recurringChargePeriod:
            type: string
            description: Used for recurring charge to indicate period (month, week, etc..)
          unitOfMeasure:
            type: string
            description: Unit of Measure if price depending on it (Gb, SMS volume, etc..)
          price:
            type: object
            description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
            properties:
              percentage:
                type: number
                format: float
                description: Percentage to apply for ProdOfferPriceAlteration
              taxRate:
                type: number
                format: float
                description: Tax rate
              dutyFreeAmount:
                type: object
                description: All taxes excluded amount (expressed in the given currency)
                properties:
                  unit:
                    type: string
                    description: Currency (ISO4217 norm uses 3 letters to define the currency)
                  value:
                    type: number
                    format: float
                    description: A positive floating point number
              taxIncludedAmount:
                type: object
                description: All taxes included amount (expressed in the given currency)
                properties:
                  unit:
                    type: string
                    description: Currency (ISO4217 norm uses 3 letters to define the currency)
                  value:
                    type: number
                    format: float
                    description: A positive floating point number
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
          priceAlteration:
            type: array
            items:
              type: object
              description: Is an amount, usually of money, that modifies the price charged for an order item.
              required:
              - price
              - priceType
              properties:
                applicationDuration:
                  type: integer
                  description: Duration during which the alteration applies on the order item price (for instance 2 months free of charge for the recurring charge)
                description:
                  type: string
                  description: A narrative that explains in detail the semantics of this order item price alteration
                name:
                  type: string
                  description: Name of the order item price alteration
                priceType:
                  type: string
                  description: A category that describes the price such as recurring, one time and usage.
                priority:
                  type: integer
                  description: Priority level for applying this alteration among all the defined alterations on the order item price
                recurringChargePeriod:
                  type: string
                  description: Could be month, week...
                unitOfMeasure:
                  type: string
                  description: Could be minutes, GB...
                price:
                  type: object
                  description: Provides all amounts (tax included, duty free, tax rate), used currency and percentage to apply for Price Alteration.
                  properties:
                    percentage:
                      type: number
                      format: float
                      description: Percentage to apply for ProdOfferPriceAlteration
                    taxRate:
                      type: number
                      format: float
                      description: Tax rate
                    dutyFreeAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes excluded amount (expressed in the given currency)
                    taxIncludedAmount:
                      $ref: '#/$defs/Money'
                      description: All taxes included amount (expressed in the given currency)
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                productOfferingPrice:
                  type: object
                  description: ProductPriceOffering reference. An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    name:
                      type: string
                      description: Name of the related entity.
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          productOfferingPrice:
            type: object
            description: An amount, usually of money, that is asked for or allowed when a ProductOffering is bought, rented, or leased. The price is valid for a defined period of time.
            properties:
              id:
                type: string
                description: Unique identifier of a related entity.
              href:
                type: string
                description: Reference of the related entity.
              name:
                type: string
                description: Name of the related entity.
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
            required:
            - id
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Quote total price
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/quoteTotalPrice
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        properties:
          id:
            type: string
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: A reference to a party playing a role in this quote (customer, seller, requester, etc.)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/relatedParty
    state:
      type: string
      enum:
      - rejected
      - pending
      - inProgress
      - cancelled
      - approved
      - accepted
      description: 'State of the quote : described in the state-machine diagram'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/state
    validFor:
      type: object
      description: Quote validity period
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/validFor
      properties:
        endDateTime:
          type: string
          format: date-time
          description: End of the time period, using IETC-RFC-3339 format
        startDateTime:
          type: string
          format: date-time
          description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Quote'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF648_QuoteManagement/blob/v4.0.0/TMF648-Quote-v4.0.0.swagger.json#/definitions/Quote/properties/@type
  type: object
  description: Quote can be used to negotiate service and product acquisition or modification between a customer and a service provider. Quote contain list of quote items, a reference to customer (partyRole), a list of productOffering and attached prices and conditions. (TM Forum TMF648 Quote 4.0.0, Swagger definition Quote; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - quoteItem
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Quote/schema.json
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

#### Quote NGSI-v2 key-values Example

Here is an example of a Quote in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0",
  "type": "Quote",
  "tmfId": "c48e929b-0000-4000-8000-2b1eabba2ba0",
  "tmfType": "Quote",
  "category": "example category",
  "description": "Illustrative Quote (synthetic example generated from the TMF648 schema).",
  "effectiveQuoteCompletionDate": "2026-01-15T10:00:00Z",
  "expectedFulfillmentStartDate": "2026-01-15T10:00:00Z",
  "expectedQuoteCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "instantSyncQuote": true,
  "quoteDate": "2026-01-15T10:00:00Z",
  "requestedQuoteCompletionDate": "2026-01-15T10:00:00Z",
  "version": "example version",
  "agreement": [
    "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
  ],
  "billingAccount": [
    "urn:ngsi-ld:BillingAccount:5430"
  ],
  "quoteItem": [
    {
      "id": "1",
      "@type": "QuoteItem"
    }
  ],
  "state": "rejected",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF648 Quote 4.0.0 Swagger schema (the specification has no example payload for Quote); values are placeholders, not real data."
}
```

</details>

#### Quote NGSI-v2 normalized Example

Here is an example of a Quote in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0",
  "type": "Quote",
  "tmfId": {
    "type": "Text",
    "value": "c48e929b-0000-4000-8000-2b1eabba2ba0"
  },
  "tmfType": {
    "type": "Text",
    "value": "Quote"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Quote (synthetic example generated from the TMF648 schema)."
  },
  "effectiveQuoteCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "expectedFulfillmentStartDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "expectedQuoteCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Text",
    "value": "example externalId"
  },
  "instantSyncQuote": {
    "type": "Boolean",
    "value": true
  },
  "quoteDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedQuoteCompletionDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "agreement": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
    ]
  },
  "billingAccount": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:BillingAccount:5430"
    ]
  },
  "quoteItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "@type": "QuoteItem"
      }
    ]
  },
  "state": {
    "type": "Text",
    "value": "rejected"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "2026-01-15T10:00:00Z",
      "startDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF648 Quote 4.0.0 Swagger schema (the specification has no example payload for Quote); values are placeholders, not real data."
  }
}
```

</details>

#### Quote NGSI-LD key-values Example

Here is an example of a Quote in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0",
  "type": "Quote",
  "tmfId": "c48e929b-0000-4000-8000-2b1eabba2ba0",
  "tmfType": "Quote",
  "category": "example category",
  "description": "Illustrative Quote (synthetic example generated from the TMF648 schema).",
  "effectiveQuoteCompletionDate": "2026-01-15T10:00:00Z",
  "expectedFulfillmentStartDate": "2026-01-15T10:00:00Z",
  "expectedQuoteCompletionDate": "2026-01-15T10:00:00Z",
  "externalId": "example externalId",
  "instantSyncQuote": true,
  "quoteDate": "2026-01-15T10:00:00Z",
  "requestedQuoteCompletionDate": "2026-01-15T10:00:00Z",
  "version": "example version",
  "agreement": [
    "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
  ],
  "billingAccount": [
    "urn:ngsi-ld:BillingAccount:5430"
  ],
  "quoteItem": [
    {
      "id": "1",
      "@type": "QuoteItem"
    }
  ],
  "state": "rejected",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF648 Quote 4.0.0 Swagger schema (the specification has no example payload for Quote); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Quote/context.jsonld"
  ]
}
```

</details>

#### Quote NGSI-LD normalized Example

Here is an example of a Quote in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Quote:c48e929b-0000-4000-8000-2b1eabba2ba0",
  "type": "Quote",
  "tmfId": {
    "type": "Property",
    "value": "c48e929b-0000-4000-8000-2b1eabba2ba0"
  },
  "tmfType": {
    "type": "Property",
    "value": "Quote"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Quote (synthetic example generated from the TMF648 schema)."
  },
  "effectiveQuoteCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "expectedFulfillmentStartDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "expectedQuoteCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "externalId": {
    "type": "Property",
    "value": "example externalId"
  },
  "instantSyncQuote": {
    "type": "Property",
    "value": true
  },
  "quoteDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "requestedQuoteCompletionDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "agreement": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Agreement:7c88d216-0000-4000-8000-d3e2dde1a47c"
    ]
  },
  "billingAccount": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:BillingAccount:5430"
    ]
  },
  "quoteItem": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "@type": "QuoteItem"
      }
    ]
  },
  "state": {
    "type": "Property",
    "value": "rejected"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "2026-01-15T10:00:00Z",
      "startDateTime": "2026-01-15T10:00:00Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF648 Quote 4.0.0 Swagger schema (the specification has no example payload for Quote); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Quote/context.jsonld"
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
