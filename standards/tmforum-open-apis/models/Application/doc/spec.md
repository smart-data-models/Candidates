<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Application
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Application is a logical resource that can consume API products. It's a specialization of a LogicalResource in the Open Gateway context. (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component Application; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Application:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Application'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Application' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Application:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: free-text description of the resource. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/description](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/description)
- `name[string]`: the name of the resource. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/name](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/name)
- `operationalState[string]`: ResourceOperationalStateType enumerations; values defined by ITU X.731: 'disable': The resource is totally inoperable and unable to provide service to the user(s); 'enable': The resource is partially or fully operable and available for use. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/operationalState](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/operationalState)
- `resourceVersion[string]`: A field that identifies the specific version of an instance of a resource. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/resourceVersion](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/resourceVersion)
- `externalIdentifier[array]`: An identification of this resource that is owned by or originates in a software system different from the current system. The structure identifies the system itself, the nature of the resource within the system and the unique ID of the resource within the system. It is anticipated that multiple external IDs can be held for a single resource, e.g. if the resource passed through multiple systems on the way to the current system. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/externalIdentifier](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/externalIdentifier)
- `commercialName[string]`: Exact name of the Application as marketed (and known by the end-user). Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/commercialName](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/commercialName)
- `logoUrl[string]`: Url to retrieve the Application official logo. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/logoUrl](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/logoUrl)
- `privacyPolicyURL[string]`: Url to Application privacy policy, if applicable. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/privacyPolicyURL](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/privacyPolicyURL)
- `redirectUrl[array]`: After a user successfully authorizes an application, the authorization server will redirect the user back to the application. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/redirectUrl](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/redirectUrl)
- `jwksUri[string]`: Uri pointing to a JSON Web Key (JWK) : data structure that represents a cryptographic key. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/jwksUri](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/jwksUri)
- `category[string]`: Valid values for the category of the Application. Please refer to main Application stores in order to retrieve a more precise definition of the categories. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/category](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/category)
- `approvalStatus[string]`: Valid values for an ApprovalStatus in the context of an approval process. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/approvalStatus](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/approvalStatus)
- `approvalStatusReason[string]`: The reason why the approval state changed. DEPRECATED in the PATCH (bug to be fixed on next major version). Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/approvalStatusReason](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/approvalStatusReason)
- `applicationOwner[uri]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/applicationOwner](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/applicationOwner)
- `privacyRightsRequestContact[array]`: Contact information for the exercise of data protection rights to which the End Users can address. Must be only EmailContactMedium or WebFormContactMedium for this context. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/privacyRightsRequestContact](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/privacyRightsRequestContact)
- `channelPartner[uri]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/channelPartner](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/channelPartner)
- `digitalIdentity[*]`: ApiDigitalIdentity is a class that allow to describe a digital identity for an individual or a resource or a specific party role. One of these three MUST be provided. If an individual is provided, this identity will be for all her/his partyRole. To avoid confusion it is recommended in this case to not provide partyRoleIdentified. DEPRECATED in the POST and PATCH, this attribute can't be valued by the API consumer in this context. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/digitalIdentity](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/digitalIdentity)
- `apiConsumerRole[array]`: Each GSMA Service-API plays a role, and has specific permissions for use. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/apiConsumerRole](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/apiConsumerRole)
- `creationDate[date-time]`: Date and time when the Application was created. Model: [https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/creationDate](https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/creationDate)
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
Application:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Application:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Application
      description: NGSI-LD Entity type. It must be equal to 'Application'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Application'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Application:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: free-text description of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/description
    name:
      type: string
      description: the name of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/name
    operationalState:
      enum:
      - enable
      - disable
      type: string
      description: 'ResourceOperationalStateType enumerations; values defined by ITU X.731: ''disable'': The resource is totally inoperable and unable to provide service to the user(s); ''enable'': The resource is partially or fully operable and available for use.'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/operationalState
    resourceVersion:
      type: string
      description: A field that identifies the specific version of an instance of a resource.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/resourceVersion
    externalIdentifier:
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
      description: An identification of this resource that is owned by or originates in a software system different from the current system. The structure identifies the system itself, the nature of the resource within the system and the unique ID of the resource within the system. It is anticipated that multiple external IDs can be held for a single resource, e.g. if the resource passed through multiple systems on the way to the current system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/LogicalResource/properties/externalIdentifier
    commercialName:
      type: string
      description: Exact name of the Application as marketed (and known by the end-user).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/commercialName
    logoUrl:
      type: string
      description: Url to retrieve the Application official logo.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/logoUrl
    privacyPolicyURL:
      type: string
      description: Url to Application privacy policy, if applicable.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/privacyPolicyURL
    redirectUrl:
      type: array
      items:
        type: string
      description: After a user successfully authorizes an application, the authorization server will redirect the user back to the application.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/redirectUrl
    jwksUri:
      type: string
      description: 'Uri pointing to a JSON Web Key (JWK) : data structure that represents a cryptographic key'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/jwksUri
    category:
      enum:
      - agriculture
      - artAndDesign
      - autoAndVehicle
      - beauty
      - booksAndReference
      - business
      - construction
      - defense
      - developerTools
      - education
      - engineering
      - eventsAndEntertainment
      - finance
      - foodAndDrink
      - games
      - healthAndFitness
      - healthcare
      - information
      - kids
      - librariesAndDemo
      - lifestyle
      - manufacturing
      - mapsAndNavigation
      - media
      - medical
      - mining
      - musicAndAudio
      - newsAndMagazines
      - organizations
      - other
      - photoAndVideo
      - productivity
      - publicService
      - realEstate
      - shopping
      - socialNetworkingAndCommunications
      - sports
      - tourism
      - utilities
      - trading
      - transportation
      - travelAndLocal
      - water
      - weather
      type: string
      description: Valid values for the category of the Application. Please refer to main Application stores in order to retrieve a more precise definition of the categories.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/category
    approvalStatus:
      enum:
      - pendingApproval
      - approved
      - rejected
      type: string
      description: Valid values for an ApprovalStatus in the context of an approval process.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/approvalStatus
    approvalStatusReason:
      type: string
      description: The reason why the approval state changed. DEPRECATED in the PATCH (bug to be fixed on next major version).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/approvalStatusReason
    applicationOwner:
      type: string
      format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/applicationOwner
    privacyRightsRequestContact:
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
      description: Contact information for the exercise of data protection rights to which the End Users can address. Must be only EmailContactMedium or WebFormContactMedium for this context.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/privacyRightsRequestContact
    channelPartner:
      type: string
      format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is a PartyRoleRef object; here the NGSI-LD id of the referenced PartyRole entity (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/channelPartner
    digitalIdentity:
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
      - clientId:
          type: string
          description: 'OAuth2 Client ID: A public identifier for apps. Even though it is public, it is best that it is not guessable by third parties, so many implementations use something like a 32-character hex string. DEPRECATED in the POST and the PATCH, this attribute can''t be valued by the API consumer in this context.'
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
        status:
          type: string
          description: Used to indicate the current lifecycle status of this digital identity (unknown, active, suspended, archived).
        credential:
          type: array
          description: A list of credential/authentification method that are used for this digital identity.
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
            - clientSecret:
                type: string
                description: Secret that permits the Application to authenticate with OAuth2 method.
              state:
                type: string
                description: Used to indicate the current lifecycle state of this credential (like active, inactive, expired).
              validFor:
                type: object
                description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                properties:
                  startDateTime: {}
                  endDateTime: {}
      description: ApiDigitalIdentity is a class that allow to describe a digital identity for an individual or a resource or a specific party role. One of these three MUST be provided. If an individual is provided, this identity will be for all her/his partyRole. To avoid confusion it is recommended in this case to not provide partyRoleIdentified. DEPRECATED in the POST and PATCH, this attribute can't be valued by the API consumer in this context.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/digitalIdentity
    apiConsumerRole:
      type: array
      items:
        type: object
        description: A logical Resource Role is a role given to a logical resource in a given context.
        properties:
          grantedPermissionSet:
            description: The PermissionSet is a set of Permissions granted to a user (party, party role, resource or resource role). The set may be granted explicitly by an authorized user or may be acquired implicitly due to the role that the user is playing.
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
              - creationDate:
                  type: string
                  format: date-time
                  description: Date when the PermissionSet was created and assigned to a user
                description:
                  type: string
                  description: Text describing the permission set
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties:
                    startDateTime: {}
                    endDateTime: {}
                permission:
                  allOf:
                  - $ref: '#/$defs/Extensible'
                  - type: object
                    description: An ApiConsumerPermission allows an Application to consume an API.
                    properties:
                      managedAssetGroup:
                        $ref: '#/$defs/ApiListAssetGroup'
      description: Each GSMA Service-API plays a role, and has specific permissions for use
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/apiConsumerRole
    creationDate:
      type: string
      format: date-time
      description: Date and time when the Application was created
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF931_OpenGatewayOnboardingAndOrderingComponentSuite/blob/v5.2.1/TMF931-Open_Gateway_Operate_API_Onboarding_and_Ordering-v5.2.1.oas.yaml#/components/schemas/Application/properties/creationDate
  type: object
  description: Application is a logical resource that can consume API products. It's a specialization of a LogicalResource in the Open Gateway context. (TM Forum TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1, OpenAPI component Application; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Application/schema.json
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

#### Application NGSI-v2 key-values Example

Here is an example of a Application in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Application:f1cba17d-789a-4037-b3e3-2c96e887576c",
  "type": "Application",
  "tmfType": "Application",
  "tmfBaseType": "LogicalResource",
  "tmfId": "f1cba17d-789a-4037-b3e3-2c96e887576c",
  "name": "Evolve Quest",
  "creationDate": "2024-12-02T14:00:00.00Z",
  "commercialName": "Evolve Quest",
  "logoUrl": "https://channelpartner.com/opengateway/application/evolvequest/logo.jpg",
  "privacyPolicyURL": "https://channelpartner.com/opengateway/application/evolvequest/privacyPolicy.html",
  "description": "Evolve Quest mobile application",
  "redirectUrl": [
    "https://channelpartner.com/opengateway/application/evolvequest/redirect"
  ],
  "jwksUri": "https://channelpartner.com/opengateway/application/evolvequest/jwk",
  "category": "games",
  "operationalState": "enable",
  "approvalStatus": "approved",
  "digitalIdentity": {
    "@type": "ApiDigitalIdentity",
    "clientId": "evolve_quest_channelPartner15",
    "validFor": {
      "startDateTime": "2024-12-02T14:01:00.00Z"
    }
  },
  "applicationOwner": "urn:ngsi-ld:PartyRole:e05b75dc-f843-40d9-8d16-112275a28385",
  "privacyRightsRequestContact": [
    {
      "@type": "WebFormContactMedium",
      "@baseType": "ContactMedium",
      "id": "1",
      "preferred": false,
      "url": "https://contact.evolvequest.com"
    },
    {
      "@type": "EmailContactMedium",
      "@baseType": "ContactMedium",
      "id": "2",
      "preferred": true,
      "emailAddress": "contact@example.com"
    }
  ],
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_Application_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Application NGSI-v2 normalized Example

Here is an example of a Application in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Application:f1cba17d-789a-4037-b3e3-2c96e887576c",
  "type": "Application",
  "tmfType": {
    "type": "Text",
    "value": "Application"
  },
  "tmfBaseType": {
    "type": "Text",
    "value": "LogicalResource"
  },
  "tmfId": {
    "type": "Text",
    "value": "f1cba17d-789a-4037-b3e3-2c96e887576c"
  },
  "name": {
    "type": "Text",
    "value": "Evolve Quest"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2024-12-02T14:00:00.00Z"
  },
  "commercialName": {
    "type": "Text",
    "value": "Evolve Quest"
  },
  "logoUrl": {
    "type": "URL",
    "value": "https://channelpartner.com/opengateway/application/evolvequest/logo.jpg"
  },
  "privacyPolicyURL": {
    "type": "URL",
    "value": "https://channelpartner.com/opengateway/application/evolvequest/privacyPolicy.html"
  },
  "description": {
    "type": "Text",
    "value": "Evolve Quest mobile application"
  },
  "redirectUrl": {
    "type": "URL",
    "value": [
      "https://channelpartner.com/opengateway/application/evolvequest/redirect"
    ]
  },
  "jwksUri": {
    "type": "URL",
    "value": "https://channelpartner.com/opengateway/application/evolvequest/jwk"
  },
  "category": {
    "type": "Text",
    "value": "games"
  },
  "operationalState": {
    "type": "Text",
    "value": "enable"
  },
  "approvalStatus": {
    "type": "Text",
    "value": "approved"
  },
  "digitalIdentity": {
    "type": "StructuredValue",
    "value": {
      "@type": "ApiDigitalIdentity",
      "clientId": "evolve_quest_channelPartner15",
      "validFor": {
        "startDateTime": "2024-12-02T14:01:00.00Z"
      }
    }
  },
  "applicationOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRole:e05b75dc-f843-40d9-8d16-112275a28385"
  },
  "privacyRightsRequestContact": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "WebFormContactMedium",
        "@baseType": "ContactMedium",
        "id": "1",
        "preferred": false,
        "url": "https://contact.evolvequest.com"
      },
      {
        "@type": "EmailContactMedium",
        "@baseType": "ContactMedium",
        "id": "2",
        "preferred": true,
        "emailAddress": "contact@example.com"
      }
    ]
  },
  "channelPartner": {
    "type": "URL",
    "value": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Retrieve_an_Application_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Application NGSI-LD key-values Example

Here is an example of a Application in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Application:f1cba17d-789a-4037-b3e3-2c96e887576c",
  "type": "Application",
  "tmfType": "Application",
  "tmfBaseType": "LogicalResource",
  "tmfId": "f1cba17d-789a-4037-b3e3-2c96e887576c",
  "name": "Evolve Quest",
  "creationDate": "2024-12-02T14:00:00.00Z",
  "commercialName": "Evolve Quest",
  "logoUrl": "https://channelpartner.com/opengateway/application/evolvequest/logo.jpg",
  "privacyPolicyURL": "https://channelpartner.com/opengateway/application/evolvequest/privacyPolicy.html",
  "description": "Evolve Quest mobile application",
  "redirectUrl": [
    "https://channelpartner.com/opengateway/application/evolvequest/redirect"
  ],
  "jwksUri": "https://channelpartner.com/opengateway/application/evolvequest/jwk",
  "category": "games",
  "operationalState": "enable",
  "approvalStatus": "approved",
  "digitalIdentity": {
    "@type": "ApiDigitalIdentity",
    "clientId": "evolve_quest_channelPartner15",
    "validFor": {
      "startDateTime": "2024-12-02T14:01:00.00Z"
    }
  },
  "applicationOwner": "urn:ngsi-ld:PartyRole:e05b75dc-f843-40d9-8d16-112275a28385",
  "privacyRightsRequestContact": [
    {
      "@type": "WebFormContactMedium",
      "@baseType": "ContactMedium",
      "id": "1",
      "preferred": false,
      "url": "https://contact.evolvequest.com"
    },
    {
      "@type": "EmailContactMedium",
      "@baseType": "ContactMedium",
      "id": "2",
      "preferred": true,
      "emailAddress": "contact@example.com"
    }
  ],
  "channelPartner": "urn:ngsi-ld:PartyRole:15",
  "source": "Adapted from the example payload 'Retrieve_an_Application_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Application/context.jsonld"
  ]
}
```

</details>

#### Application NGSI-LD normalized Example

Here is an example of a Application in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Application:f1cba17d-789a-4037-b3e3-2c96e887576c",
  "type": "Application",
  "tmfType": {
    "type": "Property",
    "value": "Application"
  },
  "tmfBaseType": {
    "type": "Property",
    "value": "LogicalResource"
  },
  "tmfId": {
    "type": "Property",
    "value": "f1cba17d-789a-4037-b3e3-2c96e887576c"
  },
  "name": {
    "type": "Property",
    "value": "Evolve Quest"
  },
  "creationDate": {
    "type": "Property",
    "value": "2024-12-02T14:00:00.00Z"
  },
  "commercialName": {
    "type": "Property",
    "value": "Evolve Quest"
  },
  "logoUrl": {
    "type": "Property",
    "value": "https://channelpartner.com/opengateway/application/evolvequest/logo.jpg"
  },
  "privacyPolicyURL": {
    "type": "Property",
    "value": "https://channelpartner.com/opengateway/application/evolvequest/privacyPolicy.html"
  },
  "description": {
    "type": "Property",
    "value": "Evolve Quest mobile application"
  },
  "redirectUrl": {
    "type": "Property",
    "value": [
      "https://channelpartner.com/opengateway/application/evolvequest/redirect"
    ]
  },
  "jwksUri": {
    "type": "Property",
    "value": "https://channelpartner.com/opengateway/application/evolvequest/jwk"
  },
  "category": {
    "type": "Property",
    "value": "games"
  },
  "operationalState": {
    "type": "Property",
    "value": "enable"
  },
  "approvalStatus": {
    "type": "Property",
    "value": "approved"
  },
  "digitalIdentity": {
    "type": "Property",
    "value": {
      "@type": "ApiDigitalIdentity",
      "clientId": "evolve_quest_channelPartner15",
      "validFor": {
        "startDateTime": "2024-12-02T14:01:00.00Z"
      }
    }
  },
  "applicationOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRole:e05b75dc-f843-40d9-8d16-112275a28385"
  },
  "privacyRightsRequestContact": {
    "type": "Property",
    "value": [
      {
        "@type": "WebFormContactMedium",
        "@baseType": "ContactMedium",
        "id": "1",
        "preferred": false,
        "url": "https://contact.evolvequest.com"
      },
      {
        "@type": "EmailContactMedium",
        "@baseType": "ContactMedium",
        "id": "2",
        "preferred": true,
        "emailAddress": "contact@example.com"
      }
    ]
  },
  "channelPartner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PartyRole:15"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Retrieve_an_Application_from_its_identifier_response' of the TMF931 Open Gateway Operate API Onboarding and Ordering 5.2.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Application/context.jsonld"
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
