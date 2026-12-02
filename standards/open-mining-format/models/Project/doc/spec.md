<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Project
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Root object of an OMF file. This is the root element of an OMF file, holding global metadata and a list of Elements that describe the objects or shapes within the file. (OMF 2.0-beta.1 JSON index (omf.schema.json, GMG omf-rust); field names kept verbatim; the elements are separate Element entities.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Project:&lt;identifier&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Project'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Project name. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/name](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/name)
- `description[string]`: Optional project description. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/description](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/description)
- `application[string]`: Optional name and version of the application that created the file, default empty. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/application](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/application)
- `author[string]`: Optional name or email address of the person that created the file, default empty. (Do not publish personal e-mail addresses of private individuals in open data.). Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/author](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/author)
- `coordinate_reference_system[string]`: Optional EPSG or PROJ local transformation string, default empty. Exactly what is supported depends on the application reading the file. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/coordinate_reference_system](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/coordinate_reference_system)
- `date[date-time]`: File or data creation date. Defaults to the current date and time on creation. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/date](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/date)
- `metadata[object]`: Arbitrary metadata. This is the place to put anything that doesn't fit in the other fields. Application-specific data should use a prefix that identifies the application, like lf-something for Leapfrog. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/metadata](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/metadata)
- `origin[array]`: Optional project origin, default [0, 0, 0]. Most geometries also have their own origin field. To get the real location add this origin and the geometry origin to all locations within each element. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/origin](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/origin)
- `units[string]`: Optional unit for distances and locations within the file. Typically meters, metres, feet, or empty because the coordinate reference system defines it. If both are empty then applications may assume meters. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/units](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/units)
- `elements[array]`: List of elements: the Element entities of this project, by URN. In OMF the elements are nested in the project; here each one is an Element entity. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/elements](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/elements)
- `location[object]`: Geojson reference to the item. Not an OMF field (Smart Data Models addition): the project origin as a WGS84 GeoJSON Point (or the footprint of the project as a Polygon), for NGSI-LD geo-queries. OMF coordinates are in a project coordinate reference system (coordinate_reference_system, often a projected or mine-local grid), so this can only be filled when that CRS is known and can be transformed to WGS84; leave it out otherwise.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `date`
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
Project:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Project:<identifier>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Project
      description: NGSI-LD Entity type. It must be equal to 'Project'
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
    name:
      type: string
      description: Project name.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/name
    description:
      type: string
      description: Optional project description.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/description
    application:
      type: string
      description: Optional name and version of the application that created the file, default empty.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/application
    author:
      type: string
      description: Optional name or email address of the person that created the file, default empty. (Do not publish personal e-mail addresses of private individuals in open data.)
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/author
    coordinate_reference_system:
      type: string
      description: Optional EPSG or PROJ local transformation string, default empty. Exactly what is supported depends on the application reading the file.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/coordinate_reference_system
    date:
      type: string
      format: date-time
      description: File or data creation date. Defaults to the current date and time on creation.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/date
    metadata:
      type: object
      additionalProperties: true
      description: Arbitrary metadata. This is the place to put anything that doesn't fit in the other fields. Application-specific data should use a prefix that identifies the application, like lf-something for Leapfrog.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/metadata
    origin:
      type: array
      items:
        type: number
      maxItems: 3
      minItems: 3
      description: Optional project origin, default [0, 0, 0]. Most geometries also have their own origin field. To get the real location add this origin and the geometry origin to all locations within each element
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/origin
        units: the project units (field units), or those of the coordinate reference system.
    units:
      type: string
      description: Optional unit for distances and locations within the file. Typically meters, metres, feet, or empty because the coordinate reference system defines it. If both are empty then applications may assume meters.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/units
    elements:
      type: array
      items:
        type: string
        format: uri
      description: 'List of elements: the Element entities of this project, by URN. In OMF the elements are nested in the project; here each one is an Element entity.'
      x-ngsi:
        type: Relationship
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/properties/elements
    location:
      type: object
      description: 'Geojson reference to the item. Not an OMF field (Smart Data Models addition): the project origin as a WGS84 GeoJSON Point (or the footprint of the project as a Polygon), for NGSI-LD geo-queries. OMF coordinates are in a project coordinate reference system (coordinate_reference_system, often a projected or mine-local grid), so this can only be filled when that CRS is known and can be transformed to WGS84; leave it out otherwise.'
      x-ngsi:
        type: GeoProperty
      oneOf:
      - type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
      - type:
          type: string
          enum:
          - Polygon
        coordinates:
          type: array
          items:
            type: array
            minItems: 4
            items:
              type: array
              minItems: 2
              items:
                type: number
  type: object
  description: Root object of an OMF file. This is the root element of an OMF file, holding global metadata and a list of Elements that describe the objects or shapes within the file. (OMF 2.0-beta.1 JSON index (omf.schema.json, GMG omf-rust); field names kept verbatim; the elements are separate Element entities.)
  required:
  - id
  - type
  - date
  x-version: 0.0.1
  x-model-tags: OMF,OpenMiningFormat,GMG,Mining,Geology,BlockModel,3D
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Project/schema.json
  x-license-url: https://spdx.org/licenses/MIT.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Project NGSI-v2 key-values Example

Here is an example of a Project in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Project:one-of-everything",
  "type": "Project",
  "name": "One of everything",
  "description": "An OMF 2.0 project containing roughly one of every different type.",
  "date": "1970-01-01T00:00:00Z",
  "metadata": {
    "array": [
      1,
      2,
      3
    ],
    "bool": true,
    "null": null,
    "number": 42,
    "object": {
      "a": 1,
      "b": 2
    },
    "string": "value"
  },
  "elements": [
    "urn:ngsi-ld:Element:one-of-everything:pyramid-surface",
    "urn:ngsi-ld:Element:one-of-everything:pyramid-points",
    "urn:ngsi-ld:Element:one-of-everything:pyramid-lines",
    "urn:ngsi-ld:Element:one-of-everything:pyramid-grid-surface",
    "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
    "urn:ngsi-ld:Element:one-of-everything:tensor-block-model",
    "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-regular",
    "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-free-form",
    "urn:ngsi-ld:Element:one-of-everything:composite",
    "urn:ngsi-ld:Element:one-of-everything:textured"
  ],
  "source": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
}
```

</details>

#### Project NGSI-v2 normalized Example

Here is an example of a Project in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Project:one-of-everything",
  "type": "Project",
  "name": {
    "type": "Text",
    "value": "One of everything"
  },
  "description": {
    "type": "Text",
    "value": "An OMF 2.0 project containing roughly one of every different type."
  },
  "date": {
    "type": "DateTime",
    "value": "1970-01-01T00:00:00Z"
  },
  "metadata": {
    "type": "StructuredValue",
    "value": {
      "array": [
        1,
        2,
        3
      ],
      "bool": true,
      "null": null,
      "number": 42,
      "object": {
        "a": 1,
        "b": 2
      },
      "string": "value"
    }
  },
  "elements": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Element:one-of-everything:pyramid-surface",
      "urn:ngsi-ld:Element:one-of-everything:pyramid-points",
      "urn:ngsi-ld:Element:one-of-everything:pyramid-lines",
      "urn:ngsi-ld:Element:one-of-everything:pyramid-grid-surface",
      "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
      "urn:ngsi-ld:Element:one-of-everything:tensor-block-model",
      "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-regular",
      "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-free-form",
      "urn:ngsi-ld:Element:one-of-everything:composite",
      "urn:ngsi-ld:Element:one-of-everything:textured"
    ]
  },
  "source": {
    "type": "Text",
    "value": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
  }
}
```

</details>

#### Project NGSI-LD key-values Example

Here is an example of a Project in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Project:one-of-everything",
  "type": "Project",
  "name": "One of everything",
  "description": "An OMF 2.0 project containing roughly one of every different type.",
  "date": "1970-01-01T00:00:00Z",
  "metadata": {
    "array": [
      1,
      2,
      3
    ],
    "bool": true,
    "null": null,
    "number": 42,
    "object": {
      "a": 1,
      "b": 2
    },
    "string": "value"
  },
  "elements": [
    "urn:ngsi-ld:Element:one-of-everything:pyramid-surface",
    "urn:ngsi-ld:Element:one-of-everything:pyramid-points",
    "urn:ngsi-ld:Element:one-of-everything:pyramid-lines",
    "urn:ngsi-ld:Element:one-of-everything:pyramid-grid-surface",
    "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
    "urn:ngsi-ld:Element:one-of-everything:tensor-block-model",
    "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-regular",
    "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-free-form",
    "urn:ngsi-ld:Element:one-of-everything:composite",
    "urn:ngsi-ld:Element:one-of-everything:textured"
  ],
  "source": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Project/context.jsonld"
  ]
}
```

</details>

#### Project NGSI-LD normalized Example

Here is an example of a Project in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Project:one-of-everything",
  "type": "Project",
  "name": {
    "type": "Property",
    "value": "One of everything"
  },
  "description": {
    "type": "Property",
    "value": "An OMF 2.0 project containing roughly one of every different type."
  },
  "date": {
    "type": "Property",
    "value": "1970-01-01T00:00:00Z"
  },
  "metadata": {
    "type": "Property",
    "value": {
      "array": [
        1,
        2,
        3
      ],
      "bool": true,
      "null": null,
      "number": 42,
      "object": {
        "a": 1,
        "b": 2
      },
      "string": "value"
    }
  },
  "elements": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Element:one-of-everything:pyramid-surface",
      "urn:ngsi-ld:Element:one-of-everything:pyramid-points",
      "urn:ngsi-ld:Element:one-of-everything:pyramid-lines",
      "urn:ngsi-ld:Element:one-of-everything:pyramid-grid-surface",
      "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
      "urn:ngsi-ld:Element:one-of-everything:tensor-block-model",
      "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-regular",
      "urn:ngsi-ld:Element:one-of-everything:sub-blocked-block-model-free-form",
      "urn:ngsi-ld:Element:one-of-everything:composite",
      "urn:ngsi-ld:Element:one-of-everything:textured"
    ]
  },
  "source": {
    "type": "Property",
    "value": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Project/context.jsonld"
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
