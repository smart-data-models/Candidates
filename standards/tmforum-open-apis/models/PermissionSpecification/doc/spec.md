<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PermissionSpecification
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A PermissionSpecification defines a permissible action (e.g. read, write) on some function, where a function can be an entity class name or some specific functionality. (TM Forum TMF672 User Role Permission Management API 5.1.0, OpenAPI component PermissionSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:PermissionSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PermissionSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'PermissionSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PermissionSpecification:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A descriptive name of the permission specification, should summarize to a human user what the purpose is of this permission. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/name](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/name)
- `description[string]`: A fuller description of the permission specification, should describe to a human user what the purpose is of this permission. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/description](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/description)
- `function[string]`: The function to which the action applies, could be an entity class name, in which case the action defines permission to read or modify these entities. E.g. Read ProductOffering. Alternatively, the function is an agreed string that reflects a specific functionality to which access is controlled, such as giving an ad-hoc price reduction in a product order. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/function](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/function)
- `action[string]`: Level of access granted as part of the permission, such as read or write. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/action](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/action)
- `specificationCharacteristic[array]`: List of characteristics that are relevant for evaluating the permission. For example, if the permission relates to granting an ad-hoc order price reduction, a characteristic might be defined for the maximum allowed reduction. Model: [https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/specificationCharacteristic](https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/specificationCharacteristic)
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
PermissionSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:PermissionSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - PermissionSpecification
      description: NGSI-LD Entity type. It must be equal to 'PermissionSpecification'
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
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''PermissionSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:PermissionSpecification:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      examples:
      - Product Offering Editing
      description: A descriptive name of the permission specification, should summarize to a human user what the purpose is of this permission
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/name
    description:
      type: string
      examples:
      - User with this permission set can create and edit Product Offerings
      description: A fuller description of the permission specification, should describe to a human user what the purpose is of this permission
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/description
    function:
      type: string
      description: The function to which the action applies, could be an entity class name, in which case the action defines permission to read or modify these entities. E.g. Read ProductOffering. Alternatively, the function is an agreed string that reflects a specific functionality to which access is controlled, such as giving an ad-hoc price reduction in a product order.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/function
    action:
      type: string
      description: Level of access granted as part of the permission, such as read or write.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/action
    specificationCharacteristic:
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
            description: Unique ID for the characteristic
          name:
            type: string
            description: A word, term, or phrase by which this characteristic specification is known and distinguished from other characteristic specifications.
          valueType:
            type: string
            description: A kind of value that the characteristic can take on, such as numeric, text and so forth
          description:
            type: string
            description: A narrative that explains the CharacteristicSpecification.
          configurable:
            type: boolean
            description: If true, the Boolean indicates that the target Characteristic is configurable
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
          minCardinality:
            type: integer
            description: The minimum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where zero is the value for the minCardinality.
          maxCardinality:
            type: integer
            description: The maximum number of instances a CharacteristicValue can take on. For example, zero to five phone numbers in a group calling plan, where five is the value for the maxCardinality.
          isUnique:
            type: boolean
            description: Specifies if the value of this characteristic is unique across all entities instantiated from the specification that uses this characteristic. For example, consider a ProductSpecification for a set-top box, with a CharacteristicSpecification cardID. Each set-top box must have a different value for cardID, so this isUnique attribute would be set to true for the characteristic.
          regex:
            type: string
            description: A rule or principle represented in regular expression used to derive the value of a characteristic value.
          extensible:
            type: boolean
            description: An indicator that specifies that the values for the characteristic can be extended by adding new values when instantiating a characteristic for a resource.
          '@valueSchemaLocation':
            type: string
            description: This (optional) field provides a link to the schema describing the value type.
          charSpecRelationship:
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
              - relationshipType:
                  type: string
                  description: Type of relationship such as aggregation, migration, substitution, dependency, exclusivity
                name:
                  type: string
                  description: Name of the target characteristic within the specification
                characteristicSpecificationId:
                  type: string
                  description: Unique identifier of the characteristic within the specification
                parentSpecificationHref:
                  type: string
                  format: uri
                  description: Hyperlink reference to the parent specification containing the target characteristic
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                parentSpecificationId:
                  type: string
                  description: Unique identifier of the parent specification containing the target characteristic
            description: An aggregation, migration, substitution, dependency or exclusivity relationship between/among Specification Characteristics.
          characteristicValueSpecification:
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
              - valueType:
                  type: string
                  description: A kind of value that the characteristic value can take on, such as numeric, text and so forth
                isDefault:
                  type: boolean
                  description: If true, the Boolean Indicates if the value is the default value for a characteristic
                unitOfMeasure:
                  type: string
                  description: A length, surface, volume, dry measure, liquid measure, money, weight, time, and the like. In general, a determinate quantity or magnitude of the kind designated, taken as a standard of comparison for others of the same kind, in assigning to them numerical values, as 1 foot, 1 yard, 1 mile, 1 square foot.
                validFor:
                  type: object
                  description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
                  properties: {}
                valueFrom:
                  type: integer
                  description: The low range value that a characteristic can take on
                valueTo:
                  type: integer
                  description: The upper range value that a characteristic can take on
                rangeInterval:
                  type: string
                  description: An indicator that specifies the inclusion or exclusion of the valueFrom and valueTo attributes. If applicable, possible values are open, closed, closedBottom and closedTop.
                regex:
                  type: string
                  description: A regular expression constraint for given value
            description: A CharacteristicValueSpecification object is used to define a set of attributes, each of which can be assigned to a corresponding set of attributes in a CharacteristicSpecification object. The values of the attributes in the CharacteristicValueSpecification object describe the values of the attributes that a corresponding Characteristic object can take on.
      description: List of characteristics that are relevant for evaluating the permission. For example, if the permission relates to granting an ad-hoc order price reduction, a characteristic might be defined for the maximum allowed reduction.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF672_UserRolesPermissions/blob/v5.1.0/TMF672-User_Role_Permission_Management_API-v5.1.0.oas.yaml#/components/schemas/PermissionSpecification/properties/specificationCharacteristic
  type: object
  description: A PermissionSpecification defines a permissible action (e.g. read, write) on some function, where a function can be an entity class name or some specific functionality. (TM Forum TMF672 User Role Permission Management API 5.1.0, OpenAPI component PermissionSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSpecification/schema.json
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

#### PermissionSpecification NGSI-v2 key-values Example

Here is an example of a PermissionSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecification:ps-7e0a2d18",
  "type": "PermissionSpecification",
  "tmfType": "PermissionSpecification",
  "tmfId": "ps-7e0a2d18",
  "function": "ProductOrder",
  "action": "grantAlteration",
  "name": "Allow adhoc price alteration",
  "specificationCharacteristic": [
    {
      "@type": "CharacteristicSpecification",
      "name": "reductionPercentage",
      "valueType": "number",
      "characteristicValueSpecification": [
        {
          "@type": "FloatCharacteristicValueSpecification",
          "valueType": "number",
          "value": 5.5
        }
      ]
    }
  ],
  "source": "Adapted from the example payload 'permissionSpecification_POST_201_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### PermissionSpecification NGSI-v2 normalized Example

Here is an example of a PermissionSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecification:ps-7e0a2d18",
  "type": "PermissionSpecification",
  "tmfType": {
    "type": "Text",
    "value": "PermissionSpecification"
  },
  "tmfId": {
    "type": "Text",
    "value": "ps-7e0a2d18"
  },
  "function": {
    "type": "Text",
    "value": "ProductOrder"
  },
  "action": {
    "type": "Text",
    "value": "grantAlteration"
  },
  "name": {
    "type": "Text",
    "value": "Allow adhoc price alteration"
  },
  "specificationCharacteristic": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CharacteristicSpecification",
        "name": "reductionPercentage",
        "valueType": "number",
        "characteristicValueSpecification": [
          {
            "@type": "FloatCharacteristicValueSpecification",
            "valueType": "number",
            "value": 5.5
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'permissionSpecification_POST_201_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### PermissionSpecification NGSI-LD key-values Example

Here is an example of a PermissionSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecification:ps-7e0a2d18",
  "type": "PermissionSpecification",
  "tmfType": "PermissionSpecification",
  "tmfId": "ps-7e0a2d18",
  "function": "ProductOrder",
  "action": "grantAlteration",
  "name": "Allow adhoc price alteration",
  "specificationCharacteristic": [
    {
      "@type": "CharacteristicSpecification",
      "name": "reductionPercentage",
      "valueType": "number",
      "characteristicValueSpecification": [
        {
          "@type": "FloatCharacteristicValueSpecification",
          "valueType": "number",
          "value": 5.5
        }
      ]
    }
  ],
  "source": "Adapted from the example payload 'permissionSpecification_POST_201_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSpecification/context.jsonld"
  ]
}
```

</details>

#### PermissionSpecification NGSI-LD normalized Example

Here is an example of a PermissionSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PermissionSpecification:ps-7e0a2d18",
  "type": "PermissionSpecification",
  "tmfType": {
    "type": "Property",
    "value": "PermissionSpecification"
  },
  "tmfId": {
    "type": "Property",
    "value": "ps-7e0a2d18"
  },
  "function": {
    "type": "Property",
    "value": "ProductOrder"
  },
  "action": {
    "type": "Property",
    "value": "grantAlteration"
  },
  "name": {
    "type": "Property",
    "value": "Allow adhoc price alteration"
  },
  "specificationCharacteristic": {
    "type": "Property",
    "value": [
      {
        "@type": "CharacteristicSpecification",
        "name": "reductionPercentage",
        "valueType": "number",
        "characteristicValueSpecification": [
          {
            "@type": "FloatCharacteristicValueSpecification",
            "valueType": "number",
            "value": 5.5
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'permissionSpecification_POST_201_response' of the TMF672 User Role Permission Management API 5.1.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/PermissionSpecification/context.jsonld"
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
