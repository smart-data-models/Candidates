<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AgreementSpecification
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A template of an agreement that can be used when establishing partnerships (TM Forum TMF651 Agreement Management 4.0.0, Swagger definition AgreementSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AgreementSpecification:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AgreementSpecification'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AgreementSpecification:&lt;tmfId&gt;. Unique identifier of the agreement specification. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/id](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/id)
- `href[string]`: Reference of the agreement specification. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/href](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/href)
- `description[string]`: A narrative that explains in detail what the agreement specification is about. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/description](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/description)
- `isBundle[boolean]`: If true, this agreement specification is a grouping of other agreement specifications. The list of bundled agreement specifications is provided by the specificationRelationship property. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/isBundle](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/isBundle)
- `lastUpdate[date-time]`: Date and time of the last update. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/lastUpdate](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/lastUpdate)
- `lifecycleStatus[string]`: Indicates the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/lifecycleStatus)
- `name[string]`: Name of the agreement specification. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/name](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/name)
- `version[string]`: Agreement specification version. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/version](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/version)
- `attachment[array]`: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/attachment](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/attachment)
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/relatedParty](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/relatedParty)
- `serviceCategory[uri]`: The category for grouping recommendations. In TMF this is a CategoryRef object; here the NGSI-LD id of the referenced Category entity (urn:ngsi-ld:Category:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/serviceCategory](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/serviceCategory)
- `specificationCharacteristic[array]`: A characteristic quality or distinctive feature of an agreement. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/specificationCharacteristic](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/specificationCharacteristic)
- `specificationRelationship[array]`: A relationship between agreement specifications. Typical relationships are substitution and dependency. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/specificationRelationship](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/specificationRelationship)
- `validFor[object]`: The period for which the agreement specification is valid. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/validFor](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@baseType](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@schemaLocation](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'AgreementSpecification' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@type](https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `attachment`
- `id`
- `name`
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
AgreementSpecification:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AgreementSpecification:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AgreementSpecification
      description: NGSI-LD Entity type. It must be equal to 'AgreementSpecification'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:AgreementSpecification:<tmfId>. Unique identifier of the agreement specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/id
    href:
      type: string
      description: Reference of the agreement specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/href
    description:
      type: string
      description: A narrative that explains in detail what the agreement specification is about
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/description
    isBundle:
      type: boolean
      description: If true, this agreement specification is a grouping of other agreement specifications. The list of bundled agreement specifications is provided by the specificationRelationship property
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/isBundle
    lastUpdate:
      type: string
      format: date-time
      description: Date and time of the last update
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Indicates the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/lifecycleStatus
    name:
      type: string
      description: Name of the agreement specification
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/name
    version:
      type: string
      description: Agreement specification version
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/version
    attachment:
      type: array
      items:
        type: object
        description: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture.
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
      minItems: 1
      description: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/attachment
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        - name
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
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/relatedParty
    serviceCategory:
      type: string
      format: uri
      description: The category for grouping recommendations. In TMF this is a CategoryRef object; here the NGSI-LD id of the referenced Category entity (urn:ngsi-ld:Category:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/serviceCategory
    specificationCharacteristic:
      type: array
      items:
        type: object
        description: A characteristic quality or distinctive feature of an agreement.
        properties:
          configurable:
            type: boolean
            description: If true, the Boolean indicates that the characteristic is configurable
          description:
            type: string
            description: A narrative that explains in detail what the characteristic is
          name:
            type: string
            description: Name of the characteristic being specified.
          valueType:
            type: string
            description: A kind of value that the characteristic can take on, such as numeric, text and so forth
          specCharacteristicValue:
            type: array
            items:
              type: object
              description: A number or text that can be assigned to an agreement specification characteristic.
              properties:
                default:
                  type: boolean
                  description: Indicates if the value is the default value for a characteristic
                unitOfMeasure:
                  type: string
                  description: Unit of measure for the characteristic, such as minutes, gigabytes (GB) and so on.
                valueFrom:
                  type: string
                  description: The low range value that a characteristic can take on
                valueTo:
                  type: string
                  description: The upper range value that a characteristic can take on
                valueType:
                  type: string
                  description: A kind of value that the characteristic can take on, such as numeric, text, and so forth
                validFor:
                  type: object
                  description: The period of time for which a value is applicable
                  properties:
                    endDateTime:
                      type: string
                      format: date-time
                      description: End of the time period, using IETC-RFC-3339 format
                    startDateTime:
                      type: string
                      format: date-time
                      description: Start of the time period, using IETC-RFC-3339 format. If you define a start, you must also define an end
                value:
                  description: A discrete value that the characteristic can take on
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
            description: The period for which the specification characteristic is valid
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
      description: A characteristic quality or distinctive feature of an agreement.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/specificationCharacteristic
    specificationRelationship:
      type: array
      items:
        type: object
        description: A relationship between agreement specifications. Typical relationships are substitution and dependency.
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
          relationshipType:
            type: string
            description: Type of relationship such as, substitution or dependency.
          validFor:
            type: object
            description: The period for which the relationship is valid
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
      description: A relationship between agreement specifications. Typical relationships are substitution and dependency.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/specificationRelationship
    validFor:
      type: object
      description: The period for which the agreement specification is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/validFor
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
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''AgreementSpecification'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF651_AgreementManagement/blob/v4.0.0/TMF651-Agreement-v4.0.0.swagger.json#/definitions/AgreementSpecification/properties/@type
  type: object
  description: A template of an agreement that can be used when establishing partnerships (TM Forum TMF651 Agreement Management 4.0.0, Swagger definition AgreementSpecification; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - attachment
  - name
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AgreementSpecification/schema.json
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

#### AgreementSpecification NGSI-v2 key-values Example

Here is an example of a AgreementSpecification in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543",
  "type": "AgreementSpecification",
  "tmfId": "f3ee37ce-0000-4000-8000-4ee70e319543",
  "tmfType": "AgreementSpecification",
  "description": "Illustrative AgreementSpecification (synthetic example generated from the TMF651 schema).",
  "isBundle": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example AgreementSpecification",
  "version": "example version",
  "attachment": [
    {
      "id": "1",
      "name": "example name",
      "validFor": {
        "endDateTime": "2026-01-15T10:00:00Z",
        "startDateTime": "2026-01-15T10:00:00Z"
      },
      "@referredType": "Organization",
      "@type": "AttachmentRefOrValue"
    }
  ],
  "serviceCategory": "urn:ngsi-ld:Category:1708",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for AgreementSpecification); values are placeholders, not real data."
}
```

</details>

#### AgreementSpecification NGSI-v2 normalized Example

Here is an example of a AgreementSpecification in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543",
  "type": "AgreementSpecification",
  "tmfId": {
    "type": "Text",
    "value": "f3ee37ce-0000-4000-8000-4ee70e319543"
  },
  "tmfType": {
    "type": "Text",
    "value": "AgreementSpecification"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative AgreementSpecification (synthetic example generated from the TMF651 schema)."
  },
  "isBundle": {
    "type": "Boolean",
    "value": true
  },
  "lastUpdate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Text",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Text",
    "value": "Example AgreementSpecification"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "attachment": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1",
        "name": "example name",
        "validFor": {
          "endDateTime": "2026-01-15T10:00:00Z",
          "startDateTime": "2026-01-15T10:00:00Z"
        },
        "@referredType": "Organization",
        "@type": "AttachmentRefOrValue"
      }
    ]
  },
  "serviceCategory": {
    "type": "URL",
    "value": "urn:ngsi-ld:Category:1708"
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
    "value": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for AgreementSpecification); values are placeholders, not real data."
  }
}
```

</details>

#### AgreementSpecification NGSI-LD key-values Example

Here is an example of a AgreementSpecification in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543",
  "type": "AgreementSpecification",
  "tmfId": "f3ee37ce-0000-4000-8000-4ee70e319543",
  "tmfType": "AgreementSpecification",
  "description": "Illustrative AgreementSpecification (synthetic example generated from the TMF651 schema).",
  "isBundle": true,
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example AgreementSpecification",
  "version": "example version",
  "attachment": [
    {
      "id": "1",
      "name": "example name",
      "validFor": {
        "endDateTime": "2026-01-15T10:00:00Z",
        "startDateTime": "2026-01-15T10:00:00Z"
      },
      "@referredType": "Organization",
      "@type": "AttachmentRefOrValue"
    }
  ],
  "serviceCategory": "urn:ngsi-ld:Category:1708",
  "validFor": {
    "endDateTime": "2026-01-15T10:00:00Z",
    "startDateTime": "2026-01-15T10:00:00Z"
  },
  "source": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for AgreementSpecification); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AgreementSpecification/context.jsonld"
  ]
}
```

</details>

#### AgreementSpecification NGSI-LD normalized Example

Here is an example of a AgreementSpecification in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AgreementSpecification:f3ee37ce-0000-4000-8000-4ee70e319543",
  "type": "AgreementSpecification",
  "tmfId": {
    "type": "Property",
    "value": "f3ee37ce-0000-4000-8000-4ee70e319543"
  },
  "tmfType": {
    "type": "Property",
    "value": "AgreementSpecification"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative AgreementSpecification (synthetic example generated from the TMF651 schema)."
  },
  "isBundle": {
    "type": "Property",
    "value": true
  },
  "lastUpdate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleStatus": {
    "type": "Property",
    "value": "example lifecycleStatus"
  },
  "name": {
    "type": "Property",
    "value": "Example AgreementSpecification"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "attachment": {
    "type": "Property",
    "value": [
      {
        "id": "1",
        "name": "example name",
        "validFor": {
          "endDateTime": "2026-01-15T10:00:00Z",
          "startDateTime": "2026-01-15T10:00:00Z"
        },
        "@referredType": "Organization",
        "@type": "AttachmentRefOrValue"
      }
    ]
  },
  "serviceCategory": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Category:1708"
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
    "value": "Synthetic example generated from the TMF651 Agreement Management 4.0.0 Swagger schema (the specification has no example payload for AgreementSpecification); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/AgreementSpecification/context.jsonld"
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
