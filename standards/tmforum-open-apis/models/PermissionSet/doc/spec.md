<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PermissionSet
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The PermissionSet is a set of Permissions granted to a user (party, party role or resource). The set may be granted explicitly by an authorized user or may be acquired implicitly due to the role that the user is playing. (TM Forum TMF672 User Role Permission Management API 5.1.0, OpenAPI component PermissionSet; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PermissionSet:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PermissionSet'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PermissionSet' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PermissionSet:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `creationDate[date-time]`: Date when the PermissionSet was created and assigned to a user. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/creationDate](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/creationDate)
- `description[string]`: Text describing the permission set. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/description](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/description)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/validFor](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `user[*]`: A RelatedSecurityPrincipal defines a SecurityPrincipal reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/user](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/user)
- `granter[*]`: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/granter](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/granter)
- `permissionSetSpecification[uri]`: A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role. In TMF this is a PermissionSpecificationSetRef object; here the NGSI-LD id of the referenced PermissionSpecificationSet entity (urn:ngsi-ld:PermissionSpecificationSet:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/permissionSetSpecification](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/permissionSetSpecification)
- `permission[array]`: The list of permissions in this set. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/permission](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/permission)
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
PermissionSet:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PermissionSet:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PermissionSet
      description: NGSI-LD Entity type. It must be equal to 'PermissionSet'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PermissionSet'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PermissionSet:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id
    creationDate:
      type: string
      format: date-time
      description: Date when the PermissionSet was created and assigned to a user
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/creationDate
    description:
      type: string
      description: Text describing the permission set
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/description
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/validFor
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
    user:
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
          type: string
          description: Role played by the related security principal in the context of the specific entity it is linked to.
        securityPrincipal:
          type: object
          description: A reference to a security principal.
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
          - type: object
            description: Resource reference, for when Resource is used by other entities.
            allOf:
            - $ref: '#/$defs/EntityRef'
          - type: object
            allOf:
            - $ref: '#/$defs/EntityRef'
      description: A RelatedSecurityPrincipal defines a SecurityPrincipal reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/user
    granter:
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
      description: RelatedParty reference. A related party defines party or party role or its reference, linked to a specific entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/granter
    permissionSetSpecification:
      type: string
      format: uri
      description: A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role. In TMF this is a PermissionSpecificationSetRef object; here the NGSI-LD id of the referenced PermissionSpecificationSet entity (urn:ngsi-ld:PermissionSpecificationSet:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/permissionSetSpecification
    permission:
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
        - managedAssetGroup:
            type: object
            description: Defines a group of assets (entities) to which access can be controlled. Specific subclasses allow definition in various ways (list of entities, queries, ownership by customer, etc.). AssetGroup is not a managed entity, its concrete subclasses are always included by value in their containing entities.
            allOf:
            - type: object
              description: Base Extensible schema for use in TMForum Open-APIs - When used for in a schema it means that the Entity described by the schema MUST be extended with the @type
              properties:
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
              required:
              - '@type'
          permissionSpecificationSet:
            type: object
            description: A PermissionSpecificationSet defines a set of permissions that can be attached to a party role specification. The resulting permissions will then apply to all users that adopt this party role.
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
          permissionSpecification:
            type: object
            description: Related Entity reference. A related PermissionSpecification defines a PermissionSpecification described by reference or by value linked to a specific entity. The polymorphic attributes @type, @schemaLocation & @referredType are related to the PermissionSpecification entity and not the PermissionSpecificationRefOrValue class itself
            anyOf:
            - type: object
              description: A PermissionSpecificationRef defines a permissible action (e.g. read, write) on some function, where a function can be an entity class name or some specific functionality.
              allOf:
              - $ref: '#/$defs/EntityRef'
            - allOf:
              - $ref: '#/$defs/Entity'
              - name:
                  type: string
                  description: A descriptive name of the permission specification, should summarize to a human user what the purpose is of this permission
                  examples:
                  - Product Offering Editing
                description:
                  type: string
                  description: A fuller description of the permission specification, should describe to a human user what the purpose is of this permission
                  examples:
                  - User with this permission set can create and edit Product Offerings
                function:
                  type: string
                  description: The function to which the action applies, could be an entity class name, in which case the action defines permission to read or modify these entities. E.g. Read ProductOffering. Alternatively, the function is an agreed string that reflects a specific functionality to which access is controlled, such as giving an ad-hoc price reduction in a product order.
                action:
                  type: string
                  description: Level of access granted as part of the permission, such as read or write.
                specificationCharacteristic:
                  type: array
                  items: {}
                  description: List of characteristics that are relevant for evaluating the permission. For example, if the permission relates to granting an ad-hoc order price reduction, a characteristic might be defined for the maximum allowed reduction.
          characteristic:
            type: array
            description: List of characteristics that apply to this permission, according to the corresponding specification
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
                  description: Unique identifier of the characteristic
                name:
                  type: string
                  description: Name of the characteristic
                valueType:
                  type: string
                  description: Data type of the value of the characteristic
                characteristicRelationship:
                  type: array
                  description: Collection of characteristic relationships
                  items: {}
            examples:
            - name: reductionPercentage
              value: 10
      description: The list of permissions in this set
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSet/properties/permission
  type: object
  description: The PermissionSet is a set of Permissions granted to a user (party, party role or resource). The set may be granted explicitly by an authorized user or may be acquired implicitly due to the role that the user is playing. (TM Forum TMF672 User Role Permission Management API 5.1.0, OpenAPI component PermissionSet; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSet/schema.json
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

#### PermissionSet NGSI-v2 key-values Example

Here is an example of a PermissionSet in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSet:Prms-jnzgh456",
  "type": "PermissionSet",
  "tmfType": "PermissionSet",
  "tmfId": "Prms-jnzgh456",
  "creationDate": "2019-10-01T00:00:00.000Z",
  "description": "superProfile Granted for user",
  "validFor": {
    "startDateTime": "2019-10-01T00:00:00.000Z",
    "endDateTime": "2019-10-31T23:59:59.000Z"
  },
  "granter": {
    "role": "customer advisor",
    "@type": "RelatedPartyRefOrPartyRoleRef",
    "partyOrPartyRole": {
      "href": "https://serverRoot/partyManagement/v5/party/cclt-456745",
      "id": "cclt-456745",
      "@type": "PartyRef",
      "@referredType": "Individual"
    }
  },
  "user": {
    "role": "client",
    "@type": "RelatedSecurityPrincipal",
    "securityPrincipal": {
      "id": "cust-745712-A",
      "href": "https://serverRoot/partyManagement/v5/party/cust-745712-A",
      "@type": "PartyRef",
      "@referredType": "Individual"
    }
  },
  "permission": [
    {
      "@type": "Permission",
      "permissionSpecification": {
        "@type": "PermissionSpecification",
        "href": "https://serverRoot/rolesAndPermissionsManagement/v5/permissionSpecification/ps-31d5b770",
        "id": "ps-31d5b770",
        "name": "ProductOrder:update",
        "function": "ProductOrder",
        "action": "update"
      },
      "managedAssetGroup": {
        "@type": "FilterAssetGroup",
        "@baseType": "AssetGroup",
        "entityType": "ProductOrder",
        "filter": "relatedParty.id=\"cid3366116688\"&relatedParty.@referredType=\"Customer\""
      }
    }
  ],
  "source": "Adapted from the example payload 'permissionSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PermissionSet NGSI-v2 normalized Example

Here is an example of a PermissionSet in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSet:Prms-jnzgh456",
  "type": "PermissionSet",
  "tmfType": {
    "type": "Text",
    "value": "PermissionSet"
  },
  "tmfId": {
    "type": "Text",
    "value": "Prms-jnzgh456"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2019-10-01T00:00:00.000Z"
  },
  "description": {
    "type": "Text",
    "value": "superProfile Granted for user"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2019-10-01T00:00:00.000Z",
      "endDateTime": "2019-10-31T23:59:59.000Z"
    }
  },
  "granter": {
    "type": "StructuredValue",
    "value": {
      "role": "customer advisor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "href": "https://serverRoot/partyManagement/v5/party/cclt-456745",
        "id": "cclt-456745",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  },
  "user": {
    "type": "StructuredValue",
    "value": {
      "role": "client",
      "@type": "RelatedSecurityPrincipal",
      "securityPrincipal": {
        "id": "cust-745712-A",
        "href": "https://serverRoot/partyManagement/v5/party/cust-745712-A",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  },
  "permission": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "Permission",
        "permissionSpecification": {
          "@type": "PermissionSpecification",
          "href": "https://serverRoot/rolesAndPermissionsManagement/v5/permissionSpecification/ps-31d5b770",
          "id": "ps-31d5b770",
          "name": "ProductOrder:update",
          "function": "ProductOrder",
          "action": "update"
        },
        "managedAssetGroup": {
          "@type": "FilterAssetGroup",
          "@baseType": "AssetGroup",
          "entityType": "ProductOrder",
          "filter": "relatedParty.id=\"cid3366116688\"&relatedParty.@referredType=\"Customer\""
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'permissionSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PermissionSet NGSI-LD key-values Example

Here is an example of a PermissionSet in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSet:Prms-jnzgh456",
  "type": "PermissionSet",
  "tmfType": "PermissionSet",
  "tmfId": "Prms-jnzgh456",
  "creationDate": "2019-10-01T00:00:00.000Z",
  "description": "superProfile Granted for user",
  "validFor": {
    "startDateTime": "2019-10-01T00:00:00.000Z",
    "endDateTime": "2019-10-31T23:59:59.000Z"
  },
  "granter": {
    "role": "customer advisor",
    "@type": "RelatedPartyRefOrPartyRoleRef",
    "partyOrPartyRole": {
      "href": "https://serverRoot/partyManagement/v5/party/cclt-456745",
      "id": "cclt-456745",
      "@type": "PartyRef",
      "@referredType": "Individual"
    }
  },
  "user": {
    "role": "client",
    "@type": "RelatedSecurityPrincipal",
    "securityPrincipal": {
      "id": "cust-745712-A",
      "href": "https://serverRoot/partyManagement/v5/party/cust-745712-A",
      "@type": "PartyRef",
      "@referredType": "Individual"
    }
  },
  "permission": [
    {
      "@type": "Permission",
      "permissionSpecification": {
        "@type": "PermissionSpecification",
        "href": "https://serverRoot/rolesAndPermissionsManagement/v5/permissionSpecification/ps-31d5b770",
        "id": "ps-31d5b770",
        "name": "ProductOrder:update",
        "function": "ProductOrder",
        "action": "update"
      },
      "managedAssetGroup": {
        "@type": "FilterAssetGroup",
        "@baseType": "AssetGroup",
        "entityType": "ProductOrder",
        "filter": "relatedParty.id=\"cid3366116688\"&relatedParty.@referredType=\"Customer\""
      }
    }
  ],
  "source": "Adapted from the example payload 'permissionSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSet/context.jsonld"
  ]
}
```

</details>

#### PermissionSet NGSI-LD normalized Example

Here is an example of a PermissionSet in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSet:Prms-jnzgh456",
  "type": "PermissionSet",
  "tmfType": {
    "type": "Property",
    "value": "PermissionSet"
  },
  "tmfId": {
    "type": "Property",
    "value": "Prms-jnzgh456"
  },
  "creationDate": {
    "type": "Property",
    "value": "2019-10-01T00:00:00.000Z"
  },
  "description": {
    "type": "Property",
    "value": "superProfile Granted for user"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2019-10-01T00:00:00.000Z",
      "endDateTime": "2019-10-31T23:59:59.000Z"
    }
  },
  "granter": {
    "type": "Property",
    "value": {
      "role": "customer advisor",
      "@type": "RelatedPartyRefOrPartyRoleRef",
      "partyOrPartyRole": {
        "href": "https://serverRoot/partyManagement/v5/party/cclt-456745",
        "id": "cclt-456745",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  },
  "user": {
    "type": "Property",
    "value": {
      "role": "client",
      "@type": "RelatedSecurityPrincipal",
      "securityPrincipal": {
        "id": "cust-745712-A",
        "href": "https://serverRoot/partyManagement/v5/party/cust-745712-A",
        "@type": "PartyRef",
        "@referredType": "Individual"
      }
    }
  },
  "permission": {
    "type": "Property",
    "value": [
      {
        "@type": "Permission",
        "permissionSpecification": {
          "@type": "PermissionSpecification",
          "href": "https://serverRoot/rolesAndPermissionsManagement/v5/permissionSpecification/ps-31d5b770",
          "id": "ps-31d5b770",
          "name": "ProductOrder:update",
          "function": "ProductOrder",
          "action": "update"
        },
        "managedAssetGroup": {
          "@type": "FilterAssetGroup",
          "@baseType": "AssetGroup",
          "entityType": "ProductOrder",
          "filter": "relatedParty.id=\"cid3366116688\"&relatedParty.@referredType=\"Customer\""
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'permissionSet_POST_201_1_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSet/context.jsonld"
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
