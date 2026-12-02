<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SalesOpportunity
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Sales Opportunity represents a qualified potential for a sale, created when a prospect demonstrates a concrete and actionable interest. As a formal entry in the sales pipeline, it is tracked with an estimated value, a timeline, and a probability of success. Its lifecycle is managed through defined sales stages until it is won or lost. (TM Forum TMF699 Sales Management 5.0.0, OpenAPI component SalesOpportunity; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:SalesOpportunity:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SalesOpportunity'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'SalesOpportunity' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:SalesOpportunity:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `creationDate[date-time]`: Date and time of the SalesOpportunity creation. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/creationDate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/creationDate)
- `description[string]`: Concise and comprehensive description of the SalesOpportunity. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/description](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/description)
- `salesLead[array]`: References to the SalesLead resources that gave rise to this SalesOpportunity. In TMF this is an array of SalesLeadRef objects; here the NGSI-LD ids of the referenced SalesLead entities (urn:ngsi-ld:SalesLead:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesLead](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesLead)
- `rating[string]`: Identifies the potential of the opportunity for becoming a sale, with common values being hot, warm, or cold. This overall rating is typically aggregated from its items, often reflecting the highest potential among them. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/rating](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/rating)
- `referredDate[date-time]`: Date when the prospect information was received (for example, from a trade show). Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/referredDate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/referredDate)
- `status[string]`: Valid values for the lifecycle state of a opportunity resource. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/status](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/status)
- `statusChangeDate[date-time]`: Date and time of the last update of status. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/statusChangeDate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/statusChangeDate)
- `statusChangeReason[string]`: Reason why the status has changed. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/statusChangeReason](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/statusChangeReason)
- `salesOpportunityType[string]`: Indicates the nature of the SalesOpportunity, such us: newBusiness, upsell, renewal, cross-sell, etc. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesOpportunityType](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesOpportunityType)
- `revenueEstimate[array]`: The aggregated and consolidated total value of the revenue estimate for the sales opportunity, which can be derived from the sum of its items or from a specific estimation at the opportunity level. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/revenueEstimate](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/revenueEstimate)
- `priority[string]`: Urgency of working for this sales lead or sales opportunity. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/priority](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/priority)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/validFor](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `category[uri]`: Reference to a category in the catalog. In TMF this is a CategoryRef object; here the NGSI-LD id of the referenced Category entity (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/category](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/category)
- `channel[object]`: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/channel](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/channel)
- `marketSegment[object]`: provides references to the corresponding market segment as target of product offerings. A market segment is grouping of Parties, GeographicAreas, SalesChannels, and so forth. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/marketSegment](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/marketSegment)
- `marketingCampaign[object]`: MarketingCampaign reference. Marketing campaign represents the carrier-initiated marketing activity which aims at the better recognition about its brand and offerings by the market. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/marketingCampaign](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/marketingCampaign)
- `note[array]`: A user-generated text entry providing contextual information or commentary. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/note](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/note)
- `agreement[array]`: A formal agreement that documents the commercial terms and commitments negotiated and agreed upon during the lifecycle of a sales opportunity. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/agreement](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/agreement)
- `relatedParty[array]`: A reference to an involved party, which is identified either by its core entity or by the specific role it plays in the context of the interaction. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/relatedParty](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/relatedParty)
- `quote[array]`: A formal offer, generated during the sales opportunity lifecycle, that details the proposed products, services, and pricing. In TMF this is an array of QuoteRef objects; here the NGSI-LD ids of the referenced Quote entities (urn:ngsi-ld:Quote:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/quote](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/quote)
- `salesProject[array]`: An array of references to sales projects or initiatives to which this opportunity belongs. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesProject](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesProject)
- `salesOpportunityItem[array]`: A collection of line items that constitutes the detailed scope of the sales opportunity, with each item specifying a target product or service, its quantity, its estimated value and all specific information. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesOpportunityItem](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesOpportunityItem)
- `name[string]`: Name of the SalesOpportunity. Model: [https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/name](https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/name)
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
SalesOpportunity:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:SalesOpportunity:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - SalesOpportunity
      description: NGSI-LD Entity type. It must be equal to 'SalesOpportunity'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''SalesOpportunity'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:SalesOpportunity:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    creationDate:
      type: string
      format: date-time
      description: Date and time of the SalesOpportunity creation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/creationDate
    description:
      type: string
      description: Concise and comprehensive description of the SalesOpportunity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/description
    salesLead:
      type: array
      items:
        type: string
        format: uri
      description: References to the SalesLead resources that gave rise to this SalesOpportunity. In TMF this is an array of SalesLeadRef objects; here the NGSI-LD ids of the referenced SalesLead entities (urn:ngsi-ld:SalesLead:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesLead
    rating:
      type: string
      description: Identifies the potential of the opportunity for becoming a sale, with common values being hot, warm, or cold. This overall rating is typically aggregated from its items, often reflecting the highest potential among them.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/rating
    referredDate:
      type: string
      format: date-time
      description: Date when the prospect information was received (for example, from a trade show).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/referredDate
    status:
      enum:
      - accepted
      - acknowledged
      - cancelled
      - inProgress
      - pending
      - rejected
      type: string
      description: Valid values for the lifecycle state of a opportunity resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/status
    statusChangeDate:
      type: string
      format: date-time
      description: Date and time of the last update of status.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/statusChangeDate
    statusChangeReason:
      type: string
      description: Reason why the status has changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/statusChangeReason
    salesOpportunityType:
      type: string
      description: 'Indicates the nature of the SalesOpportunity, such us: newBusiness, upsell, renewal, cross-sell, etc.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesOpportunityType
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
      description: The aggregated and consolidated total value of the revenue estimate for the sales opportunity, which can be derived from the sum of its items or from a specific estimation at the opportunity level.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/revenueEstimate
    priority:
      enum:
      - low
      - medium
      - high
      type: string
      description: Urgency of working for this sales lead or sales opportunity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/priority
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/validFor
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
    category:
      type: string
      format: uri
      description: Reference to a category in the catalog. In TMF this is a CategoryRef object; here the NGSI-LD id of the referenced Category entity (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/category
    channel:
      type: object
      description: The channel to which the resource reference to. e.g. channel for selling product offerings, channel for opening a trouble ticket etc..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/channel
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
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/marketSegment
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
    marketingCampaign:
      type: object
      description: MarketingCampaign reference. Marketing campaign represents the carrier-initiated marketing activity which aims at the better recognition about its brand and offerings by the market
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/marketingCampaign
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
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/note
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: A formal agreement that documents the commercial terms and commitments negotiated and agreed upon during the lifecycle of a sales opportunity. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/agreement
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
      description: A reference to an involved party, which is identified either by its core entity or by the specific role it plays in the context of the interaction.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/relatedParty
    quote:
      type: array
      items:
        type: string
        format: uri
      description: A formal offer, generated during the sales opportunity lifecycle, that details the proposed products, services, and pricing. In TMF this is an array of QuoteRef objects; here the NGSI-LD ids of the referenced Quote entities (urn:ngsi-ld:Quote:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/quote
    salesProject:
      type: array
      items:
        type: object
        description: provides a reference to the sales project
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
      description: An array of references to sales projects or initiatives to which this opportunity belongs.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesProject
    salesOpportunityItem:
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
            description: Identifier (index) of the SalesOpportunityItem
          action:
            type: string
            description: Action to be performed on this SalesOpportunity item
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
                    unit: {}
                    value: {}
                description:
                  type: string
                  description: Concise and comprehensive description of the Revenue Estimate, including the context and the assumptions behind the estimation.
                revenueType:
                  type: string
                  description: Indicates the nature of the revenue, such as recurring, one-time, ongoing, etc.
              required:
              - amount
            description: The estimated revenue for this sales opportunity item, which can be derived from the sum of its components or from a specific estimation at the item level.
          rating:
            type: string
            description: Identifies the potential of the opportunity item for becoming a sale, with common values being hot, warm, or cold.
          priority:
            enum:
            - low
            - medium
            - high
            type: string
            description: Urgency of working for this sales lead or sales opportunity
          salesOpportunityItemStatus:
            enum:
            - accepted
            - acknowledged
            - cancelled
            - inProgress
            - pending
            - rejected
            type: string
            description: Valid values for the lifecycle state of a salesLead resource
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
          product:
            type: object
            description: A Product reference
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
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
          salesActivity:
            type: array
            items:
              type: object
              description: provides a reference to the sales activity
              allOf:
              - allOf:
                - {}
                - {}
                - {}
            description: References to the sales activity(ies) linked to this salesOpportunityItem
          quoteItem:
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
              - quoteHref:
                  type: string
                  description: Reference of the related quote.
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
                quoteId:
                  type: string
                  description: Unique identifier of a refered quote.
                quoteItemId:
                  type: string
                  description: Identifier of a quote item.
            description: References to the quote items linked to this salesOpportunityItem
          productOffering:
            allOf:
            - allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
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
            - type: object
              description: ProductOffering reference. A product offering represents entities that are orderable from the provider of the catalog, this resource includes pricing information.
              properties:
                version:
                  type: string
                  description: Version of the product offering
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
            description: Textual information capturing comments, context, or remarks related to the item.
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
                  - {}
                  - {}
            description: A reference to a party or a partyRole involved with this specific item.
      description: A collection of line items that constitutes the detailed scope of the sales opportunity, with each item specifying a target product or service, its quantity, its estimated value and all specific information.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/salesOpportunityItem
    name:
      type: string
      description: Name of the SalesOpportunity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF699_Sales/blob/v5.0.0/TMF699-Sales-v5.0.0.oas.yaml#/components/schemas/SalesOpportunity/properties/name
  type: object
  description: A Sales Opportunity represents a qualified potential for a sale, created when a prospect demonstrates a concrete and actionable interest. As a formal entry in the sales pipeline, it is tracked with an estimated value, a timeline, and a probability of success. Its lifecycle is managed through defined sales stages until it is won or lost. (TM Forum TMF699 Sales Management 5.0.0, OpenAPI component SalesOpportunity; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/SalesOpportunity/schema.json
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

#### SalesOpportunity NGSI-v2 key-values Example

Here is an example of a SalesOpportunity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesOpportunity:7894325",
  "type": "SalesOpportunity",
  "tmfId": "7894325",
  "tmfType": "SalesOpportunity",
  "name": "GoBank account",
  "creationDate": "2022-03-30T12:27:59.123Z",
  "rating": "hot",
  "status": "inProgress",
  "revenueEstimate": [
    {
      "amount": {
        "unit": "EUR",
        "value": 1200
      },
      "revenueType": "oneTime"
    }
  ],
  "validFor": {
    "startDateTime": "2022-03-30T12:27:59.123Z",
    "endDateTime": "2022-04-30T12:27:59.123Z"
  },
  "salesLead": [
    "urn:ngsi-ld:SalesLead:123"
  ],
  "relatedParty": [
    {
      "role": "marketing team",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "128",
        "@type": "PartyRef",
        "href": "https://host:port/partyManagement/v5/organization/127128",
        "name": "GoBank Account",
        "@referredType": "Organization"
      }
    }
  ],
  "salesOpportunityItem": [
    {
      "id": "100",
      "@type": "SalesOpportunityItem",
      "rating": "hot",
      "priority": "medium",
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "prospect",
          "partyOrPartyRole": {
            "id": "94587",
            "href": "https://host:port/partyManagement/v5/individual/94587",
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
      "salesActivity": [
        {
          "id": "7321-0a6f",
          "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/7321-0a6f",
          "name": "Prospect called by Jane Doe",
          "@type": "SalesActivityRef",
          "@referredType": "SalesActivity"
        },
        {
          "id": "6dc1-41ca",
          "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/6dc1-41ca",
          "name": "Contract sent to prospect by email",
          "@type": "SalesActivityRef",
          "@referredType": "SalesActivity"
        }
      ],
      "validFor": {
        "startDateTime": "2022-03-30T12:27:59.123Z",
        "endDateTime": "2022-04-30T12:27:59.123Z"
      },
      "productOffering": {
        "id": "42",
        "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
        "name": "Gold Credit Card",
        "@type": "ProductOfferingRef",
        "@referredType": "ProductOffering"
      }
    },
    {
      "id": "200",
      "@type": "SalesOpportunityItem",
      "rating": "hot",
      "priority": "medium",
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "prospect",
          "partyOrPartyRole": {
            "id": "94587",
            "href": "https://host:port/partyManagement/v5/individual/94587",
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
        "startDateTime": "2022-03-30T12:27:59.123Z",
        "endDateTime": "2022-04-30T12:27:59.123Z"
      },
      "productOffering": {
        "id": "42",
        "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
        "name": "Gold Credit Card",
        "@type": "ProductOfferingRef",
        "@referredType": "ProductOffering"
      }
    }
  ],
  "source": "Adapted from the example payload 'SalesOpportunity_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### SalesOpportunity NGSI-v2 normalized Example

Here is an example of a SalesOpportunity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesOpportunity:7894325",
  "type": "SalesOpportunity",
  "tmfId": {
    "type": "Text",
    "value": "7894325"
  },
  "tmfType": {
    "type": "Text",
    "value": "SalesOpportunity"
  },
  "name": {
    "type": "Text",
    "value": "GoBank account"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2022-03-30T12:27:59.123Z"
  },
  "rating": {
    "type": "Text",
    "value": "hot"
  },
  "status": {
    "type": "Text",
    "value": "inProgress"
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
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2022-03-30T12:27:59.123Z",
      "endDateTime": "2022-04-30T12:27:59.123Z"
    }
  },
  "salesLead": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:SalesLead:123"
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "marketing team",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "128",
          "@type": "PartyRef",
          "href": "https://host:port/partyManagement/v5/organization/127128",
          "name": "GoBank Account",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "salesOpportunityItem": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "100",
        "@type": "SalesOpportunityItem",
        "rating": "hot",
        "priority": "medium",
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "prospect",
            "partyOrPartyRole": {
              "id": "94587",
              "href": "https://host:port/partyManagement/v5/individual/94587",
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
        "salesActivity": [
          {
            "id": "7321-0a6f",
            "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/7321-0a6f",
            "name": "Prospect called by Jane Doe",
            "@type": "SalesActivityRef",
            "@referredType": "SalesActivity"
          },
          {
            "id": "6dc1-41ca",
            "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/6dc1-41ca",
            "name": "Contract sent to prospect by email",
            "@type": "SalesActivityRef",
            "@referredType": "SalesActivity"
          }
        ],
        "validFor": {
          "startDateTime": "2022-03-30T12:27:59.123Z",
          "endDateTime": "2022-04-30T12:27:59.123Z"
        },
        "productOffering": {
          "id": "42",
          "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
          "name": "Gold Credit Card",
          "@type": "ProductOfferingRef",
          "@referredType": "ProductOffering"
        }
      },
      {
        "id": "200",
        "@type": "SalesOpportunityItem",
        "rating": "hot",
        "priority": "medium",
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "prospect",
            "partyOrPartyRole": {
              "id": "94587",
              "href": "https://host:port/partyManagement/v5/individual/94587",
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
          "startDateTime": "2022-03-30T12:27:59.123Z",
          "endDateTime": "2022-04-30T12:27:59.123Z"
        },
        "productOffering": {
          "id": "42",
          "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
          "name": "Gold Credit Card",
          "@type": "ProductOfferingRef",
          "@referredType": "ProductOffering"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'SalesOpportunity_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### SalesOpportunity NGSI-LD key-values Example

Here is an example of a SalesOpportunity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesOpportunity:7894325",
  "type": "SalesOpportunity",
  "tmfId": "7894325",
  "tmfType": "SalesOpportunity",
  "name": "GoBank account",
  "creationDate": "2022-03-30T12:27:59.123Z",
  "rating": "hot",
  "status": "inProgress",
  "revenueEstimate": [
    {
      "amount": {
        "unit": "EUR",
        "value": 1200
      },
      "revenueType": "oneTime"
    }
  ],
  "validFor": {
    "startDateTime": "2022-03-30T12:27:59.123Z",
    "endDateTime": "2022-04-30T12:27:59.123Z"
  },
  "salesLead": [
    "urn:ngsi-ld:SalesLead:123"
  ],
  "relatedParty": [
    {
      "role": "marketing team",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "id": "128",
        "@type": "PartyRef",
        "href": "https://host:port/partyManagement/v5/organization/127128",
        "name": "GoBank Account",
        "@referredType": "Organization"
      }
    }
  ],
  "salesOpportunityItem": [
    {
      "id": "100",
      "@type": "SalesOpportunityItem",
      "rating": "hot",
      "priority": "medium",
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "prospect",
          "partyOrPartyRole": {
            "id": "94587",
            "href": "https://host:port/partyManagement/v5/individual/94587",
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
      "salesActivity": [
        {
          "id": "7321-0a6f",
          "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/7321-0a6f",
          "name": "Prospect called by Jane Doe",
          "@type": "SalesActivityRef",
          "@referredType": "SalesActivity"
        },
        {
          "id": "6dc1-41ca",
          "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/6dc1-41ca",
          "name": "Contract sent to prospect by email",
          "@type": "SalesActivityRef",
          "@referredType": "SalesActivity"
        }
      ],
      "validFor": {
        "startDateTime": "2022-03-30T12:27:59.123Z",
        "endDateTime": "2022-04-30T12:27:59.123Z"
      },
      "productOffering": {
        "id": "42",
        "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
        "name": "Gold Credit Card",
        "@type": "ProductOfferingRef",
        "@referredType": "ProductOffering"
      }
    },
    {
      "id": "200",
      "@type": "SalesOpportunityItem",
      "rating": "hot",
      "priority": "medium",
      "relatedParty": [
        {
          "@type": "RelatedPartyRefOrPartyRoleRef",
          "role": "prospect",
          "partyOrPartyRole": {
            "id": "94587",
            "href": "https://host:port/partyManagement/v5/individual/94587",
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
        "startDateTime": "2022-03-30T12:27:59.123Z",
        "endDateTime": "2022-04-30T12:27:59.123Z"
      },
      "productOffering": {
        "id": "42",
        "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
        "name": "Gold Credit Card",
        "@type": "ProductOfferingRef",
        "@referredType": "ProductOffering"
      }
    }
  ],
  "source": "Adapted from the example payload 'SalesOpportunity_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/SalesOpportunity/context.jsonld"
  ]
}
```

</details>

#### SalesOpportunity NGSI-LD normalized Example

Here is an example of a SalesOpportunity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SalesOpportunity:7894325",
  "type": "SalesOpportunity",
  "tmfId": {
    "type": "Property",
    "value": "7894325"
  },
  "tmfType": {
    "type": "Property",
    "value": "SalesOpportunity"
  },
  "name": {
    "type": "Property",
    "value": "GoBank account"
  },
  "creationDate": {
    "type": "Property",
    "value": "2022-03-30T12:27:59.123Z"
  },
  "rating": {
    "type": "Property",
    "value": "hot"
  },
  "status": {
    "type": "Property",
    "value": "inProgress"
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
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2022-03-30T12:27:59.123Z",
      "endDateTime": "2022-04-30T12:27:59.123Z"
    }
  },
  "salesLead": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:SalesLead:123"
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "marketing team",
        "@type": "RelatedPartyRefOrPartyRoleRef",
        "partyOrPartyRole": {
          "id": "128",
          "@type": "PartyRef",
          "href": "https://host:port/partyManagement/v5/organization/127128",
          "name": "GoBank Account",
          "@referredType": "Organization"
        }
      }
    ]
  },
  "salesOpportunityItem": {
    "type": "Property",
    "value": [
      {
        "id": "100",
        "@type": "SalesOpportunityItem",
        "rating": "hot",
        "priority": "medium",
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "prospect",
            "partyOrPartyRole": {
              "id": "94587",
              "href": "https://host:port/partyManagement/v5/individual/94587",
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
        "salesActivity": [
          {
            "id": "7321-0a6f",
            "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/7321-0a6f",
            "name": "Prospect called by Jane Doe",
            "@type": "SalesActivityRef",
            "@referredType": "SalesActivity"
          },
          {
            "id": "6dc1-41ca",
            "href": "https://serverRoot/tmf-api/salesManagement/v5/salesActivity/6dc1-41ca",
            "name": "Contract sent to prospect by email",
            "@type": "SalesActivityRef",
            "@referredType": "SalesActivity"
          }
        ],
        "validFor": {
          "startDateTime": "2022-03-30T12:27:59.123Z",
          "endDateTime": "2022-04-30T12:27:59.123Z"
        },
        "productOffering": {
          "id": "42",
          "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
          "name": "Gold Credit Card",
          "@type": "ProductOfferingRef",
          "@referredType": "ProductOffering"
        }
      },
      {
        "id": "200",
        "@type": "SalesOpportunityItem",
        "rating": "hot",
        "priority": "medium",
        "relatedParty": [
          {
            "@type": "RelatedPartyRefOrPartyRoleRef",
            "role": "prospect",
            "partyOrPartyRole": {
              "id": "94587",
              "href": "https://host:port/partyManagement/v5/individual/94587",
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
          "startDateTime": "2022-03-30T12:27:59.123Z",
          "endDateTime": "2022-04-30T12:27:59.123Z"
        },
        "productOffering": {
          "id": "42",
          "href": "https://serverRoot/tmf-api/productCatalogManagement/v5/productOffering/42",
          "name": "Gold Credit Card",
          "@type": "ProductOfferingRef",
          "@referredType": "ProductOffering"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'SalesOpportunity_retrieve_example_response' of the TMF699 Sales Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/SalesOpportunity/context.jsonld"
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
