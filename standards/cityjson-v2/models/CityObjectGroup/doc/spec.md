<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CityObjectGroup
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/cityjson-v2)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://www.cityjson.org/schemas/2.0.2/cityobjects.schema.json#CityObjectGroup. A group of City Objects referenced as `children` (with optional `children_roles` describing each member's role in the group), e.g. a building complex or an aggregation for a specific study. Grouping City Object (references other City Objects as members, not a physical object itself). Typed attributes cross-referenced from the CityGML 3.0 Grouping module (schemas.opengis.net/citygml/), the data model CityJSON's own attributes are informally derived from.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CityObjectGroup'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `class[string]`: Indicates the specific type of the CityObjectGroup. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `function[array]`: Specifies the intended purposes of the CityObjectGroup. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `usage[array]`: Specifies the actual usages of the CityObjectGroup. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `parent[uri]`: Relates to a city object to which the CityObjectGroup belongs. (per the CityGML 3.0 CityObjectGroup module.)
- `genericAttributes[object]`: Open StructuredValue for additional name/value attributes beyond the typed properties above, per CityGML 3.0's own formal generic-attribute extension mechanism (generics.xsd: CodeAttribute, StringAttribute, DoubleAttribute, IntAttribute, DateAttribute, UriAttribute, MeasureAttribute, GenericAttributeSet). Not schema-validated by this candidate; use the typed properties above where one exists.
- `geographicalExtent[array]`: Bounding box of the City Object as [minx, miny, minz, maxx, maxy, maxz], per the source CityJSON schema's shared _AbstractCityObject.geographicalExtent.
- `parents[array]`: IDs of the parent City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.parents.
- `children[array]`: IDs of the child City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.children.
- `children_roles[array]`: The role of each of the CityObjectGroup's members (positionally aligned with `children`), per the source schema. A null entry means no role is given for that member.
- `geometryLoD0[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 0 (covers source `lod` values 0 and 0.0-0.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD1[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 1 (covers source `lod` values 1 and 1.0-1.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD2[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 2 (covers source `lod` values 2 and 2.0-2.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD3[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 3 (covers source `lod` values 3 and 3.0-3.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `children`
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
CityObjectGroup:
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
      - CityObjectGroup
      description: NGSI-LD Entity type. It must be equal to 'CityObjectGroup'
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
    class:
      type: string
      description: Indicates the specific type of the CityObjectGroup. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    function:
      type: array
      items:
        type: string
      description: Specifies the intended purposes of the CityObjectGroup. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    usage:
      type: array
      items:
        type: string
      description: Specifies the actual usages of the CityObjectGroup. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    parent:
      type: string
      format: uri
      description: Relates to a city object to which the CityObjectGroup belongs. (per the CityGML 3.0 CityObjectGroup module.)
      x-ngsi:
        type: Relationship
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
    children_roles:
      type: array
      items:
        type:
        - string
        - 'null'
      description: The role of each of the CityObjectGroup's members (positionally aligned with `children`), per the source schema. A null entry means no role is given for that member.
      x-ngsi:
        type: Property
    geometryLoD0:
      type: object
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 0 (covers source `lod` values 0 and 0.0-0.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 1 (covers source `lod` values 1 and 1.0-1.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 2 (covers source `lod` values 2 and 2.0-2.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this CityObjectGroup at major Level of Detail 3 (covers source `lod` values 3 and 3.0-3.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
  description: https://www.cityjson.org/schemas/2.0.2/cityobjects.schema.json#CityObjectGroup. A group of City Objects referenced as `children` (with optional `children_roles` describing each member's role in the group), e.g. a building complex or an aggregation for a specific study. Grouping City Object (references other City Objects as members, not a physical object itself). Typed attributes cross-referenced from the CityGML 3.0 Grouping module (schemas.opengis.net/citygml/), the data model CityJSON's own attributes are informally derived from.
  required:
  - id
  - type
  - children
  x-version: 0.0.1
  x-model-tags: CityJSON,Grouping
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/CityObjectGroup/schema.json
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

#### CityObjectGroup NGSI-v2 key-values Example

Here is an example of a CityObjectGroup in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityObjectGroup:001",
  "type": "CityObjectGroup",
  "dateCreated": "2026-08-28T10:00:00Z",
  "dateModified": "2026-08-28T10:00:00Z",
  "source": "https://github.com/cityjson/specs ; attributes cross-referenced from https://schemas.opengis.net/citygml/",
  "dataProvider": "CityJSON community (cityjson.org) / OGC CityGML 3.0",
  "class": "1000",
  "function": [
    "residential"
  ],
  "usage": [
    "residential"
  ],
  "parent": "urn:ngsi-ld:Building:001",
  "geographicalExtent": [
    4.3503,
    52.0203,
    0.0,
    4.3513,
    52.0211,
    10.0
  ],
  "children": [
    "urn:ngsi-ld:Building:001",
    "urn:ngsi-ld:Building:002"
  ],
  "children_roles": [
    "main building",
    null
  ],
  "geometryLoD1": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            4.3503,
            52.020300000000006,
            0.0
          ],
          [
            4.3513,
            52.020300000000006,
            0.0
          ],
          [
            4.3513,
            52.021100000000004,
            3.0
          ],
          [
            4.3503,
            52.021100000000004,
            3.0
          ],
          [
            4.3503,
            52.020300000000006,
            0.0
          ]
        ]
      ]
    ]
  }
}
```

</details>

#### CityObjectGroup NGSI-v2 normalized Example

Here is an example of a CityObjectGroup in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityObjectGroup:001",
  "type": "CityObjectGroup",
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
  "parent": {
    "type": "URL",
    "value": "urn:ngsi-ld:Building:001"
  },
  "geographicalExtent": {
    "type": "StructuredValue",
    "value": [
      4.3503,
      52.0203,
      0.0,
      4.3513,
      52.0211,
      10.0
    ]
  },
  "children": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Building:001",
      "urn:ngsi-ld:Building:002"
    ]
  },
  "children_roles": {
    "type": "StructuredValue",
    "value": [
      "main building",
      null
    ]
  },
  "geometryLoD1": {
    "type": "StructuredValue",
    "value": {
      "type": "MultiPolygon",
      "coordinates": [
        [
          [
            [
              4.3503,
              52.020300000000006,
              0.0
            ],
            [
              4.3513,
              52.020300000000006,
              0.0
            ],
            [
              4.3513,
              52.021100000000004,
              3.0
            ],
            [
              4.3503,
              52.021100000000004,
              3.0
            ],
            [
              4.3503,
              52.020300000000006,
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

#### CityObjectGroup NGSI-LD key-values Example

Here is an example of a CityObjectGroup in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityObjectGroup:001",
  "type": "CityObjectGroup",
  "dateCreated": "2026-08-28T10:00:00Z",
  "dateModified": "2026-08-28T10:00:00Z",
  "source": "https://github.com/cityjson/specs ; attributes cross-referenced from https://schemas.opengis.net/citygml/",
  "dataProvider": "CityJSON community (cityjson.org) / OGC CityGML 3.0",
  "class": "1000",
  "function": [
    "residential"
  ],
  "usage": [
    "residential"
  ],
  "parent": "urn:ngsi-ld:Building:001",
  "geographicalExtent": [
    4.3503,
    52.0203,
    0.0,
    4.3513,
    52.0211,
    10.0
  ],
  "children": [
    "urn:ngsi-ld:Building:001",
    "urn:ngsi-ld:Building:002"
  ],
  "children_roles": [
    "main building",
    null
  ],
  "geometryLoD1": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            4.3503,
            52.020300000000006,
            0.0
          ],
          [
            4.3513,
            52.020300000000006,
            0.0
          ],
          [
            4.3513,
            52.021100000000004,
            3.0
          ],
          [
            4.3503,
            52.021100000000004,
            3.0
          ],
          [
            4.3503,
            52.020300000000006,
            0.0
          ]
        ]
      ]
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/CityObjectGroup/context.jsonld"
  ]
}
```

</details>

#### CityObjectGroup NGSI-LD normalized Example

Here is an example of a CityObjectGroup in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityObjectGroup:001",
  "type": "CityObjectGroup",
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
  "parent": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Building:001"
  },
  "geographicalExtent": {
    "type": "Property",
    "value": [
      4.3503,
      52.0203,
      0.0,
      4.3513,
      52.0211,
      10.0
    ]
  },
  "children": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Building:001",
      "urn:ngsi-ld:Building:002"
    ]
  },
  "children_roles": {
    "type": "Property",
    "value": [
      "main building",
      null
    ]
  },
  "geometryLoD1": {
    "type": "Property",
    "value": {
      "type": "MultiPolygon",
      "coordinates": [
        [
          [
            [
              4.3503,
              52.020300000000006,
              0.0
            ],
            [
              4.3513,
              52.020300000000006,
              0.0
            ],
            [
              4.3513,
              52.021100000000004,
              3.0
            ],
            [
              4.3503,
              52.021100000000004,
              3.0
            ],
            [
              4.3503,
              52.020300000000006,
              0.0
            ]
          ]
        ]
      ]
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/CityObjectGroup/context.jsonld"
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
