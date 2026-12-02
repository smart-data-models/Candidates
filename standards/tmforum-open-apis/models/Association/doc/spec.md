<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Association
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Association is the class that describes a relationship between two or more entities or entity specifications based on a given association specification. The role of each endpoint in the relationship is given by an association role. The type of endpoints in the relationship should match the ones as defined in the corresponding association role specification. A relationship between entity specifications may be governed by conditions and rules which are addressed by constraint references in this resource. Constraints for a relationship may include new rules and conditions in addition to those defined for the corresponding association specification (TM Forum TMF662 Entity Catalog Management 4.0.0, Swagger definition Association; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Association:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Association'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `description[string]`: Description of the association. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/description](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/description)
- `lastUpdate[date-time]`: The last modified date of this association object. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/lastUpdate](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/lastUpdate)
- `lifecycleStatus[string]`: Indicates the current lifecycle status. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/lifecycleStatus](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/lifecycleStatus)
- `name[string]`: Name given to this association. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/name](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/name)
- `validFor[object]`: The period for which this association is valid. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/validFor](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/validFor)
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
- `version[string]`: Version of this REST resource. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/version](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/version)
- `associationSpec[uri]`: The specification of this association. In TMF this is a AssociationSpecificationRef object; here the NGSI-LD id of the referenced AssociationSpecification entity (urn:ngsi-ld:AssociationSpecification:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/associationSpec](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/associationSpec)
- `associationRole[array]`: The end point roles of this association. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/associationRole](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/associationRole)
- `constraint[array]`: Any constraints in this association. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/constraint](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/constraint)
- `href[uri]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/href](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Association:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/id](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/id)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@baseType](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@schemaLocation](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Association' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@type](https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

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
Association:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Association:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Association
      description: NGSI-LD Entity type. It must be equal to 'Association'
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
    description:
      type: string
      description: Description of the association
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/description
    lastUpdate:
      type: string
      format: date-time
      description: The last modified date of this association object
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/lastUpdate
    lifecycleStatus:
      type: string
      description: Indicates the current lifecycle status
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/lifecycleStatus
    name:
      type: string
      description: Name given to this association
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/name
    validFor:
      type: object
      description: The period for which this association is valid
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/validFor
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
    version:
      type: string
      description: Version of this REST resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/version
    associationSpec:
      type: string
      format: uri
      description: The specification of this association. In TMF this is a AssociationSpecificationRef object; here the NGSI-LD id of the referenced AssociationSpecification entity (urn:ngsi-ld:AssociationSpecification:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/associationSpec
    associationRole:
      type: array
      items:
        type: object
        description: This embedded object represents the role and type of each entity involved in a relationship.
        required:
        - entity
        - role
        properties:
          isSource:
            type: boolean
            description: A flag indicating if the participant involved in a relationship is the source or not. If this flag is true for both roles in an association, the association is bi-directional (both end points are navigable)
          role:
            type: string
            description: The association role of this relationship participant as defined in the associationRoleSpecification
          entity:
            type: object
            description: The entity being referred to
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
            description: When sub-classing, this defines the sub-class Extensible name
      minItems: 2
      description: The end point roles of this association
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/associationRole
    constraint:
      type: array
      items:
        type: object
        description: Constraint reference. The Constraint resource represents a policy/rule applied to an entity or entity spec.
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
          version:
            type: string
            description: constraint version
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
        required:
        - id
      description: Any constraints in this association
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/constraint
    href:
      type: string
      format: uri
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Association:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/id
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Association'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF662_EntityCatalog/blob/v4.0.0/TMF662-EntityCatalog-v4.0.0.swagger.json#/definitions/Association/properties/@type
  type: object
  description: Association is the class that describes a relationship between two or more entities or entity specifications based on a given association specification. The role of each endpoint in the relationship is given by an association role. The type of endpoints in the relationship should match the ones as defined in the corresponding association role specification. A relationship between entity specifications may be governed by conditions and rules which are addressed by constraint references in this resource. Constraints for a relationship may include new rules and conditions in addition to those defined for the corresponding association specification (TM Forum TMF662 Entity Catalog Management 4.0.0, Swagger definition Association; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Association/schema.json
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

#### Association NGSI-v2 key-values Example

Here is an example of a Association in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Association:61d458d8-0000-4000-8000-946b919c7c25",
  "type": "Association",
  "tmfId": "61d458d8-0000-4000-8000-946b919c7c25",
  "tmfType": "Association",
  "description": "Illustrative Association (synthetic example generated from the TMF662 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example Association",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "version": "example version",
  "associationSpec": "urn:ngsi-ld:AssociationSpecification:553d3474-0000-4000-8000-67dfcddaff6a",
  "source": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for Association); values are placeholders, not real data."
}
```

</details>

#### Association NGSI-v2 normalized Example

Here is an example of a Association in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Association:61d458d8-0000-4000-8000-946b919c7c25",
  "type": "Association",
  "tmfId": {
    "type": "Text",
    "value": "61d458d8-0000-4000-8000-946b919c7c25"
  },
  "tmfType": {
    "type": "Text",
    "value": "Association"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative Association (synthetic example generated from the TMF662 schema)."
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
    "value": "Example Association"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "associationSpec": {
    "type": "URL",
    "value": "urn:ngsi-ld:AssociationSpecification:553d3474-0000-4000-8000-67dfcddaff6a"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for Association); values are placeholders, not real data."
  }
}
```

</details>

#### Association NGSI-LD key-values Example

Here is an example of a Association in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Association:61d458d8-0000-4000-8000-946b919c7c25",
  "type": "Association",
  "tmfId": "61d458d8-0000-4000-8000-946b919c7c25",
  "tmfType": "Association",
  "description": "Illustrative Association (synthetic example generated from the TMF662 schema).",
  "lastUpdate": "2026-01-15T10:00:00Z",
  "lifecycleStatus": "example lifecycleStatus",
  "name": "Example Association",
  "validFor": {
    "endDateTime": "1985-04-12T23:20:50.52Z",
    "startDateTime": "1985-04-12T23:20:50.52Z"
  },
  "version": "example version",
  "associationSpec": "urn:ngsi-ld:AssociationSpecification:553d3474-0000-4000-8000-67dfcddaff6a",
  "source": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for Association); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Association/context.jsonld"
  ]
}
```

</details>

#### Association NGSI-LD normalized Example

Here is an example of a Association in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Association:61d458d8-0000-4000-8000-946b919c7c25",
  "type": "Association",
  "tmfId": {
    "type": "Property",
    "value": "61d458d8-0000-4000-8000-946b919c7c25"
  },
  "tmfType": {
    "type": "Property",
    "value": "Association"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative Association (synthetic example generated from the TMF662 schema)."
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
    "value": "Example Association"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "endDateTime": "1985-04-12T23:20:50.52Z",
      "startDateTime": "1985-04-12T23:20:50.52Z"
    }
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "associationSpec": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AssociationSpecification:553d3474-0000-4000-8000-67dfcddaff6a"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF662 Entity Catalog Management 4.0.0 Swagger schema (the specification has no example payload for Association); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Association/context.jsonld"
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
