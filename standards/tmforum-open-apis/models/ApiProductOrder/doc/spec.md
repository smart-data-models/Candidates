<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ApiProductOrder
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An ApiProductOrder is a specialization of a ProductOrder, which can be used to place an order between a customer and a service provider or between a service provider and a partner and vice versa. (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component ApiProductOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ApiProductOrder:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ApiProductOrder'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ApiProductOrder' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ApiProductOrder:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: Description of the product order. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/description](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/description)
- `externalId[array]`: Can be used to pass the internal identifier of the order in the Channel Partner system. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/externalId](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/externalId)
- `productOrderItem[array]`: An identified part of the order. A product order is decomposed into one or more order items. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/productOrderItem](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/productOrderItem)
- `agreement[array]`: A reference to an agreement defined in the context of the product order. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/agreement](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/agreement)
- `channelPartner[uri]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/channelPartner](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/channelPartner)
- `state[string]`: Possible values for the state of the order. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/state](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/state)
- `stateReason[string]`: A string providing an explanation on the value of the state lifecycle. For instance if the state is rejected, stateReason will provide the reason for rejection. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/stateReason](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/stateReason)
- `creationDate[date-time]`: Date and time when the ProductOrder was created. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/creationDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/creationDate)
- `expectedCompletionDate[date-time]`: Expected delivery date amended by the provider. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/expectedCompletionDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/expectedCompletionDate)
- `completionDate[date-time]`: Date when the ProductOrder was completed. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/completionDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/completionDate)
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
ApiProductOrder:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ApiProductOrder:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ApiProductOrder
      description: NGSI-LD Entity type. It must be equal to 'ApiProductOrder'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ApiProductOrder'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ApiProductOrder:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: Description of the product order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/description
    externalId:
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
      description: Can be used to pass the internal identifier of the order in the Channel Partner system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/externalId
    productOrderItem:
      type: array
      items:
        type: object
        description: An identified part of the order. A product order is decomposed into one or more order items.
        allOf:
        - type: object
          description: General Context ProductOrderItem that can be used as a Domain Specialization Order Item or as a non-specialised OrderItem.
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
      minItems: 1
      description: An identified part of the order. A product order is decomposed into one or more order items.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/productOrderItem
    agreement:
      type: array
      items:
        type: string
        format: uri
      description: A reference to an agreement defined in the context of the product order. In TMF this is an array of AgreementRef objects; here the NGSI-LD ids of the referenced Agreement entities (urn:ngsi-ld:Agreement:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/agreement
    channelPartner:
      type: string
      format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/channelPartner
    state:
      enum:
      - acknowledged
      - rejected
      - pending
      - held
      - inProgress
      - cancelled
      - completed
      - failed
      - partial
      - assessingCancellation
      - pendingCancellation
      - draft
      - inProgress.accepted
      type: string
      description: Possible values for the state of the order
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/state
    stateReason:
      type: string
      description: A string providing an explanation on the value of the state lifecycle. For instance if the state is rejected, stateReason will provide the reason for rejection.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/stateReason
    creationDate:
      type: string
      format: date-time
      description: Date and time when the ProductOrder was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/creationDate
    expectedCompletionDate:
      type: string
      format: date-time
      description: Expected delivery date amended by the provider
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/expectedCompletionDate
    completionDate:
      type: string
      format: date-time
      description: Date when the ProductOrder was completed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/ApiProductOrder/properties/completionDate
  type: object
  description: An ApiProductOrder is a specialization of a ProductOrder, which can be used to place an order between a customer and a service provider or between a service provider and a partner and vice versa. (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component ApiProductOrder; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApiProductOrder/schema.json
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

#### ApiProductOrder NGSI-v2 key-values Example

Here is an example of a ApiProductOrder in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProductOrder:86387671-0997-461b-99c7-d624ffb0640c",
  "type": "ApiProductOrder",
  "tmfType": "ApiProductOrder",
  "tmfId": "86387671-0997-461b-99c7-d624ffb0640c",
  "state": "completed",
  "creationDate": "2025-02-02T12:00:00.00Z",
  "completionDate": "2025-02-02T12:01:00.00Z",
  "externalId": [
    {
      "@type": "ExternalIdentifier",
      "externalIdentifierType": "ApplicationOwnerCustomerOrder",
      "id": "order_2232342",
      "owner": "ChannelPartner"
    }
  ],
  "description": "Camara API order for an Application Owner",
  "productOrderItem": [
    {
      "@type": "ApiProductOrderItemAdd",
      "@baseType": "DCSProductOrderItem",
      "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductOrderItemAdd.schema.json",
      "id": "1",
      "state": "completed",
      "productOffering": {
        "@type": "ProductOfferingRef",
        "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
        "@referredType": "OpenGatewayProductOffering"
      },
      "product": {
        "@type": "ProductRef",
        "id": "8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
        "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProduct/8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
        "@referredType": "ApiProduct"
      },
      "productAction": {
        "@type": "ApiProductActionAddDeviceLocationVerification",
        "@baseType": "ApiProductAction",
        "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductActionAddDeviceLocationVerification_example.schema.json",
        "purpose": "dpv:FraudPreventionAndDetection",
        "bestAccuracy": 500,
        "targetApplication": {
          "@type": "ApplicationRef",
          "id": "f1cba17d-789a-4037-b3e3-2c96e887576c",
          "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/application/f1cba17d-789a-4037-b3e3-2c96e887576c",
          "@referredType": "Application"
        }
      },
      "externalIdentifier": {
        "@type": "ExternalIdentifier",
        "externalIdentifierType": "ApplicationOwnerProduct",
        "id": "device_location_1234",
        "owner": "ChannelPartner"
      },
      "approvedProductOfferingTermOrCondition": [
        {
          "@type": "ProductOfferingTermOrCondition",
          "productOfferingTermOrConditionSpecRef": {
            "@type": "ProductOfferingTermOrConditionSpecRef",
            "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
            "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
          },
          "productOfferingTermOrConditionApproval": {
            "approvalDate": "2023-10-20T00:00:00.000Z"
          },
          "applicationLegalBasisForInputData": "dpv:Consent",
          "process": [
            {
              "@type": "DpvProcess",
              "processingOperation": [
                "dpv:Assess"
              ],
              "context": {
                "@type": "DpvContext",
                "processingContext": [
                  "dpv:AutomatedDecisionMaking",
                  "dpv:AutomatedScoringOfIndividuals"
                ],
                "duration": "dpv:FixedOccurrencesDuration",
                "frequency": "dpv:SingularFrequency"
              },
              "dataExportTransitCountry": [
                {
                  "@type": "DataExportCountry",
                  "countryCode": {
                    "@type": "ISO31661Alpha2StandardIdentifier",
                    "value": "US"
                  },
                  "commercialOrganizationName": "Globy Corporation",
                  "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                }
              ]
            },
            {
              "@type": "DpvProcess",
              "processingOperation": [
                "dpv:Profiling"
              ],
              "context": {
                "@type": "DpvContext",
                "processingContext": [
                  "dpv:AutomatedScoringOfIndividuals"
                ],
                "duration": "dpv:EndlessDuration",
                "frequency": "dpv:SingularFrequency"
              },
              "dataExportTransitCountry": [
                {
                  "@type": "DataExportCountry",
                  "countryCode": {
                    "@type": "ISO31661Alpha2StandardIdentifier",
                    "value": "US"
                  },
                  "commercialOrganizationName": "Globy Corporation",
                  "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                }
              ],
              "dataExportStorageCountry": [
                {
                  "@type": "DataExportCountry",
                  "countryCode": {
                    "@type": "ISO31661Alpha2StandardIdentifier",
                    "value": "US"
                  },
                  "commercialOrganizationName": "Globy Corporation",
                  "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                }
              ]
            }
          ],
          "userConsentScreenshot": {
            "@type": "SimpleAttachment",
            "content": "JVBERi...JSVFT0Y=",
            "mimeType": "application/pdf"
          }
        }
      ]
    }
  ],
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_API_Product_Order_with_add_action_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### ApiProductOrder NGSI-v2 normalized Example

Here is an example of a ApiProductOrder in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProductOrder:86387671-0997-461b-99c7-d624ffb0640c",
  "type": "ApiProductOrder",
  "tmfType": {
    "type": "Text",
    "value": "ApiProductOrder"
  },
  "tmfId": {
    "type": "Text",
    "value": "86387671-0997-461b-99c7-d624ffb0640c"
  },
  "state": {
    "type": "Text",
    "value": "completed"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2025-02-02T12:00:00.00Z"
  },
  "completionDate": {
    "type": "DateTime",
    "value": "2025-02-02T12:01:00.00Z"
  },
  "externalId": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ExternalIdentifier",
        "externalIdentifierType": "ApplicationOwnerCustomerOrder",
        "id": "order_2232342",
        "owner": "ChannelPartner"
      }
    ]
  },
  "description": {
    "type": "Text",
    "value": "Camara API order for an Application Owner"
  },
  "productOrderItem": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "ApiProductOrderItemAdd",
        "@baseType": "DCSProductOrderItem",
        "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductOrderItemAdd.schema.json",
        "id": "1",
        "state": "completed",
        "productOffering": {
          "@type": "ProductOfferingRef",
          "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
          "@referredType": "OpenGatewayProductOffering"
        },
        "product": {
          "@type": "ProductRef",
          "id": "8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
          "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProduct/8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
          "@referredType": "ApiProduct"
        },
        "productAction": {
          "@type": "ApiProductActionAddDeviceLocationVerification",
          "@baseType": "ApiProductAction",
          "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductActionAddDeviceLocationVerification_example.schema.json",
          "purpose": "dpv:FraudPreventionAndDetection",
          "bestAccuracy": 500,
          "targetApplication": {
            "@type": "ApplicationRef",
            "id": "f1cba17d-789a-4037-b3e3-2c96e887576c",
            "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/application/f1cba17d-789a-4037-b3e3-2c96e887576c",
            "@referredType": "Application"
          }
        },
        "externalIdentifier": {
          "@type": "ExternalIdentifier",
          "externalIdentifierType": "ApplicationOwnerProduct",
          "id": "device_location_1234",
          "owner": "ChannelPartner"
        },
        "approvedProductOfferingTermOrCondition": [
          {
            "@type": "ProductOfferingTermOrCondition",
            "productOfferingTermOrConditionSpecRef": {
              "@type": "ProductOfferingTermOrConditionSpecRef",
              "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
              "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
            },
            "productOfferingTermOrConditionApproval": {
              "approvalDate": "2023-10-20T00:00:00.000Z"
            },
            "applicationLegalBasisForInputData": "dpv:Consent",
            "process": [
              {
                "@type": "DpvProcess",
                "processingOperation": [
                  "dpv:Assess"
                ],
                "context": {
                  "@type": "DpvContext",
                  "processingContext": [
                    "dpv:AutomatedDecisionMaking",
                    "dpv:AutomatedScoringOfIndividuals"
                  ],
                  "duration": "dpv:FixedOccurrencesDuration",
                  "frequency": "dpv:SingularFrequency"
                },
                "dataExportTransitCountry": [
                  {
                    "@type": "DataExportCountry",
                    "countryCode": {
                      "@type": "ISO31661Alpha2StandardIdentifier",
                      "value": "US"
                    },
                    "commercialOrganizationName": "Globy Corporation",
                    "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                  }
                ]
              },
              {
                "@type": "DpvProcess",
                "processingOperation": [
                  "dpv:Profiling"
                ],
                "context": {
                  "@type": "DpvContext",
                  "processingContext": [
                    "dpv:AutomatedScoringOfIndividuals"
                  ],
                  "duration": "dpv:EndlessDuration",
                  "frequency": "dpv:SingularFrequency"
                },
                "dataExportTransitCountry": [
                  {
                    "@type": "DataExportCountry",
                    "countryCode": {
                      "@type": "ISO31661Alpha2StandardIdentifier",
                      "value": "US"
                    },
                    "commercialOrganizationName": "Globy Corporation",
                    "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                  }
                ],
                "dataExportStorageCountry": [
                  {
                    "@type": "DataExportCountry",
                    "countryCode": {
                      "@type": "ISO31661Alpha2StandardIdentifier",
                      "value": "US"
                    },
                    "commercialOrganizationName": "Globy Corporation",
                    "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                  }
                ]
              }
            ],
            "userConsentScreenshot": {
              "@type": "SimpleAttachment",
              "content": "JVBERi...JSVFT0Y=",
              "mimeType": "application/pdf"
            }
          }
        ]
      }
    ]
  },
  "channelPartner": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Retrieve_an_API_Product_Order_with_add_action_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### ApiProductOrder NGSI-LD key-values Example

Here is an example of a ApiProductOrder in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProductOrder:86387671-0997-461b-99c7-d624ffb0640c",
  "type": "ApiProductOrder",
  "tmfType": "ApiProductOrder",
  "tmfId": "86387671-0997-461b-99c7-d624ffb0640c",
  "state": "completed",
  "creationDate": "2025-02-02T12:00:00.00Z",
  "completionDate": "2025-02-02T12:01:00.00Z",
  "externalId": [
    {
      "@type": "ExternalIdentifier",
      "externalIdentifierType": "ApplicationOwnerCustomerOrder",
      "id": "order_2232342",
      "owner": "ChannelPartner"
    }
  ],
  "description": "Camara API order for an Application Owner",
  "productOrderItem": [
    {
      "@type": "ApiProductOrderItemAdd",
      "@baseType": "DCSProductOrderItem",
      "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductOrderItemAdd.schema.json",
      "id": "1",
      "state": "completed",
      "productOffering": {
        "@type": "ProductOfferingRef",
        "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
        "@referredType": "OpenGatewayProductOffering"
      },
      "product": {
        "@type": "ProductRef",
        "id": "8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
        "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProduct/8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
        "@referredType": "ApiProduct"
      },
      "productAction": {
        "@type": "ApiProductActionAddDeviceLocationVerification",
        "@baseType": "ApiProductAction",
        "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductActionAddDeviceLocationVerification_example.schema.json",
        "purpose": "dpv:FraudPreventionAndDetection",
        "bestAccuracy": 500,
        "targetApplication": {
          "@type": "ApplicationRef",
          "id": "f1cba17d-789a-4037-b3e3-2c96e887576c",
          "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/application/f1cba17d-789a-4037-b3e3-2c96e887576c",
          "@referredType": "Application"
        }
      },
      "externalIdentifier": {
        "@type": "ExternalIdentifier",
        "externalIdentifierType": "ApplicationOwnerProduct",
        "id": "device_location_1234",
        "owner": "ChannelPartner"
      },
      "approvedProductOfferingTermOrCondition": [
        {
          "@type": "ProductOfferingTermOrCondition",
          "productOfferingTermOrConditionSpecRef": {
            "@type": "ProductOfferingTermOrConditionSpecRef",
            "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
            "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
          },
          "productOfferingTermOrConditionApproval": {
            "approvalDate": "2023-10-20T00:00:00.000Z"
          },
          "applicationLegalBasisForInputData": "dpv:Consent",
          "process": [
            {
              "@type": "DpvProcess",
              "processingOperation": [
                "dpv:Assess"
              ],
              "context": {
                "@type": "DpvContext",
                "processingContext": [
                  "dpv:AutomatedDecisionMaking",
                  "dpv:AutomatedScoringOfIndividuals"
                ],
                "duration": "dpv:FixedOccurrencesDuration",
                "frequency": "dpv:SingularFrequency"
              },
              "dataExportTransitCountry": [
                {
                  "@type": "DataExportCountry",
                  "countryCode": {
                    "@type": "ISO31661Alpha2StandardIdentifier",
                    "value": "US"
                  },
                  "commercialOrganizationName": "Globy Corporation",
                  "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                }
              ]
            },
            {
              "@type": "DpvProcess",
              "processingOperation": [
                "dpv:Profiling"
              ],
              "context": {
                "@type": "DpvContext",
                "processingContext": [
                  "dpv:AutomatedScoringOfIndividuals"
                ],
                "duration": "dpv:EndlessDuration",
                "frequency": "dpv:SingularFrequency"
              },
              "dataExportTransitCountry": [
                {
                  "@type": "DataExportCountry",
                  "countryCode": {
                    "@type": "ISO31661Alpha2StandardIdentifier",
                    "value": "US"
                  },
                  "commercialOrganizationName": "Globy Corporation",
                  "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                }
              ],
              "dataExportStorageCountry": [
                {
                  "@type": "DataExportCountry",
                  "countryCode": {
                    "@type": "ISO31661Alpha2StandardIdentifier",
                    "value": "US"
                  },
                  "commercialOrganizationName": "Globy Corporation",
                  "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                }
              ]
            }
          ],
          "userConsentScreenshot": {
            "@type": "SimpleAttachment",
            "content": "JVBERi...JSVFT0Y=",
            "mimeType": "application/pdf"
          }
        }
      ]
    }
  ],
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_API_Product_Order_with_add_action_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApiProductOrder/context.jsonld"
  ]
}
```

</details>

#### ApiProductOrder NGSI-LD normalized Example

Here is an example of a ApiProductOrder in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ApiProductOrder:86387671-0997-461b-99c7-d624ffb0640c",
  "type": "ApiProductOrder",
  "tmfType": {
    "type": "Property",
    "value": "ApiProductOrder"
  },
  "tmfId": {
    "type": "Property",
    "value": "86387671-0997-461b-99c7-d624ffb0640c"
  },
  "state": {
    "type": "Property",
    "value": "completed"
  },
  "creationDate": {
    "type": "Property",
    "value": "2025-02-02T12:00:00.00Z"
  },
  "completionDate": {
    "type": "Property",
    "value": "2025-02-02T12:01:00.00Z"
  },
  "externalId": {
    "type": "Property",
    "value": [
      {
        "@type": "ExternalIdentifier",
        "externalIdentifierType": "ApplicationOwnerCustomerOrder",
        "id": "order_2232342",
        "owner": "ChannelPartner"
      }
    ]
  },
  "description": {
    "type": "Property",
    "value": "Camara API order for an Application Owner"
  },
  "productOrderItem": {
    "type": "Property",
    "value": [
      {
        "@type": "ApiProductOrderItemAdd",
        "@baseType": "DCSProductOrderItem",
        "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductOrderItemAdd.schema.json",
        "id": "1",
        "state": "completed",
        "productOffering": {
          "@type": "ProductOfferingRef",
          "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb",
          "@referredType": "OpenGatewayProductOffering"
        },
        "product": {
          "@type": "ProductRef",
          "id": "8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
          "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/apiProduct/8bb8bcdb-9fcf-4b4f-8b27-2dda848404fb",
          "@referredType": "ApiProduct"
        },
        "productAction": {
          "@type": "ApiProductActionAddDeviceLocationVerification",
          "@baseType": "ApiProductAction",
          "@schemaLocation": "https://mycsp.com/tmf-api/schema/Customer/ApiProductActionAddDeviceLocationVerification_example.schema.json",
          "purpose": "dpv:FraudPreventionAndDetection",
          "bestAccuracy": 500,
          "targetApplication": {
            "@type": "ApplicationRef",
            "id": "f1cba17d-789a-4037-b3e3-2c96e887576c",
            "href": "https://mycsp.com/tmf-api/openGatewayOperateAPIOnboardingAndOrdering/v5/application/f1cba17d-789a-4037-b3e3-2c96e887576c",
            "@referredType": "Application"
          }
        },
        "externalIdentifier": {
          "@type": "ExternalIdentifier",
          "externalIdentifierType": "ApplicationOwnerProduct",
          "id": "device_location_1234",
          "owner": "ChannelPartner"
        },
        "approvedProductOfferingTermOrCondition": [
          {
            "@type": "ProductOfferingTermOrCondition",
            "productOfferingTermOrConditionSpecRef": {
              "@type": "ProductOfferingTermOrConditionSpecRef",
              "id": "2d4ef4d3-08ce-441d-ac76-133b6dad0ccb_terms_1",
              "@referredType": "OpenGatewayProductOfferingTermOrConditionSpecification"
            },
            "productOfferingTermOrConditionApproval": {
              "approvalDate": "2023-10-20T00:00:00.000Z"
            },
            "applicationLegalBasisForInputData": "dpv:Consent",
            "process": [
              {
                "@type": "DpvProcess",
                "processingOperation": [
                  "dpv:Assess"
                ],
                "context": {
                  "@type": "DpvContext",
                  "processingContext": [
                    "dpv:AutomatedDecisionMaking",
                    "dpv:AutomatedScoringOfIndividuals"
                  ],
                  "duration": "dpv:FixedOccurrencesDuration",
                  "frequency": "dpv:SingularFrequency"
                },
                "dataExportTransitCountry": [
                  {
                    "@type": "DataExportCountry",
                    "countryCode": {
                      "@type": "ISO31661Alpha2StandardIdentifier",
                      "value": "US"
                    },
                    "commercialOrganizationName": "Globy Corporation",
                    "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                  }
                ]
              },
              {
                "@type": "DpvProcess",
                "processingOperation": [
                  "dpv:Profiling"
                ],
                "context": {
                  "@type": "DpvContext",
                  "processingContext": [
                    "dpv:AutomatedScoringOfIndividuals"
                  ],
                  "duration": "dpv:EndlessDuration",
                  "frequency": "dpv:SingularFrequency"
                },
                "dataExportTransitCountry": [
                  {
                    "@type": "DataExportCountry",
                    "countryCode": {
                      "@type": "ISO31661Alpha2StandardIdentifier",
                      "value": "US"
                    },
                    "commercialOrganizationName": "Globy Corporation",
                    "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                  }
                ],
                "dataExportStorageCountry": [
                  {
                    "@type": "DataExportCountry",
                    "countryCode": {
                      "@type": "ISO31661Alpha2StandardIdentifier",
                      "value": "US"
                    },
                    "commercialOrganizationName": "Globy Corporation",
                    "dataPrivacyFrameworkURL": "https://www.dataprivacyframework.gov/participant/abcde"
                  }
                ]
              }
            ],
            "userConsentScreenshot": {
              "@type": "SimpleAttachment",
              "content": "JVBERi...JSVFT0Y=",
              "mimeType": "application/pdf"
            }
          }
        ]
      }
    ]
  },
  "channelPartner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Retrieve_an_API_Product_Order_with_add_action_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ApiProductOrder/context.jsonld"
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
