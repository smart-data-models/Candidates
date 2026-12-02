<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BuildingConstructiveElement
===================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/cityjson-v2)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://www.cityjson.org/schemas/2.0.2/cityobjects.schema.json#BuildingConstructiveElement. A structural element of a Building, e.g. a wall, floor slab, or column, modeled as its own City Object. Part of the Building family of City Objects. Typed attributes cross-referenced from the CityGML 3.0 Building module (schemas.opengis.net/citygml/), the data model CityJSON's own attributes are informally derived from.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BuildingConstructiveElement'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isStructuralElement[boolean]`: Indicates whether the constructive element is essential from a structural point of view. A structural element cannot be omitted without collapsing of the construction. Examples are pylons and anchorages of bridges.
- `class[string]`: Indicates the specific type of the BuildingConstructiveElement. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `function[array]`: Specifies the intended purposes of the BuildingConstructiveElement. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `usage[array]`: Specifies the actual uses of the BuildingConstructiveElement. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `genericAttributes[object]`: Open StructuredValue for additional name/value attributes beyond the typed properties above, per CityGML 3.0's own formal generic-attribute extension mechanism (generics.xsd: CodeAttribute, StringAttribute, DoubleAttribute, IntAttribute, DateAttribute, UriAttribute, MeasureAttribute, GenericAttributeSet). Not schema-validated by this candidate; use the typed properties above where one exists.
- `geographicalExtent[array]`: Bounding box of the City Object as [minx, miny, minz, maxx, maxy, maxz], per the source CityJSON schema's shared _AbstractCityObject.geographicalExtent.
- `parents[array]`: IDs of the parent City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.parents.
- `children[array]`: IDs of the child City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.children.
- `geometryLoD0[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 0 (covers source `lod` values 0 and 0.0-0.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates. Note: this type also allows GeometryInstance (reused geometry templates) in the source schema; template-referenced geometry is not flattened into these GeoProperties in this pass.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD1[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 1 (covers source `lod` values 1 and 1.0-1.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD2[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 2 (covers source `lod` values 2 and 2.0-2.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD3[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 3 (covers source `lod` values 3 and 3.0-3.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `parents`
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
BuildingConstructiveElement:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - BuildingConstructiveElement
      description: NGSI-LD Entity type. It must be equal to 'BuildingConstructiveElement'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    isStructuralElement:
      type: boolean
      description: Indicates whether the constructive element is essential from a structural point of view. A structural element cannot be omitted without collapsing of the construction. Examples are pylons and anchorages of bridges.
      x-ngsi:
        type: Property
    class:
      type: string
      description: Indicates the specific type of the BuildingConstructiveElement. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    function:
      type: array
      items:
        type: string
      description: Specifies the intended purposes of the BuildingConstructiveElement. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    usage:
      type: array
      items:
        type: string
      description: Specifies the actual uses of the BuildingConstructiveElement. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    genericAttributes:
      type: object
      description: 'Open StructuredValue for additional name/value attributes beyond the typed properties above, per CityGML 3.0''s own formal generic-attribute extension mechanism (generics.xsd: CodeAttribute, StringAttribute, DoubleAttribute, IntAttribute, DateAttribute, UriAttribute, MeasureAttribute, GenericAttributeSet). Not schema-validated by this candidate; use the typed properties above where one exists.'
      x-ngsi:
        type: Property
    geographicalExtent:
      type: array
      items:
        type: number
      minItems: 6
      maxItems: 6
      description: Bounding box of the City Object as [minx, miny, minz, maxx, maxy, maxz], per the source CityJSON schema's shared _AbstractCityObject.geographicalExtent.
      x-ngsi:
        type: Property
    parents:
      type: array
      items:
        type: string
        format: uri
      description: IDs of the parent City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.parents.
      x-ngsi:
        type: Relationship
    children:
      type: array
      items:
        type: string
        format: uri
      description: IDs of the child City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.children.
      x-ngsi:
        type: Relationship
    geometryLoD0:
      type: object
      description: 'Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 0 (covers source `lod` values 0 and 0.0-0.3), flattened from CityJSON''s native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates. Note: this type also allows GeometryInstance (reused geometry templates) in the source schema; template-referenced geometry is not flattened into these GeoProperties in this pass.'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
    geometryLoD1:
      type: object
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 1 (covers source `lod` values 1 and 1.0-1.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
    geometryLoD2:
      type: object
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 2 (covers source `lod` values 2 and 2.0-2.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
    geometryLoD3:
      type: object
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this BuildingConstructiveElement at major Level of Detail 3 (covers source `lod` values 3 and 3.0-3.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
  type: object
  description: https://www.cityjson.org/schemas/2.0.2/cityobjects.schema.json#BuildingConstructiveElement. A structural element of a Building, e.g. a wall, floor slab, or column, modeled as its own City Object. Part of the Building family of City Objects. Typed attributes cross-referenced from the CityGML 3.0 Building module (schemas.opengis.net/citygml/), the data model CityJSON's own attributes are informally derived from.
  required:
  - id
  - type
  - parents
  x-version: 0.0.1
  x-model-tags: CityJSON,Building
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/BuildingConstructiveElement/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/cityjson-v2
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### BuildingConstructiveElement NGSI-v2 key-values Example

Here is an example of a BuildingConstructiveElement in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BuildingConstructiveElement:001",
  "type": "BuildingConstructiveElement",
  "dateCreated": "2026-08-28T10:00:00Z",
  "dateModified": "2026-08-28T10:00:00Z",
  "source": "https://github.com/cityjson/specs ; attributes cross-referenced from https://schemas.opengis.net/citygml/",
  "dataProvider": "CityJSON community (cityjson.org) / OGC CityGML 3.0",
  "isStructuralElement": true,
  "class": "1000",
  "function": [
    "residential"
  ],
  "usage": [
    "residential"
  ],
  "geographicalExtent": [
    4.3518,
    52.0218,
    0.0,
    4.3528,
    52.0226,
    10.0
  ],
  "parents": [
    "urn:ngsi-ld:Building:001"
  ],
  "geometryLoD2": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            4.3518,
            52.021800000000006,
            0.0
          ],
          [
            4.3528,
            52.021800000000006,
            0.0
          ],
          [
            4.3528,
            52.022600000000004,
            3.0
          ],
          [
            4.3518,
            52.022600000000004,
            3.0
          ],
          [
            4.3518,
            52.021800000000006,
            0.0
          ]
        ]
      ]
    ]
  }
}
```

</details>

#### BuildingConstructiveElement NGSI-v2 normalized Example

Here is an example of a BuildingConstructiveElement in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BuildingConstructiveElement:001",
  "type": "BuildingConstructiveElement",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-28T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-08-28T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/cityjson/specs ; attributes cross-referenced from https://schemas.opengis.net/citygml/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "CityJSON community (cityjson.org) / OGC CityGML 3.0"
  },
  "isStructuralElement": {
    "type": "Boolean",
    "value": true
  },
  "class": {
    "type": "Text",
    "value": "1000"
  },
  "function": {
    "type": "StructuredValue",
    "value": [
      "residential"
    ]
  },
  "usage": {
    "type": "StructuredValue",
    "value": [
      "residential"
    ]
  },
  "geographicalExtent": {
    "type": "StructuredValue",
    "value": [
      4.3518,
      52.0218,
      0.0,
      4.3528,
      52.0226,
      10.0
    ]
  },
  "parents": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Building:001"
    ]
  },
  "geometryLoD2": {
    "type": "StructuredValue",
    "value": {
      "type": "MultiPolygon",
      "coordinates": [
        [
          [
            [
              4.3518,
              52.021800000000006,
              0.0
            ],
            [
              4.3528,
              52.021800000000006,
              0.0
            ],
            [
              4.3528,
              52.022600000000004,
              3.0
            ],
            [
              4.3518,
              52.022600000000004,
              3.0
            ],
            [
              4.3518,
              52.021800000000006,
              0.0
            ]
          ]
        ]
      ]
    }
  }
}
```

</details>

#### BuildingConstructiveElement NGSI-LD key-values Example

Here is an example of a BuildingConstructiveElement in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BuildingConstructiveElement:001",
  "type": "BuildingConstructiveElement",
  "dateCreated": "2026-08-28T10:00:00Z",
  "dateModified": "2026-08-28T10:00:00Z",
  "source": "https://github.com/cityjson/specs ; attributes cross-referenced from https://schemas.opengis.net/citygml/",
  "dataProvider": "CityJSON community (cityjson.org) / OGC CityGML 3.0",
  "isStructuralElement": true,
  "class": "1000",
  "function": [
    "residential"
  ],
  "usage": [
    "residential"
  ],
  "geographicalExtent": [
    4.3518,
    52.0218,
    0.0,
    4.3528,
    52.0226,
    10.0
  ],
  "parents": [
    "urn:ngsi-ld:Building:001"
  ],
  "geometryLoD2": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            4.3518,
            52.021800000000006,
            0.0
          ],
          [
            4.3528,
            52.021800000000006,
            0.0
          ],
          [
            4.3528,
            52.022600000000004,
            3.0
          ],
          [
            4.3518,
            52.022600000000004,
            3.0
          ],
          [
            4.3518,
            52.021800000000006,
            0.0
          ]
        ]
      ]
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/BuildingConstructiveElement/context.jsonld"
  ]
}
```

</details>

#### BuildingConstructiveElement NGSI-LD normalized Example

Here is an example of a BuildingConstructiveElement in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BuildingConstructiveElement:001",
  "type": "BuildingConstructiveElement",
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-28T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-08-28T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/cityjson/specs ; attributes cross-referenced from https://schemas.opengis.net/citygml/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "CityJSON community (cityjson.org) / OGC CityGML 3.0"
  },
  "isStructuralElement": {
    "type": "Property",
    "value": true
  },
  "class": {
    "type": "Property",
    "value": "1000"
  },
  "function": {
    "type": "Property",
    "value": [
      "residential"
    ]
  },
  "usage": {
    "type": "Property",
    "value": [
      "residential"
    ]
  },
  "geographicalExtent": {
    "type": "Property",
    "value": [
      4.3518,
      52.0218,
      0.0,
      4.3528,
      52.0226,
      10.0
    ]
  },
  "parents": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Building:001"
    ]
  },
  "geometryLoD2": {
    "type": "Property",
    "value": {
      "type": "MultiPolygon",
      "coordinates": [
        [
          [
            [
              4.3518,
              52.021800000000006,
              0.0
            ],
            [
              4.3528,
              52.021800000000006,
              0.0
            ],
            [
              4.3528,
              52.022600000000004,
              3.0
            ],
            [
              4.3518,
              52.022600000000004,
              3.0
            ],
            [
              4.3518,
              52.021800000000006,
              0.0
            ]
          ]
        ]
      ]
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/BuildingConstructiveElement/context.jsonld"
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
