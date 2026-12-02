<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Attribute
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Describes data attached to an Element. Each Element can have zero or more attributes, each attached to different parts of the element and each containing different types of data. On a set of points, one attribute might contain gold assay results and another rock-type classifications. (OMF 2.0-beta.1 JSON index (omf.schema.json, GMG omf-rust); field names kept verbatim; OMF 'location' renamed omfLocation.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Attribute:&lt;identifier&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Attribute'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Attribute name. Should be unique within the containing element. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/name](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/name)
- `description[string]`: Optional attribute description. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/description](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/description)
- `units[string]`: Optional unit of the attribute data, default empty. OMF does not currently attempt to standardize the strings you can use here, but our recommendations are: Use full names, so kilometers rather than km. The abbreviations for non-metric units aren't consistent and complex units can be confusing. Use plurals, so feet rather than foot. Avoid ambiguity, so long tons rather than just tons. Accept American and British spellings, so meter and metre are the same. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/units](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/units)
- `metadata[object]`: Attribute metadata. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/metadata](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/metadata)
- `data[*]`: The attribute data: Number, Vector, Text, Category, Boolean, Color, MappedTexture or ProjectedTexture, with the OMF structure. The values themselves stay in Parquet (or PNG/JPEG) files of the .omf archive and are referenced by filename and item_count. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/data](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/data)
- `omfLocation[string]`: Selects which part of the element the attribute is attached to. See the documentation for each Geometry variant for a list of what locations are valid. Values: Vertices: The attribute contains one value for each point, vertex, or block corner. Primitives: The attribute contains one value for each line segment, triangle, or block. For sub-blocked block models that means parent blocks. Subblocks: The attribute contains one value for each sub-block in a block model. Elements: The attribute contains one value for each sub-element in a Composite. Projected: Used by projected texture attributes. The texture is projected onto the element Categories: Used for category sub-attributes. The attribute contains one value for each category. (OMF field 'location', renamed omfLocation because location is reserved in NGSI-LD for the GeoProperty.). Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/location](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/location)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `data`
- `id`
- `name`
- `omfLocation`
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
Attribute:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Attribute:<identifier>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Attribute
      description: NGSI-LD Entity type. It must be equal to 'Attribute'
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
      description: Attribute name. Should be unique within the containing element.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/name
    description:
      type: string
      description: Optional attribute description.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/description
    units:
      type: string
      description: 'Optional unit of the attribute data, default empty. OMF does not currently attempt to standardize the strings you can use here, but our recommendations are: Use full names, so kilometers rather than km. The abbreviations for non-metric units aren''t consistent and complex units can be confusing. Use plurals, so feet rather than foot. Avoid ambiguity, so long tons rather than just tons. Accept American and British spellings, so meter and metre are the same.'
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/units
    metadata:
      type: object
      additionalProperties: true
      description: Attribute metadata.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/metadata
    data:
      oneOf:
      - colormap:
          anyOf:
          - oneOf:
            - gradient:
                type: object
                required:
                - filename
                - item_count
                properties:
                  filename: {}
                  item_count: {}
                description: Array with Gradient type storing the smooth color gradient.
              range:
                anyOf:
                - type: object
                  required:
                  - max
                  - min
                  properties:
                    max:
                      type: number
                    min:
                      type: number
                - type: object
                  required:
                  - max
                  - min
                  properties:
                    max:
                      type: integer
                    min:
                      type: integer
                - type: object
                  required:
                  - max
                  - min
                  properties:
                    max:
                      type: string
                      format: date
                    min:
                      type: string
                      format: date
                - type: object
                  required:
                  - max
                  - min
                  properties:
                    max:
                      type: string
                      format: date-time
                    min:
                      type: string
                      format: date-time
                description: Value range.
              type:
                type: string
                enum:
                - Continuous
            - boundaries:
                type: object
                required:
                - filename
                - item_count
                properties:
                  filename: {}
                  item_count: {}
                description: Array with Boundary type storing the smooth color gradient, containing the value and inclusiveness of each boundary. Values must increase along the array. Boundary values type should match the type of the number array.
              gradient:
                type: object
                required:
                - filename
                - item_count
                properties:
                  filename: {}
                  item_count: {}
                description: Array with Gradient type storing the colors of the discrete ranges. Length must be one more than boundaries, with the extra color used for values above the last boundary.
              type:
                type: string
                enum:
                - Discrete
            description: Describes a mapping of floating-point value to colors.
          - type: 'null'
          description: Optional colormap. If absent then the importing application should invent one. Make sure the colormap uses the same number type as values.
        type:
          type: string
          enum:
          - Number
        values:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Number type storing the attribute values.
      - type:
          type: string
          enum:
          - Vector
        values:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Vector type storing the attribute values.
      - type:
          type: string
          enum:
          - Text
        values:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Text type storing the attribute values.
      - attributes:
          type: array
          items:
            type: string
            format: uri
          description: Additional attributes that use the same indices. This could be used to store the density of rock types in a lithology attribute for example. The location field of these attributes must be Categories. They must have the same length as names. In OMF they are nested Attribute objects; in this model each sub-attribute is an Attribute entity and is referenced here by its URN (Smart Data Models adaptation).
        gradient:
          anyOf:
          - type: object
            required:
            - filename
            - item_count
            properties:
              filename:
                type: string
                description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
              item_count:
                type: integer
                minimum: 0.0
                description: Number of items in the array (0 for images).
            description: Reference to an array or image file stored inside the .omf ZIP archive (Apache Parquet for arrays, PNG or JPEG for images). The array data itself is not carried by this model.
          - type: 'null'
          description: Optional array with Gradient type storing category colors. If present, must be the same length as names. If absent then the importing application should invent colors.
        names:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Name type storing category names.
        type:
          type: string
          enum:
          - Category
        values:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Index type storing the category indices. Values are indices into the names array, colors array, and any sub-attributes, and must be within range for them.
      - type:
          type: string
          enum:
          - Boolean
        values:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Boolean type storing the attribute values. These values may be true, false, or null. Applications that don't support three-valued logic may treat null as false.
      - type:
          type: string
          enum:
          - Color
        values:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Color type storing the attribute values. Null values may be replaced by the element color, or a default color as the application prefers.
      - image:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Image type storing the texture image.
        texcoords:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Texcoord type storing the UV texture coordinates. Each item is a normalized (U, V) pair. For values outside [0, 1] the texture wraps.
        type:
          type: string
          enum:
          - MappedTexture
      - height:
          type: number
          description: Height of the image projection in space.
        image:
          type: object
          required:
          - filename
          - item_count
          properties:
            filename:
              type: string
              description: Name of the Parquet, PNG or JPEG file inside the OMF archive.
            item_count:
              type: integer
              minimum: 0.0
              description: Number of items in the array (0 for images).
          description: Array with Image type storing the texture image.
        orient:
          type: object
          required:
          - origin
          properties:
            origin:
              type: array
              items:
                type: number
              maxItems: 3
              minItems: 3
              description: Origin point relative to the project origin and coordinate reference.
            u:
              default:
              - 1.0
              - 0.0
              - 0.0
              type: array
              items:
                type: number
              maxItems: 3
              minItems: 3
              description: The direction of the U axis of the plane. Must be a unit vector. Default [1, 0, 0]. Must also be perpendicular to the 'v' in grid surfaces.
            v:
              default:
              - 0.0
              - 1.0
              - 0.0
              type: array
              items:
                type: number
              maxItems: 3
              minItems: 3
              description: The direction of the V axis of the plane. Must be a unit vector. Default [0, 1, 0]. Must also be perpendicular to the 'u' in grid surfaces.
          description: Orientation of the image.
        type:
          type: string
          enum:
          - ProjectedTexture
        width:
          type: number
          description: Width of the image projection in space.
      description: 'The attribute data: Number, Vector, Text, Category, Boolean, Color, MappedTexture or ProjectedTexture, with the OMF structure. The values themselves stay in Parquet (or PNG/JPEG) files of the .omf archive and are referenced by filename and item_count.'
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/data
    omfLocation:
      type: string
      enum:
      - Vertices
      - Primitives
      - Subblocks
      - Elements
      - Projected
      - Categories
      description: 'Selects which part of the element the attribute is attached to. See the documentation for each Geometry variant for a list of what locations are valid. Values: Vertices: The attribute contains one value for each point, vertex, or block corner. Primitives: The attribute contains one value for each line segment, triangle, or block. For sub-blocked block models that means parent blocks. Subblocks: The attribute contains one value for each sub-block in a block model. Elements: The attribute contains one value for each sub-element in a Composite. Projected: Used by projected texture attributes. The texture is projected onto the element Categories: Used for category sub-attributes. The attribute contains one value for each category. (OMF field ''location'', renamed omfLocation because location is reserved in NGSI-LD for the GeoProperty.)'
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Attribute/properties/location
  type: object
  description: Describes data attached to an Element. Each Element can have zero or more attributes, each attached to different parts of the element and each containing different types of data. On a set of points, one attribute might contain gold assay results and another rock-type classifications. (OMF 2.0-beta.1 JSON index (omf.schema.json, GMG omf-rust); field names kept verbatim; OMF 'location' renamed omfLocation.)
  required:
  - id
  - type
  - data
  - omfLocation
  - name
  x-version: 0.0.1
  x-model-tags: OMF,OpenMiningFormat,GMG,Mining,Geology,BlockModel,3D
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Attribute/schema.json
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

#### Attribute NGSI-v2 key-values Example

Here is an example of a Attribute in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter",
  "type": "Attribute",
  "name": "Filter",
  "omfLocation": "Primitives",
  "data": {
    "type": "Boolean",
    "values": {
      "filename": "21.parquet",
      "item_count": 8
    }
  },
  "source": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
}
```

</details>

#### Attribute NGSI-v2 normalized Example

Here is an example of a Attribute in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter",
  "type": "Attribute",
  "name": {
    "type": "Text",
    "value": "Filter"
  },
  "omfLocation": {
    "type": "Text",
    "value": "Primitives"
  },
  "data": {
    "type": "StructuredValue",
    "value": {
      "type": "Boolean",
      "values": {
        "filename": "21.parquet",
        "item_count": 8
      }
    }
  },
  "source": {
    "type": "Text",
    "value": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
  }
}
```

</details>

#### Attribute NGSI-LD key-values Example

Here is an example of a Attribute in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter",
  "type": "Attribute",
  "name": "Filter",
  "omfLocation": "Primitives",
  "data": {
    "type": "Boolean",
    "values": {
      "filename": "21.parquet",
      "item_count": 8
    }
  },
  "source": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Attribute/context.jsonld"
  ]
}
```

</details>

#### Attribute NGSI-LD normalized Example

Here is an example of a Attribute in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter",
  "type": "Attribute",
  "name": {
    "type": "Property",
    "value": "Filter"
  },
  "omfLocation": {
    "type": "Property",
    "value": "Primitives"
  },
  "data": {
    "type": "Property",
    "value": {
      "type": "Boolean",
      "values": {
        "filename": "21.parquet",
        "item_count": 8
      }
    }
  },
  "source": {
    "type": "Property",
    "value": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Attribute/context.jsonld"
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
