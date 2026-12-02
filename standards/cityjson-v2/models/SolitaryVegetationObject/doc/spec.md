<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SolitaryVegetationObject
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/cityjson-v2)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://www.cityjson.org/schemas/2.0.2/cityobjects.schema.json#SolitaryVegetationObject. A single, individually modeled vegetation object, e.g. one tree. Vegetation-related City Object. Typed attributes cross-referenced from the CityGML 3.0 Vegetation module (schemas.opengis.net/citygml/), the data model CityJSON's own attributes are informally derived from.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SolitaryVegetationObject'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `class[string]`: Indicates the specific type of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `function[array]`: Specifies the intended purposes of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `usage[array]`: Specifies the actual uses of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `species[string]`: Indicates the botanical name of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
- `height[number]`: Distance between the highest point of the vegetation object and the lowest point of the terrain at the bottom of the object. (metres)
- `trunkDiameter[number]`: Specifies the diameter of the SolitaryCityObject's trunk. (metres)
- `crownDiameter[number]`: Specifies the diameter of the SolitaryCityObject's crown. (metres)
- `rootBallDiameter[number]`: Specifies the diameter of the SolitaryCityObject's root ball. (metres)
- `maxRootBallDepth[number]`: Specifies the vertical distance between the lowest point of the SolitaryVegetationObject's root ball and the terrain surface. (metres)
- `genericAttributes[object]`: Open StructuredValue for additional name/value attributes beyond the typed properties above, per CityGML 3.0's own formal generic-attribute extension mechanism (generics.xsd: CodeAttribute, StringAttribute, DoubleAttribute, IntAttribute, DateAttribute, UriAttribute, MeasureAttribute, GenericAttributeSet). Not schema-validated by this candidate; use the typed properties above where one exists.
- `geographicalExtent[array]`: Bounding box of the City Object as [minx, miny, minz, maxx, maxy, maxz], per the source CityJSON schema's shared _AbstractCityObject.geographicalExtent.
- `parents[array]`: IDs of the parent City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.parents.
- `children[array]`: IDs of the child City Object(s) in the same dataset, per the source CityJSON schema's shared _AbstractCityObject.children.
- `geometryLoD0[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 0 (covers source `lod` values 0 and 0.0-0.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates. Note: this type also allows GeometryInstance (reused geometry templates) in the source schema; template-referenced geometry is not flattened into these GeoProperties in this pass.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD1[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 1 (covers source `lod` values 1 and 1.0-1.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD2[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 2 (covers source `lod` values 2 and 2.0-2.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
- `geometryLoD3[object]`: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 3 (covers source `lod` values 3 and 3.0-3.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
  - `type[string]`
  - `coordinates[array]`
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
SolitaryVegetationObject:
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
      - SolitaryVegetationObject
      description: NGSI-LD Entity type. It must be equal to 'SolitaryVegetationObject'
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
      description: Indicates the specific type of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    function:
      type: array
      items:
        type: string
      description: Specifies the intended purposes of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    usage:
      type: array
      items:
        type: string
      description: Specifies the actual uses of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    species:
      type: string
      description: Indicates the botanical name of the SolitaryVegetationObject. Coded value, typically drawn from an OGC CityGML code list (not resolved to a closed enum in this pass).
      x-ngsi:
        type: Property
    height:
      type: number
      description: Distance between the highest point of the vegetation object and the lowest point of the terrain at the bottom of the object. (metres)
      x-ngsi:
        type: Property
    trunkDiameter:
      type: number
      description: Specifies the diameter of the SolitaryCityObject's trunk. (metres)
      x-ngsi:
        type: Property
    crownDiameter:
      type: number
      description: Specifies the diameter of the SolitaryCityObject's crown. (metres)
      x-ngsi:
        type: Property
    rootBallDiameter:
      type: number
      description: Specifies the diameter of the SolitaryCityObject's root ball. (metres)
      x-ngsi:
        type: Property
    maxRootBallDepth:
      type: number
      description: Specifies the vertical distance between the lowest point of the SolitaryVegetationObject's root ball and the terrain surface. (metres)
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
      description: 'Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 0 (covers source `lod` values 0 and 0.0-0.3), flattened from CityJSON''s native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates. Note: this type also allows GeometryInstance (reused geometry templates) in the source schema; template-referenced geometry is not flattened into these GeoProperties in this pass.'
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
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 1 (covers source `lod` values 1 and 1.0-1.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 2 (covers source `lod` values 2 and 2.0-2.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
      description: Dereferenced GeoJSON geometry (MultiPoint, MultiLineString, MultiPolygon) for this SolitaryVegetationObject at major Level of Detail 3 (covers source `lod` values 3 and 3.0-3.3), flattened from CityJSON's native shared-vertex-array + boundary-index representation. Optional; present only if the source CityJSON file provides a Geometry entry at this LoD for this object. Surface `semantics`, `material`, and `texture` are not carried into this GeoProperty -- only boundary coordinates.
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
  description: https://www.cityjson.org/schemas/2.0.2/cityobjects.schema.json#SolitaryVegetationObject. A single, individually modeled vegetation object, e.g. one tree. Vegetation-related City Object. Typed attributes cross-referenced from the CityGML 3.0 Vegetation module (schemas.opengis.net/citygml/), the data model CityJSON's own attributes are informally derived from.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: CityJSON,Vegetation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/SolitaryVegetationObject/schema.json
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

#### SolitaryVegetationObject NGSI-v2 key-values Example

Here is an example of a SolitaryVegetationObject in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SolitaryVegetationObject:001",
  "type": "SolitaryVegetationObject",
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
  "species": "Tilia platyphyllos",
  "height": 12.0,
  "trunkDiameter": 0.4,
  "crownDiameter": 6.0,
  "rootBallDiameter": 1.2,
  "maxRootBallDepth": 0.8,
  "geographicalExtent": [
    4.3542,
    52.0242,
    0.0,
    4.3552,
    52.025,
    10.0
  ],
  "geometryLoD1": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            4.3542,
            52.0242,
            0.0
          ],
          [
            4.3552,
            52.0242,
            0.0
          ],
          [
            4.3552,
            52.025,
            3.0
          ],
          [
            4.3542,
            52.025,
            3.0
          ],
          [
            4.3542,
            52.0242,
            0.0
          ]
        ]
      ]
    ]
  }
}
```

</details>

#### SolitaryVegetationObject NGSI-v2 normalized Example

Here is an example of a SolitaryVegetationObject in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SolitaryVegetationObject:001",
  "type": "SolitaryVegetationObject",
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
  "species": {
    "type": "Text",
    "value": "Tilia platyphyllos"
  },
  "height": {
    "type": "Number",
    "value": 12.0
  },
  "trunkDiameter": {
    "type": "Number",
    "value": 0.4
  },
  "crownDiameter": {
    "type": "Number",
    "value": 6.0
  },
  "rootBallDiameter": {
    "type": "Number",
    "value": 1.2
  },
  "maxRootBallDepth": {
    "type": "Number",
    "value": 0.8
  },
  "geographicalExtent": {
    "type": "StructuredValue",
    "value": [
      4.3542,
      52.0242,
      0.0,
      4.3552,
      52.025,
      10.0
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
              4.3542,
              52.0242,
              0.0
            ],
            [
              4.3552,
              52.0242,
              0.0
            ],
            [
              4.3552,
              52.025,
              3.0
            ],
            [
              4.3542,
              52.025,
              3.0
            ],
            [
              4.3542,
              52.0242,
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

#### SolitaryVegetationObject NGSI-LD key-values Example

Here is an example of a SolitaryVegetationObject in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SolitaryVegetationObject:001",
  "type": "SolitaryVegetationObject",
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
  "species": "Tilia platyphyllos",
  "height": 12.0,
  "trunkDiameter": 0.4,
  "crownDiameter": 6.0,
  "rootBallDiameter": 1.2,
  "maxRootBallDepth": 0.8,
  "geographicalExtent": [
    4.3542,
    52.0242,
    0.0,
    4.3552,
    52.025,
    10.0
  ],
  "geometryLoD1": {
    "type": "MultiPolygon",
    "coordinates": [
      [
        [
          [
            4.3542,
            52.0242,
            0.0
          ],
          [
            4.3552,
            52.0242,
            0.0
          ],
          [
            4.3552,
            52.025,
            3.0
          ],
          [
            4.3542,
            52.025,
            3.0
          ],
          [
            4.3542,
            52.0242,
            0.0
          ]
        ]
      ]
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/SolitaryVegetationObject/context.jsonld"
  ]
}
```

</details>

#### SolitaryVegetationObject NGSI-LD normalized Example

Here is an example of a SolitaryVegetationObject in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SolitaryVegetationObject:001",
  "type": "SolitaryVegetationObject",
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
  "species": {
    "type": "Property",
    "value": "Tilia platyphyllos"
  },
  "height": {
    "type": "Property",
    "value": 12.0
  },
  "trunkDiameter": {
    "type": "Property",
    "value": 0.4
  },
  "crownDiameter": {
    "type": "Property",
    "value": 6.0
  },
  "rootBallDiameter": {
    "type": "Property",
    "value": 1.2
  },
  "maxRootBallDepth": {
    "type": "Property",
    "value": 0.8
  },
  "geographicalExtent": {
    "type": "Property",
    "value": [
      4.3542,
      52.0242,
      0.0,
      4.3552,
      52.025,
      10.0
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
              4.3542,
              52.0242,
              0.0
            ],
            [
              4.3552,
              52.0242,
              0.0
            ],
            [
              4.3552,
              52.025,
              3.0
            ],
            [
              4.3542,
              52.025,
              3.0
            ],
            [
              4.3542,
              52.0242,
              0.0
            ]
          ]
        ]
      ]
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cityjson-v2/models/SolitaryVegetationObject/context.jsonld"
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
