<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ConcreteEnvironmentMetaModel
====================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A managed concrete environment resource metamodel resource (TM Forum TMF705 Test Environment Management API 4.0.0, Swagger definition ConcreteEnvironmentMetaModel; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ConcreteEnvironmentMetaModel:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ConcreteEnvironmentMetaModel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ConcreteEnvironmentMetaModel:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/id](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/id)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/href](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/href)
- `description[string]`: The description for the artifact. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/description](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/description)
- `version[string]`: The artifact version. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/version](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/version)
- `versionDescription[string]`: The artifact version description. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/versionDescription](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/versionDescription)
- `agreement[object]`: . Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/agreement.](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/agreement.)
  - `name[string]`: The agreement name
  - `terms[string]`: The terms of the agreement
  - `url[uri]`: The agreement URL
- `attribute[array]`: . Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/attribute.](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/attribute.)
- `concreteEnvironmentMetaModelDefinition[object]`: Test environment metamodel definition. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/concreteEnvironmentMetaModelDefinition](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/concreteEnvironmentMetaModelDefinition)
  - `id[string]`: unique identifier
  - `href[uri]`: Hyperlink reference
  - `attachmentType[string]`: Attachment type such as video, picture
  - `content[base64]`: The actual contents of the attachment object, if embedded, encoded as base64
  - `description[string]`: A narrative text describing the content of the attachment
  - `mimeType[string]`: Attachment mime type such as extension file for video, picture and document
  - `name[string]`: The name of the attachment
  - `url[uri]`: Uniform Resource Locator, is a web page address (a subset of URI)
  - `size[object]`: The size of the attachment.
  - `validFor[object]`: The period of time for which the attachment is valid
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class Extensible name
- `relatedParty[array]`: Related party specialization that includes contact information. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/relatedParty](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/relatedParty)
- `state[string]`: Possible values for the state of a managed artifact: 'incomplete', 'beta', 'stable', 'deprecated'. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/state](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/state)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@baseType](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@schemaLocation](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'ConcreteEnvironmentMetaModel' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@type](https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `concreteEnvironmentMetaModelDefinition`
- `id`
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
ConcreteEnvironmentMetaModel:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ConcreteEnvironmentMetaModel:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ConcreteEnvironmentMetaModel
      description: NGSI-LD Entity type. It must be equal to 'ConcreteEnvironmentMetaModel'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ConcreteEnvironmentMetaModel:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/id
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/href
    description:
      examples:
      - ''
      type: string
      description: The description for the artifact
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/description
    version:
      examples:
      - 1.2.3
      type: string
      description: The artifact version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/version
    versionDescription:
      examples:
      - 'What''s changed: ...'
      type: string
      description: The artifact version description
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/versionDescription
    agreement:
      type: object
      properties:
        name:
          examples:
          - My Agreement
          type: string
          description: The agreement name
        terms:
          examples:
          - <EULA>
          type: string
          description: The terms of the agreement
        url:
          examples:
          - http://myagreement.com
          type: string
          format: uri
          description: The agreement URL
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/agreement.
    attribute:
      type: array
      items:
        type: object
        properties:
          description:
            type: string
            description: The attribute description
          characteristic:
            type: object
            description: Describes a given characteristic of an object or entity through a name/value pair.
            required:
            - name
            - value
            properties:
              id:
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
                items:
                  type: object
                  description: Another Characteristic that is related to the current Characteristic;
                  properties:
                    id:
                      type: string
                      description: Unique identifier of the characteristic
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
                    relationshipType:
                      type: string
                      description: The type of relationship
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class Extensible name
              value:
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
                description: When sub-classing, this defines the sub-class Extensible name
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/attribute.
    concreteEnvironmentMetaModelDefinition:
      type: object
      description: Test environment metamodel definition
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/concreteEnvironmentMetaModelDefinition
      properties:
        id:
          type: string
          description: unique identifier
        href:
          type: string
          format: uri
          description: Hyperlink reference
        attachmentType:
          examples:
          - video
          type: string
          description: Attachment type such as video, picture
        content:
          type: string
          format: base64
          description: The actual contents of the attachment object, if embedded, encoded as base64
        description:
          examples:
          - Photograph of the Product
          type: string
          description: A narrative text describing the content of the attachment
        mimeType:
          type: string
          description: Attachment mime type such as extension file for video, picture and document
        name:
          type: string
          description: The name of the attachment
        url:
          examples:
          - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
          type: string
          format: uri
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
              examples:
              - '1985-04-12T23:20:50.52Z'
              type: string
              format: date-time
              description: End of the time period, using IETC-RFC-3339 format
            startDateTime:
              examples:
              - '1985-04-12T23:20:50.52Z'
              type: string
              format: date-time
              description: Start of the time period, using IETC-RFC-3339 format
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
    relatedParty:
      type: array
      items:
        type: object
        description: Related party specialization that includes contact information
        required:
        - '@referredType'
        properties:
          id:
            type: string
            description: unique identifier
          href:
            type: string
            format: uri
            description: Hyperlink reference
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
          contact:
            type: array
            items:
              type: object
              description: Indicates the contact medium that could be used to contact the party.
              properties:
                id:
                  type: string
                  description: unique identifier
                href:
                  type: string
                  format: uri
                  description: Hyperlink reference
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
                    id:
                      type: string
                      description: unique identifier
                    href:
                      type: string
                      format: uri
                      description: Hyperlink reference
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
                      description: When sub-classing, this defines the sub-class Extensible name
                validFor:
                  type: object
                  description: The time period that the contact medium is valid for
                  properties:
                    endDateTime:
                      examples:
                      - '1985-04-12T23:20:50.52Z'
                      type: string
                      format: date-time
                      description: End of the time period, using IETC-RFC-3339 format
                    startDateTime:
                      examples:
                      - '1985-04-12T23:20:50.52Z'
                      type: string
                      format: date-time
                      description: Start of the time period, using IETC-RFC-3339 format
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Related party specialization that includes contact information
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/relatedParty
    state:
      type: string
      enum:
      - incomplete
      - beta
      - stable
      - deprecated
      description: 'Possible values for the state of a managed artifact: ''incomplete'', ''beta'', ''stable'', ''deprecated'''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/state
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''ConcreteEnvironmentMetaModel'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF705_TestEnvironment/blob/v4.0.0/TMF705-TestEnvironment-v4.0.0.swagger.json#/definitions/ConcreteEnvironmentMetaModel/properties/@type
  type: object
  description: A managed concrete environment resource metamodel resource (TM Forum TMF705 Test Environment Management API 4.0.0, Swagger definition ConcreteEnvironmentMetaModel; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - concreteEnvironmentMetaModelDefinition
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ConcreteEnvironmentMetaModel/schema.json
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

#### ConcreteEnvironmentMetaModel NGSI-v2 key-values Example

Here is an example of a ConcreteEnvironmentMetaModel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConcreteEnvironmentMetaModel:8ed1c665-0000-4000-8000-b50f03fb4c95",
  "type": "ConcreteEnvironmentMetaModel",
  "tmfId": "8ed1c665-0000-4000-8000-b50f03fb4c95",
  "tmfType": "ConcreteEnvironmentMetaModel",
  "description": "Illustrative ConcreteEnvironmentMetaModel (synthetic example generated from the TMF705 schema).",
  "version": "1.2.3",
  "versionDescription": "What's changed: ...",
  "concreteEnvironmentMetaModelDefinition": {
    "id": "1",
    "name": "example name",
    "validFor": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    },
    "@type": "ConcreteEnvironmentMetaModelDefinition"
  },
  "state": "incomplete",
  "source": "Synthetic example generated from the TMF705 Test Environment Management API 4.0.0 Swagger schema (the specification has no example payload for ConcreteEnvironmentMetaModel); values are placeholders, not real data."
}
```

</details>

#### ConcreteEnvironmentMetaModel NGSI-v2 normalized Example

Here is an example of a ConcreteEnvironmentMetaModel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConcreteEnvironmentMetaModel:8ed1c665-0000-4000-8000-b50f03fb4c95",
  "type": "ConcreteEnvironmentMetaModel",
  "tmfId": {
    "type": "Text",
    "value": "8ed1c665-0000-4000-8000-b50f03fb4c95"
  },
  "tmfType": {
    "type": "Text",
    "value": "ConcreteEnvironmentMetaModel"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative ConcreteEnvironmentMetaModel (synthetic example generated from the TMF705 schema)."
  },
  "version": {
    "type": "Text",
    "value": "1.2.3"
  },
  "versionDescription": {
    "type": "Text",
    "value": "What's changed: ..."
  },
  "concreteEnvironmentMetaModelDefinition": {
    "type": "StructuredValue",
    "value": {
      "id": "1",
      "name": "example name",
      "validFor": {
        "endDateTime": "1985-04-12T23:20:50.52Z",
        "startDateTime": "1985-04-12T23:20:50.52Z"
      },
      "@type": "ConcreteEnvironmentMetaModelDefinition"
    }
  },
  "state": {
    "type": "Text",
    "value": "incomplete"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF705 Test Environment Management API 4.0.0 Swagger schema (the specification has no example payload for ConcreteEnvironmentMetaModel); values are placeholders, not real data."
  }
}
```

</details>

#### ConcreteEnvironmentMetaModel NGSI-LD key-values Example

Here is an example of a ConcreteEnvironmentMetaModel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConcreteEnvironmentMetaModel:8ed1c665-0000-4000-8000-b50f03fb4c95",
  "type": "ConcreteEnvironmentMetaModel",
  "tmfId": "8ed1c665-0000-4000-8000-b50f03fb4c95",
  "tmfType": "ConcreteEnvironmentMetaModel",
  "description": "Illustrative ConcreteEnvironmentMetaModel (synthetic example generated from the TMF705 schema).",
  "version": "1.2.3",
  "versionDescription": "What's changed: ...",
  "concreteEnvironmentMetaModelDefinition": {
    "id": "1",
    "name": "example name",
    "validFor": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    },
    "@type": "ConcreteEnvironmentMetaModelDefinition"
  },
  "state": "incomplete",
  "source": "Synthetic example generated from the TMF705 Test Environment Management API 4.0.0 Swagger schema (the specification has no example payload for ConcreteEnvironmentMetaModel); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ConcreteEnvironmentMetaModel/context.jsonld"
  ]
}
```

</details>

#### ConcreteEnvironmentMetaModel NGSI-LD normalized Example

Here is an example of a ConcreteEnvironmentMetaModel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConcreteEnvironmentMetaModel:8ed1c665-0000-4000-8000-b50f03fb4c95",
  "type": "ConcreteEnvironmentMetaModel",
  "tmfId": {
    "type": "Property",
    "value": "8ed1c665-0000-4000-8000-b50f03fb4c95"
  },
  "tmfType": {
    "type": "Property",
    "value": "ConcreteEnvironmentMetaModel"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative ConcreteEnvironmentMetaModel (synthetic example generated from the TMF705 schema)."
  },
  "version": {
    "type": "Property",
    "value": "1.2.3"
  },
  "versionDescription": {
    "type": "Property",
    "value": "What's changed: ..."
  },
  "concreteEnvironmentMetaModelDefinition": {
    "type": "Property",
    "value": {
      "id": "1",
      "name": "example name",
      "validFor": {
        "endDateTime": "1985-04-12T23:20:50.52Z",
        "startDateTime": "1985-04-12T23:20:50.52Z"
      },
      "@type": "ConcreteEnvironmentMetaModelDefinition"
    }
  },
  "state": {
    "type": "Property",
    "value": "incomplete"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF705 Test Environment Management API 4.0.0 Swagger schema (the specification has no example payload for ConcreteEnvironmentMetaModel); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ConcreteEnvironmentMetaModel/context.jsonld"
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
