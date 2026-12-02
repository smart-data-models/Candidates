<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SalesLead
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Sales Lead is a record that captures the initial interest expressed by a prospect (an individual or organization) in products or services. As a preliminary artifact in the sales funnel, it contains unverified information that must be nurtured and qualified. A lead is ultimately converted into a Sales Opportunity or is disqualified. (TM Forum TMF699 Sales Management 5.0.0, OpenAPI component SalesLead; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:SalesLead:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SalesLead'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'SalesLead' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:SalesLead:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Concise and comprehensive description of the Sales Lead. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/description](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/description)
- `status[string]`: Valid values for the lifecycle state of a salesLead resource. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/status](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/status)
- `statusChangeDate[date-time]`: Date and time of the last update of the status. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/statusChangeDate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/statusChangeDate)
- `referredDate[date-time]`: Date when the prospect information was received (for example, from a trade show). Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/referredDate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/referredDate)
- `statusChangeReason[string]`: Reason why the status has changed. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/statusChangeReason](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/statusChangeReason)
- `salesLeadType[string]`: Indicates the nature of the salesLead, such us: newBusiness, upsell, renewal, cross-sell, etc. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/salesLeadType](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/salesLeadType)
- `rating[string]`: Identifies the potential of a salesLead for becoming a sale. Usual ratings for qualified leads are: hot, warm, cold. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/rating](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/rating)
- `priority[string]`: Urgency of working for this sales lead or sales opportunity. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/priority](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/priority)
- `revenueEstimate[array]`: Estimation of the revenue if the salesLead turns into a sale. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/revenueEstimate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/revenueEstimate)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/validFor](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `marketingCampaign[object]`: MarketingCampaign reference. Marketing campaign represents the carrier-initiated marketing activity which aims at the better recognition about its brand and offerings by the market. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/marketingCampaign](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/marketingCampaign)
- `marketSegment[object]`: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/marketSegment](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/marketSegment)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/channel](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/channel)
- `productOffering[array]`: List of product offerings that the prospect has shown interest in or that have been proposed as part of this Sales Lead. In TMF this is an array of ProductOfferingRef objects; here the NGSI-LD ids of the referenced ProductOffering entities (urn:ngsi-ld:ProductOffering:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/productOffering](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/productOffering)
- `relatedParty[array]`: List of related parties or party roles references associated with this Sales Lead, such as the prospect company, decision-makers, sales or marketing representatives, or other stakeholders involved in the sales process. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/relatedParty](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/relatedParty)
- `agreement[array]`: Array of references to agreements or terms discussed with the prospect as part of this Sales Lead. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/agreement](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/agreement)
- `prospectContactMedium[array]`: List of contact mediums for the prospect, including telephone, email, postal address, or other communication channels through which the prospect can be contacted. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/prospectContactMedium](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/prospectContactMedium)
- `productSpecification[array]`: List of product specifications related to the Sales Lead, defining the technical and/or functional characteristics of products that could be offered. In TMF this is an array of ProductSpecificationRef objects; here the NGSI-LD ids of the referenced ProductSpecification entities (urn:ngsi-ld:ProductSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/productSpecification](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/productSpecification)
- `category[uri]`: Reference to a category in the catalog. In TMF this is a CategoryRef object; here the NGSI-LD id of the referenced Category entity (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/category](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/category)
- `salesOpportunity[array]`: Reference to the sales opportunity that was created from this Sales Lead once it was qualified and progressed through the sales process. In TMF this is an array of SalesOpportunityRef objects; here the NGSI-LD ids of the referenced SalesOpportunity entities (urn:ngsi-ld:SalesOpportunity:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/salesOpportunity](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/salesOpportunity)
- `product[array]`: Reference to the product(s) from the inventory associated with this Sales Lead. In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/product](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/product)
- `note[array]`: A user-generated text entry providing contextual information or commentary. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/note](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/note)
- `name[string]`: Name of the salesLead. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/name](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/name)
- `creationDate[date-time]`: Date and time of the salesLead creation. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/creationDate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/creationDate)
- `lastUpdate[date-time]`: Date and time of the last update to the salesLead. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/lastUpdate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/lastUpdate)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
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
SalesLead:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:SalesLead:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - SalesLead
      description: NGSI-LD Entity type. It must be equal to 'SalesLead'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''SalesLead'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:SalesLead:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Concise and comprehensive description of the Sales Lead
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/description
    status:
      enum:
      - accepted
      - acknowledged
      - cancelled
      - inProgress
      - pending
      - rejected
      type: string
      description: Valid values for the lifecycle state of a salesLead resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/status
    statusChangeDate:
      type: string
      format: date-time
      description: Date and time of the last update of the status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/statusChangeDate
    referredDate:
      type: string
      format: date-time
      description: Date when the prospect information was received (for example, from a trade show).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/referredDate
    statusChangeReason:
      type: string
      description: Reason why the status has changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/statusChangeReason
    salesLeadType:
      type: string
      description: 'Indicates the nature of the salesLead, such us: newBusiness, upsell, renewal, cross-sell, etc.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/salesLeadType
    rating:
      type: string
      description: 'Identifies the potential of a salesLead for becoming a sale. Usual ratings for qualified leads are: hot, warm, cold.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/rating
    priority:
      enum:
      - low
      - medium
      - high
      type: string
      description: Urgency of working for this sales lead or sales opportunity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/priority
    revenueEstimate:
      type: array
      items:
        type: object
        description: A Revenue Estimate is a projection of the potential revenue that can be generated from a sales opportunity, a sales opportunity item or a sales lead.
        properties:
          amount:
            type: object
            description: A base / value business entity used to represent money
            properties:
              unit:
                type: string
                description: Currency (ISO4217 norm uses 3 letters to define the currency)
              value:
                type: number
                format: float
                description: A signed floating point number, the meaning of the sign is according to the context of the API that uses this Data type
          description:
            type: string
            description: Concise and comprehensive description of the Revenue Estimate, including the context and the assumptions behind the estimation.
          revenueType:
            type: string
            description: Indicates the nature of the revenue, such as recurring, one-time, ongoing, etc.
        required:
        - amount
      description: Estimation of the revenue if the salesLead turns into a sale.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/revenueEstimate
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/validFor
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
    marketingCampaign:
      type: object
      description: MarketingCampaign reference. Marketing campaign represents the carrier-initiated marketing activity which aims at the better recognition about its brand and offerings by the market
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/marketingCampaign
      allOf:
      - allOf:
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
        - id:
            type: string
            description: The identifier of the referred entity.
          href:
            type: string
            description: The URI of the referred entity.
          name:
            type: string
            description: Name of the referred entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
    marketSegment:
      type: object
      description: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/marketSegment
      allOf:
      - allOf:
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
        - id:
            type: string
            description: The identifier of the referred entity.
          href:
            type: string
            description: The URI of the referred entity.
          name:
            type: string
            description: Name of the referred entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/channel
      allOf:
      - allOf:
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
        - id:
            type: string
            description: The identifier of the referred entity.
          href:
            type: string
            description: The URI of the referred entity.
          name:
            type: string
            description: Name of the referred entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
    productOffering:
      type: array
      items:
        type: string
        format: uri
      description: List of product offerings that the prospect has shown interest in or that have been proposed as part of this Sales Lead. In TMF this is an array of ProductOfferingRef objects; here the NGSI-LD ids of the referenced ProductOffering entities (urn:ngsi-ld:ProductOffering:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/productOffering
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
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRef
            - allOf:
              - $ref: '#/$defs/EntityRef'
              - '@type':
                  type: string
                  enum:
                  - PartyRoleRef
                partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
      description: List of related parties or party roles references associated with this Sales Lead, such as the prospect company, decision-makers, sales or marketing representatives, or other stakeholders involved in the sales process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/relatedParty
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: Array of references to agreements or terms discussed with the prospect as part of this Sales Lead. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/agreement
    prospectContactMedium:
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
            description: Type of the contact medium to qualify it like pro email / personal email. This is not used to define the contact medium used.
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
      description: List of contact mediums for the prospect, including telephone, email, postal address, or other communication channels through which the prospect can be contacted.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/prospectContactMedium
    productSpecification:
      type: array
      items:
        type: string
        format: uri
      description: List of product specifications related to the Sales Lead, defining the technical and/or functional characteristics of products that could be offered. In TMF this is an array of ProductSpecificationRef objects; here the NGSI-LD ids of the referenced ProductSpecification entities (urn:ngsi-ld:ProductSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/productSpecification
    category:
      type: string
      format: uri
      description: Reference to a category in the catalog. In TMF this is a CategoryRef object; here the NGSI-LD id of the referenced Category entity (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/category
    salesOpportunity:
      type: array
      items:
        type: string
        format: uri
      description: Reference to the sales opportunity that was created from this Sales Lead once it was qualified and progressed through the sales process. In TMF this is an array of SalesOpportunityRef objects; here the NGSI-LD ids of the referenced SalesOpportunity entities (urn:ngsi-ld:SalesOpportunity:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/salesOpportunity
    product:
      type: array
      items:
        type: string
        format: uri
      description: Reference to the product(s) from the inventory associated with this Sales Lead. In TMF this is an array of ProductRef objects; here the NGSI-LD ids of the referenced Product entities (urn:ngsi-ld:Product:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/product
    note:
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
            description: Identifier of the note within its containing entity
            examples:
            - afa9-3d90aaa8da0f
          author:
            type: string
            description: Author of the note
            examples:
            - Mr. N. Bene
          date:
            type: string
            format: date-time
            description: Date of the note
            examples:
            - '2020-11-20T08:00:00Z'
          text:
            type: string
            description: Text of the note
            examples:
            - This is important
      description: A user-generated text entry providing contextual information or commentary.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/note
    name:
      type: string
      description: Name of the salesLead
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/name
    creationDate:
      type: string
      format: date-time
      description: Date and time of the salesLead creation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/creationDate
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update to the salesLead
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesLead/properties/lastUpdate
  type: object
  description: A Sales Lead is a record that captures the initial interest expressed by a prospect (an individual or organization) in products or services. As a preliminary artifact in the sales funnel, it contains unverified information that must be nurtured and qualified. A lead is ultimately converted into a Sales Opportunity or is disqualified. (TM Forum TMF699 Sales Management 5.0.0, OpenAPI component SalesLead; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/SalesLead/schema.json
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

#### SalesLead NGSI-v2 key-values Example

Here is an example of a SalesLead in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesLead:123",
  "type": "SalesLead",
  "tmfId": "123",
  "tmfType": "SalesLead",
  "creationDate": "2026-01-19T12:27:59.123Z",
  "description": "salesLead generated by a clic on a commercial link",
  "name": "Campaign 17 salesLead 7852",
  "priority": "medium",
  "rating": "hot",
  "referredDate": "2026-01-19T12:27:59.123Z",
  "status": "inProgress",
  "statusChangeDate": "2026-01-25T15:53:29.961Z",
  "statusChangeReason": "Lead accepted by marketing team",
  "marketSegment": {
    "id": "657",
    "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketSegment/657",
    "name": "Active youngs market segment",
    "@type": "MarketSegmentRef",
    "@referredType": "MarketSegment"
  },
  "marketingCampaign": {
    "id": "21",
    "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketingCampaign/21",
    "name": "January 2026 campaign for Orange Bank",
    "@type": "MarketingCampaignRef",
    "@referredType": "MarketingCampaign"
  },
  "channel": {
    "id": "1",
    "name": "www.orange.fr",
    "@type": "ChannelRef",
    "@referredType": "Channel"
  },
  "productOffering": [
    "urn:ngsi-ld:ProductOffering:42"
  ],
  "category": "urn:ngsi-ld:Category:15",
  "salesOpportunity": [
    "urn:ngsi-ld:SalesOpportunity:7894325"
  ],
  "product": [
    "urn:ngsi-ld:Product:7321"
  ],
  "revenueEstimate": [
    {
      "amount": {
        "unit": "EUR",
        "value": 1200
      },
      "revenueType": "oneTime"
    }
  ],
  "note": [
    {
      "author": "customer care agent",
      "date": "2026-01-22T15:53:29.961Z",
      "text": "Customer with a very good credit profile",
      "@type": "Note"
    }
  ],
  "prospectContactMedium": [
    {
      "@type": "EmailContactMedium",
      "preferred": true,
      "contactType": "email",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00Z",
        "endDateTime": "2026-01-01T00:00:00Z"
      },
      "emailAddress": "contact@example.com"
    },
    {
      "@type": "PhoneContactMedium",
      "preferred": true,
      "contactType": "homePhone",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00Z",
        "endDateTime": "2026-01-01T00:00:00Z"
      },
      "phoneNumber": "+44 7700 900104"
    },
    {
      "@type": "GeographicAddressContactMedium",
      "preferred": false,
      "contactType": "homeAddress",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00Z",
        "endDateTime": "2026-01-01T00:00:00Z"
      },
      "city": "Exampletown",
      "country": "France",
      "postCode": "00000",
      "street1": "1 Example Street"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "prospect",
      "partyOrPartyRole": {
        "id": "83140",
        "href": "https://host:port/partyManagement/v5/individual/83140",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    },
    {
      "role": "marketing team",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "127",
        "@type": "PartyRef",
        "href": "https://host:port/partyManagement/v5/individual/127",
        "@referredType": "Individual"
      }
    },
    {
      "role": "sales team",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "475",
        "@type": "PartyRef",
        "href": "https://host:port/partyManagement/v5/individual/475",
        "@referredType": "Individual"
      }
    }
  ],
  "validFor": {
    "startDateTime": "2026-01-19T12:27:59.123Z",
    "endDateTime": "2026-02-19T12:27:59.123Z"
  },
  "source": "Adapted from the example payload 'SalesLead_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### SalesLead NGSI-v2 normalized Example

Here is an example of a SalesLead in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesLead:123",
  "type": "SalesLead",
  "tmfId": {
    "type": "Text",
    "value": "123"
  },
  "tmfType": {
    "type": "Text",
    "value": "SalesLead"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2026-01-19T12:27:59.123Z"
  },
  "description": {
    "type": "Text",
    "value": "salesLead generated by a clic on a commercial link"
  },
  "name": {
    "type": "Text",
    "value": "Campaign 17 salesLead 7852"
  },
  "priority": {
    "type": "Text",
    "value": "medium"
  },
  "rating": {
    "type": "Text",
    "value": "hot"
  },
  "referredDate": {
    "type": "DateTime",
    "value": "2026-01-19T12:27:59.123Z"
  },
  "status": {
    "type": "Text",
    "value": "inProgress"
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2026-01-25T15:53:29.961Z"
  },
  "statusChangeReason": {
    "type": "Text",
    "value": "Lead accepted by marketing team"
  },
  "marketSegment": {
    "type": "StructuredValue",
    "value": {
      "id": "657",
      "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketSegment/657",
      "name": "Active youngs market segment",
      "@type": "MarketSegmentRef",
      "@referredType": "MarketSegment"
    }
  },
  "marketingCampaign": {
    "type": "StructuredValue",
    "value": {
      "id": "21",
      "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketingCampaign/21",
      "name": "January 2026 campaign for Orange Bank",
      "@type": "MarketingCampaignRef",
      "@referredType": "MarketingCampaign"
    }
  },
  "channel": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "name": "www.orange.fr",
      "@type": "ChannelRef",
      "@referredType": "Channel"
    }
  },
  "productOffering": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ProductOffering:42"
    ]
  },
  "category": {
    "type": "URL",
    "value": "urn:ngsi-ld:Category:15"
  },
  "salesOpportunity": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:SalesOpportunity:7894325"
    ]
  },
  "product": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Product:7321"
    ]
  },
  "revenueEstimate": {
    "type": "StructuredValue",
    "value": [
      {
        "amount": {
          "unit": "EUR",
          "value": 1200
        },
        "revenueType": "oneTime"
      }
    ]
  },
  "note": {
    "type": "StructuredValue",
    "value": [
      {
        "author": "customer care agent",
        "date": "2026-01-22T15:53:29.961Z",
        "text": "Customer with a very good credit profile",
        "@type": "Note"
      }
    ]
  },
  "prospectContactMedium": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "EmailContactMedium",
        "preferred": true,
        "contactType": "email",
        "validFor": {
          "startDateTime": "2018-06-12T00:00:00Z",
          "endDateTime": "2026-01-01T00:00:00Z"
        },
        "emailAddress": "contact@example.com"
      },
      {
        "@type": "PhoneContactMedium",
        "preferred": true,
        "contactType": "homePhone",
        "validFor": {
          "startDateTime": "2018-06-12T00:00:00Z",
          "endDateTime": "2026-01-01T00:00:00Z"
        },
        "phoneNumber": "+44 7700 900104"
      },
      {
        "@type": "GeographicAddressContactMedium",
        "preferred": false,
        "contactType": "homeAddress",
        "validFor": {
          "startDateTime": "2018-06-12T00:00:00Z",
          "endDateTime": "2026-01-01T00:00:00Z"
        },
        "city": "Exampletown",
        "country": "France",
        "postCode": "00000",
        "street1": "1 Example Street"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "prospect",
        "partyOrPartyRole": {
          "id": "83140",
          "href": "https://host:port/partyManagement/v5/individual/83140",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      },
      {
        "role": "marketing team",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "127",
          "@type": "PartyRef",
          "href": "https://host:port/partyManagement/v5/individual/127",
          "@referredType": "Individual"
        }
      },
      {
        "role": "sales team",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "475",
          "@type": "PartyRef",
          "href": "https://host:port/partyManagement/v5/individual/475",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2026-01-19T12:27:59.123Z",
      "endDateTime": "2026-02-19T12:27:59.123Z"
    }
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'SalesLead_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### SalesLead NGSI-LD key-values Example

Here is an example of a SalesLead in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesLead:123",
  "type": "SalesLead",
  "tmfId": "123",
  "tmfType": "SalesLead",
  "creationDate": "2026-01-19T12:27:59.123Z",
  "description": "salesLead generated by a clic on a commercial link",
  "name": "Campaign 17 salesLead 7852",
  "priority": "medium",
  "rating": "hot",
  "referredDate": "2026-01-19T12:27:59.123Z",
  "status": "inProgress",
  "statusChangeDate": "2026-01-25T15:53:29.961Z",
  "statusChangeReason": "Lead accepted by marketing team",
  "marketSegment": {
    "id": "657",
    "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketSegment/657",
    "name": "Active youngs market segment",
    "@type": "MarketSegmentRef",
    "@referredType": "MarketSegment"
  },
  "marketingCampaign": {
    "id": "21",
    "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketingCampaign/21",
    "name": "January 2026 campaign for Orange Bank",
    "@type": "MarketingCampaignRef",
    "@referredType": "MarketingCampaign"
  },
  "channel": {
    "id": "1",
    "name": "www.orange.fr",
    "@type": "ChannelRef",
    "@referredType": "Channel"
  },
  "productOffering": [
    "urn:ngsi-ld:ProductOffering:42"
  ],
  "category": "urn:ngsi-ld:Category:15",
  "salesOpportunity": [
    "urn:ngsi-ld:SalesOpportunity:7894325"
  ],
  "product": [
    "urn:ngsi-ld:Product:7321"
  ],
  "revenueEstimate": [
    {
      "amount": {
        "unit": "EUR",
        "value": 1200
      },
      "revenueType": "oneTime"
    }
  ],
  "note": [
    {
      "author": "customer care agent",
      "date": "2026-01-22T15:53:29.961Z",
      "text": "Customer with a very good credit profile",
      "@type": "Note"
    }
  ],
  "prospectContactMedium": [
    {
      "@type": "EmailContactMedium",
      "preferred": true,
      "contactType": "email",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00Z",
        "endDateTime": "2026-01-01T00:00:00Z"
      },
      "emailAddress": "contact@example.com"
    },
    {
      "@type": "PhoneContactMedium",
      "preferred": true,
      "contactType": "homePhone",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00Z",
        "endDateTime": "2026-01-01T00:00:00Z"
      },
      "phoneNumber": "+44 7700 900104"
    },
    {
      "@type": "GeographicAddressContactMedium",
      "preferred": false,
      "contactType": "homeAddress",
      "validFor": {
        "startDateTime": "2018-06-12T00:00:00Z",
        "endDateTime": "2026-01-01T00:00:00Z"
      },
      "city": "Exampletown",
      "country": "France",
      "postCode": "00000",
      "street1": "1 Example Street"
    }
  ],
  "relatedParty": [
    {
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "role": "prospect",
      "partyOrPartyRole": {
        "id": "83140",
        "href": "https://host:port/partyManagement/v5/individual/83140",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    },
    {
      "role": "marketing team",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "127",
        "@type": "PartyRef",
        "href": "https://host:port/partyManagement/v5/individual/127",
        "@referredType": "Individual"
      }
    },
    {
      "role": "sales team",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "475",
        "@type": "PartyRef",
        "href": "https://host:port/partyManagement/v5/individual/475",
        "@referredType": "Individual"
      }
    }
  ],
  "validFor": {
    "startDateTime": "2026-01-19T12:27:59.123Z",
    "endDateTime": "2026-02-19T12:27:59.123Z"
  },
  "source": "Adapted from the example payload 'SalesLead_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/SalesLead/context.jsonld"
  ]
}
```

</details>

#### SalesLead NGSI-LD normalized Example

Here is an example of a SalesLead in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesLead:123",
  "type": "SalesLead",
  "tmfId": {
    "type": "Property",
    "value": "123"
  },
  "tmfType": {
    "type": "Property",
    "value": "SalesLead"
  },
  "creationDate": {
    "type": "Property",
    "value": "2026-01-19T12:27:59.123Z"
  },
  "description": {
    "type": "Property",
    "value": "salesLead generated by a clic on a commercial link"
  },
  "name": {
    "type": "Property",
    "value": "Campaign 17 salesLead 7852"
  },
  "priority": {
    "type": "Property",
    "value": "medium"
  },
  "rating": {
    "type": "Property",
    "value": "hot"
  },
  "referredDate": {
    "type": "Property",
    "value": "2026-01-19T12:27:59.123Z"
  },
  "status": {
    "type": "Property",
    "value": "inProgress"
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2026-01-25T15:53:29.961Z"
  },
  "statusChangeReason": {
    "type": "Property",
    "value": "Lead accepted by marketing team"
  },
  "marketSegment": {
    "type": "Property",
    "value": {
      "id": "657",
      "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketSegment/657",
      "name": "Active youngs market segment",
      "@type": "MarketSegmentRef",
      "@referredType": "MarketSegment"
    }
  },
  "marketingCampaign": {
    "type": "Property",
    "value": {
      "id": "21",
      "href": "https://serverRoot/tmf-api/marketingManagement/v5/marketingCampaign/21",
      "name": "January 2026 campaign for Orange Bank",
      "@type": "MarketingCampaignRef",
      "@referredType": "MarketingCampaign"
    }
  },
  "channel": {
    "type": "Property",
    "value": {
      "id": "1",
      "name": "www.orange.fr",
      "@type": "ChannelRef",
      "@referredType": "Channel"
    }
  },
  "productOffering": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ProductOffering:42"
    ]
  },
  "category": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Category:15"
  },
  "salesOpportunity": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:SalesOpportunity:7894325"
    ]
  },
  "product": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Product:7321"
    ]
  },
  "revenueEstimate": {
    "type": "Property",
    "value": [
      {
        "amount": {
          "unit": "EUR",
          "value": 1200
        },
        "revenueType": "oneTime"
      }
    ]
  },
  "note": {
    "type": "Property",
    "value": [
      {
        "author": "customer care agent",
        "date": "2026-01-22T15:53:29.961Z",
        "text": "Customer with a very good credit profile",
        "@type": "Note"
      }
    ]
  },
  "prospectContactMedium": {
    "type": "Property",
    "value": [
      {
        "@type": "EmailContactMedium",
        "preferred": true,
        "contactType": "email",
        "validFor": {
          "startDateTime": "2018-06-12T00:00:00Z",
          "endDateTime": "2026-01-01T00:00:00Z"
        },
        "emailAddress": "contact@example.com"
      },
      {
        "@type": "PhoneContactMedium",
        "preferred": true,
        "contactType": "homePhone",
        "validFor": {
          "startDateTime": "2018-06-12T00:00:00Z",
          "endDateTime": "2026-01-01T00:00:00Z"
        },
        "phoneNumber": "+44 7700 900104"
      },
      {
        "@type": "GeographicAddressContactMedium",
        "preferred": false,
        "contactType": "homeAddress",
        "validFor": {
          "startDateTime": "2018-06-12T00:00:00Z",
          "endDateTime": "2026-01-01T00:00:00Z"
        },
        "city": "Exampletown",
        "country": "France",
        "postCode": "00000",
        "street1": "1 Example Street"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "role": "prospect",
        "partyOrPartyRole": {
          "id": "83140",
          "href": "https://host:port/partyManagement/v5/individual/83140",
          "@type": "PartyRef",
          "@referredType": "Individual"
        }
      },
      {
        "role": "marketing team",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "127",
          "@type": "PartyRef",
          "href": "https://host:port/partyManagement/v5/individual/127",
          "@referredType": "Individual"
        }
      },
      {
        "role": "sales team",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "475",
          "@type": "PartyRef",
          "href": "https://host:port/partyManagement/v5/individual/475",
          "@referredType": "Individual"
        }
      }
    ]
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2026-01-19T12:27:59.123Z",
      "endDateTime": "2026-02-19T12:27:59.123Z"
    }
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'SalesLead_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/SalesLead/context.jsonld"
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
