<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Element
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Defines a single object or shape within the OMF file. Each shape has a name plus other optional metadata, a geometry that describes a point-set, surface, etc., and a list of attributes that that exist on that geometry. (OMF 2.0-beta.1 JSON index (omf.schema.json, GMG omf-rust); field names kept verbatim; the attributes are separate Attribute entities.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Element:&lt;identifier&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Element'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: The element name. Names should be non-empty and unique. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/name](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/name)
- `description[string]`: Optional element description. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/description](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/description)
- `color[array]`: Optional solid color, as [red, green, blue, alpha], each 0-255. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/color](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/color)
- `metadata[object]`: Arbitrary metadata. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/metadata](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/metadata)
- `geometry[*]`: The geometry of the element: one of PointSet, LineSet, Surface, GridSurface, BlockModel or Composite, with the OMF structure. Large arrays (vertices, triangles, segments, heights, tensor cell sizes, sub-blocks) are not embedded: they stay in Parquet files of the .omf archive and are referenced by filename and item_count. Coordinates are in the project coordinate reference system, relative to the project origin plus the geometry origin. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/geometry](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/geometry)
- `attributes[array]`: List of attributes, if any: the Attribute entities attached to this element, by URN. In OMF they are nested in the element. Model: [https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/attributes](https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/attributes)
- `geometryType[string]`: Not an OMF field (Smart Data Models addition): copy of geometry.type, so that elements can be filtered by geometry kind with NGSI-LD queries (the geometry itself is a JSON literal). Model: [https://smartdatamodels.org/dataModel.OpenMiningFormat/geometryType](https://smartdatamodels.org/dataModel.OpenMiningFormat/geometryType)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `geometry`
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
Element:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Element:<identifier>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Element
      description: NGSI-LD Entity type. It must be equal to 'Element'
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
      description: The element name. Names should be non-empty and unique.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/name
    description:
      type: string
      description: Optional element description.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/description
    color:
      type: array
      items:
        type: integer
        maximum: 255.0
        minimum: 0.0
      maxItems: 4
      minItems: 4
      description: Optional solid color, as [red, green, blue, alpha], each 0-255.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/color
    metadata:
      type: object
      additionalProperties: true
      description: Arbitrary metadata.
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/metadata
    geometry:
      oneOf:
      - origin:
          type: array
          items:
            type: number
          maxItems: 3
          minItems: 3
          description: Origin of the points relative to the project coordinate reference system.
        type:
          type: string
          enum:
          - PointSet
        vertices:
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
          description: Array with Vertex type storing the vertex locations. Add origin and the project origin to get the locations relative to the project coordinate reference system.
      - origin:
          type: array
          items:
            type: number
          maxItems: 3
          minItems: 3
          description: Origin of the lines relative to the project coordinate reference system.
        segments:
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
          description: Array with Segment type storing each segment as a pair of indices into vertices.
        type:
          type: string
          enum:
          - LineSet
        vertices:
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
          description: Array with Vertex type storing the vertex locations. Add origin and the project origin to get the locations relative to the project coordinate reference system.
      - origin:
          type: array
          items:
            type: number
          maxItems: 3
          minItems: 3
          description: Origin of the surface relative to the project coordinate reference system.
        triangles:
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
          description: Array with Triangle type storing each triangle as a triple of indices into vertices. Triangle winding should be counter-clockwise around an outward-pointing normal.
        type:
          type: string
          enum:
          - Surface
        vertices:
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
          description: Array with Vertex type storing the vertex locations. Add origin and the project origin to get the locations relative to the project coordinate reference system.
      - grid:
          oneOf:
          - type: object
            required:
            - count
            - size
            - type
            properties:
              count:
                type: array
                items:
                  type: integer
                  minimum: 0.0
                maxItems: 2
                minItems: 2
                description: The number of cells in the U and V axes. Both must be greater than zero.
              size:
                type: array
                items:
                  type: number
                maxItems: 2
                minItems: 2
                description: The cell size in the U and V axes. Both must be greater than zero.
              type:
                type: string
                enum:
                - Regular
            description: Regularly spaced cells.
          - type: object
            required:
            - type
            - u
            - v
            properties:
              type:
                type: string
                enum:
                - Tensor
              u:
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
                description: Array with Scalar type storing the size of each cell along the U axis. These sizes must be greater than zero.
              v:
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
                description: Array with Scalar type storing the size of each cell along the V axis. These sizes must be greater than zero.
            description: Tensor cells, where each row and column can have a different size.
          description: 2D grid definition, which can be regular or tensor.
        heights:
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
          description: Array with Scalar type storing the offset of each grid vertex from the place. Heights may be positive or negative. Will be absent from flat 2D grids.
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
          description: Position and orientation of the surface.
        type:
          type: string
          enum:
          - GridSurface
      - grid:
          oneOf:
          - type: object
            required:
            - count
            - size
            - type
            properties:
              count:
                type: array
                items:
                  type: integer
                  minimum: 0.0
                maxItems: 3
                minItems: 3
                description: The number of cells in the U, V, and W axes. All must be greater than zero.
              size:
                type: array
                items:
                  type: number
                maxItems: 3
                minItems: 3
                description: The block size in the U and V axes. All must be greater than zero.
              type:
                type: string
                enum:
                - Regular
            description: Regularly spaced cells.
          - type: object
            required:
            - type
            - u
            - v
            - w
            properties:
              type:
                type: string
                enum:
                - Tensor
              u:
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
                description: Array with Scalar type storing the size of each cell along the U axis. These sizes must be greater than zero.
              v:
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
                description: Array with Scalar type storing the size of each cell along the V axis. These sizes must be greater than zero.
              w:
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
                description: Array with Scalar type storing the size of each cell along the W axis. These sizes must be greater than zero.
            description: Tensor cells, where each row, column, and layer can have a different size. All sizes must be greater than zero.
          description: Block sizes.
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
              description: The direction of the U axis of the grid. Must be a unit vector perpendicular to v and 'w'. Default [1, 0, 0].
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
              description: The direction of the V axis of the grid. Must be a unit vector perpendicular to u and 'w'. Default [0, 1, 0].
            w:
              default:
              - 0.0
              - 0.0
              - 1.0
              type: array
              items:
                type: number
              maxItems: 3
              minItems: 3
              description: The direction of the W axis of the grid. Must be a unit vector perpendicular to u and 'v'. Default [0, 0, 1].
          description: Orientation of the block model.
        subblocks:
          anyOf:
          - oneOf:
            - count:
                type: array
                items:
                  type: integer
                  minimum: 0.0
                maxItems: 3
                minItems: 3
                description: The sub-block grid size. Must be greater than zero in all directions. If mode is octree then these must also be powers of two but they don't have to be equal.
              mode:
                anyOf:
                - type: string
                  enum:
                  - Octree
                  - Full
                  description: 'A optional mode for regular sub-blocks. Values: Octree: Sub-blocks form a octree-like inside the parent block. To form this structure, cut the parent block in half in all directions to create eight child blocks. Repeat that cut for some or all of those children, and continue doing that until the limit on sub-block count is reached or until the sub-blocks accurately model the inputs. The sub-block count must be a power of two in each direction. This isn''t strictly an octree because the sub-block count doesn''t have to be the same in all directions. For example you can have count (16, 16, 2) and blocks will stop dividing the the W direction after the first split. Full: Parent blocks are fully divided or not divided at all. Applications reading this mode may choose to merge sub-blocks with matching attributes to reduce the overall number of them.'
                - type: 'null'
                description: If present this further restricts the sub-block layout.
              subblocks:
                type: object
                required:
                - filename
                - item_count
                properties:
                  filename: {}
                  item_count: {}
                description: Array with RegularSubblock type storing the sub-block parent indices and corners relative to the sub-block grid within the parent.
              type:
                type: string
                enum:
                - Regular
            - subblocks:
                type: object
                required:
                - filename
                - item_count
                properties:
                  filename: {}
                  item_count: {}
                description: Array with FreeformSubblock type storing the sub-block parent indices and corners relative to the parent.
              type:
                type: string
                enum:
                - Freeform
            description: Stores sub-blocks of a block model.
          - type: 'null'
          description: Optional sub-blocks, which can be regular or free-form divisions of the parent blocks.
        type:
          type: string
          enum:
          - BlockModel
      - elements:
          type: array
          items:
            type: string
            format: uri
          description: Sub-elements of the composite. In OMF they are nested Element objects; in this model each sub-element is an Element entity and is referenced here by its URN (Smart Data Models adaptation).
        type:
          type: string
          enum:
          - Composite
      description: 'The geometry of the element: one of PointSet, LineSet, Surface, GridSurface, BlockModel or Composite, with the OMF structure. Large arrays (vertices, triangles, segments, heights, tensor cell sizes, sub-blocks) are not embedded: they stay in Parquet files of the .omf archive and are referenced by filename and item_count. Coordinates are in the project coordinate reference system, relative to the project origin plus the geometry origin.'
      x-ngsi:
        type: Property
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/geometry
    attributes:
      type: array
      items:
        type: string
        format: uri
      description: 'List of attributes, if any: the Attribute entities attached to this element, by URN. In OMF they are nested in the element.'
      x-ngsi:
        type: Relationship
        model: https://github.com/gmggroup/omf-rust/blob/main/omf.schema.json#/definitions/Element/properties/attributes
    geometryType:
      type: string
      enum:
      - PointSet
      - LineSet
      - Surface
      - GridSurface
      - BlockModel
      - Composite
      description: 'Not an OMF field (Smart Data Models addition): copy of geometry.type, so that elements can be filtered by geometry kind with NGSI-LD queries (the geometry itself is a JSON literal).'
      x-ngsi:
        type: Property
        model: https://smartdatamodels.org/dataModel.OpenMiningFormat/geometryType
  type: object
  description: Defines a single object or shape within the OMF file. Each shape has a name plus other optional metadata, a geometry that describes a point-set, surface, etc., and a list of attributes that that exist on that geometry. (OMF 2.0-beta.1 JSON index (omf.schema.json, GMG omf-rust); field names kept verbatim; the attributes are separate Attribute entities.)
  required:
  - id
  - type
  - geometry
  - name
  x-version: 0.0.1
  x-model-tags: OMF,OpenMiningFormat,GMG,Mining,Geology,BlockModel,3D
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Element/schema.json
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

#### Element NGSI-v2 key-values Example

Here is an example of a Element in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
  "type": "Element",
  "name": "Regular block model",
  "geometry": {
    "type": "BlockModel",
    "orient": {
      "origin": [
        -1.0,
        -1.0,
        -1.0
      ],
      "u": [
        1.0,
        0.0,
        0.0
      ],
      "v": [
        0.0,
        1.0,
        0.0
      ],
      "w": [
        0.0,
        0.0,
        1.0
      ]
    },
    "grid": {
      "type": "Regular",
      "size": [
        1.0,
        1.0,
        1.0
      ],
      "count": [
        2,
        2,
        2
      ]
    }
  },
  "geometryType": "BlockModel",
  "attributes": [
    "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter"
  ],
  "source": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
}
```

</details>

#### Element NGSI-v2 normalized Example

Here is an example of a Element in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
  "type": "Element",
  "name": {
    "type": "Text",
    "value": "Regular block model"
  },
  "geometry": {
    "type": "StructuredValue",
    "value": {
      "type": "BlockModel",
      "orient": {
        "origin": [
          -1.0,
          -1.0,
          -1.0
        ],
        "u": [
          1.0,
          0.0,
          0.0
        ],
        "v": [
          0.0,
          1.0,
          0.0
        ],
        "w": [
          0.0,
          0.0,
          1.0
        ]
      },
      "grid": {
        "type": "Regular",
        "size": [
          1.0,
          1.0,
          1.0
        ],
        "count": [
          2,
          2,
          2
        ]
      }
    }
  },
  "geometryType": {
    "type": "Text",
    "value": "BlockModel"
  },
  "attributes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter"
    ]
  },
  "source": {
    "type": "Text",
    "value": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
  }
}
```

</details>

#### Element NGSI-LD key-values Example

Here is an example of a Element in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
  "type": "Element",
  "name": "Regular block model",
  "geometry": {
    "type": "BlockModel",
    "orient": {
      "origin": [
        -1.0,
        -1.0,
        -1.0
      ],
      "u": [
        1.0,
        0.0,
        0.0
      ],
      "v": [
        0.0,
        1.0,
        0.0
      ],
      "w": [
        0.0,
        0.0,
        1.0
      ]
    },
    "grid": {
      "type": "Regular",
      "size": [
        1.0,
        1.0,
        1.0
      ],
      "count": [
        2,
        2,
        2
      ]
    }
  },
  "geometryType": "BlockModel",
  "attributes": [
    "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter"
  ],
  "source": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Element/context.jsonld"
  ]
}
```

</details>

#### Element NGSI-LD normalized Example

Here is an example of a Element in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Element:one-of-everything:regular-block-model",
  "type": "Element",
  "name": {
    "type": "Property",
    "value": "Regular block model"
  },
  "geometry": {
    "type": "Property",
    "value": {
      "type": "BlockModel",
      "orient": {
        "origin": [
          -1.0,
          -1.0,
          -1.0
        ],
        "u": [
          1.0,
          0.0,
          0.0
        ],
        "v": [
          0.0,
          1.0,
          0.0
        ],
        "w": [
          0.0,
          0.0,
          1.0
        ]
      },
      "grid": {
        "type": "Regular",
        "size": [
          1.0,
          1.0,
          1.0
        ],
        "count": [
          2,
          2,
          2
        ]
      }
    }
  },
  "geometryType": {
    "type": "Property",
    "value": "BlockModel"
  },
  "attributes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Attribute:one-of-everything:regular-block-model:filter"
    ]
  },
  "source": {
    "type": "Property",
    "value": "OMF 2 reference test file 'One of everything' (tests/one_of_everything.omf.json in github.com/gmggroup/omf-rust, commit 64d3057, MIT licence, Global Mining Guidelines Group): JSON index translated to NGSI entities; array data stays in the Parquet files of the .omf archive."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/open-mining-format/models/Element/context.jsonld"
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
