<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WasteProcessingSite
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/WasteProcessingSite. Licensed plant in which waste is treated in accordance with the local laws (source: ISO 24161:2022, clause 3.1.3.20). Subclass of geo:Feature, org:Site and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.3.6).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WasteProcessingSite'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the waste processing site, expressed as a GeoJSON Point.
  - `type[string]`
  - `coordinates[array]`
- `acceptedWasteKinds[array]`: Open/enumerated vocabulary, flattened from the object property 'https://saref.etsi.org/saref4envi/accepts', whose range is the controlled vocabulary s4envi:WasteKind -- not modelled as its own entity. The waste kinds this site accepts. Known individuals (non-exhaustive): 'BiodegradableWaste', 'FoodWaste', 'GardenParkWaste', 'ConstructionWaste', 'ConcreteConstructionWaste', 'WoodConstructionWaste', 'WoodWaste', 'GlassWaste', 'HouseholdWaste', 'PaperCardboardWaste', 'PlasticWaste', 'TextileWaste'.
- `sfContains[array]`: A waste processing site spatially contains at least one waste processing device. (ontology restriction: minimum 1). Links to WasteProcessingDevice entities. Model: [http://www.opengis.net/ont/geosparql#sfContains](http://www.opengis.net/ont/geosparql#sfContains)
- `wasteProcessingCapacity[number]`: Maximal capacity of a waste processing site in terms of volume or mass of waste processed per unit of time. Unit not fixed by the ontology; example uses tonnes/day. Model: [https://saref.etsi.org/saref4envi/WasteProcessingCapacity](https://saref.etsi.org/saref4envi/WasteProcessingCapacity)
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
WasteProcessingSite:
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
      - WasteProcessingSite
      description: NGSI-LD Entity type. It must be equal to 'WasteProcessingSite'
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
    location:
      type: object
      description: Geolocation of the waste processing site, expressed as a GeoJSON Point.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
    acceptedWasteKinds:
      type: array
      items:
        type: string
      description: 'Open/enumerated vocabulary, flattened from the object property ''https://saref.etsi.org/saref4envi/accepts'', whose range is the controlled vocabulary s4envi:WasteKind -- not modelled as its own entity. The waste kinds this site accepts. Known individuals (non-exhaustive): ''BiodegradableWaste'', ''FoodWaste'', ''GardenParkWaste'', ''ConstructionWaste'', ''ConcreteConstructionWaste'', ''WoodConstructionWaste'', ''WoodWaste'', ''GlassWaste'', ''HouseholdWaste'', ''PaperCardboardWaste'', ''PlasticWaste'', ''TextileWaste''.'
      x-ngsi:
        type: Property
    sfContains:
      type: array
      items:
        type: string
        format: uri
      description: 'A waste processing site spatially contains at least one waste processing device. (ontology restriction: minimum 1). Links to WasteProcessingDevice entities.'
      x-ngsi:
        type: Relationship
        model: http://www.opengis.net/ont/geosparql#sfContains
    wasteProcessingCapacity:
      type: number
      description: Maximal capacity of a waste processing site in terms of volume or mass of waste processed per unit of time. Unit not fixed by the ontology; example uses tonnes/day.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/WasteProcessingCapacity
  type: object
  description: 'https://saref.etsi.org/saref4envi/WasteProcessingSite. Licensed plant in which waste is treated in accordance with the local laws (source: ISO 24161:2022, clause 3.1.3.20). Subclass of geo:Feature, org:Site and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.3.6).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteProcessingSite/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### WasteProcessingSite NGSI-v2 key-values Example

Here is an example of a WasteProcessingSite in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingSite:ecoparc-besos",
  "type": "WasteProcessingSite",
  "dateCreated": "2023-06-12T09:00:00Z",
  "dateModified": "2026-09-30T16:20:00Z",
  "source": "https://example.org/waste-management/sites/ecoparc-besos",
  "dataProvider": "AreaMetropolitanaDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [2.2185, 41.4106]
  },
  "acceptedWasteKinds": ["BiodegradableWaste", "GardenParkWaste", "FoodWaste"],
  "sfContains": [
    "urn:ngsi-ld:WasteProcessingDevice:composter-01"
  ],
  "wasteProcessingCapacity": 500
}
```

</details>

#### WasteProcessingSite NGSI-v2 normalized Example

Here is an example of a WasteProcessingSite in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingSite:ecoparc-besos",
  "type": "WasteProcessingSite",
  "dateCreated": {
    "type": "DateTime",
    "value": "2023-06-12T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-30T16:20:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/sites/ecoparc-besos"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AreaMetropolitanaDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.2185,
        41.4106
      ]
    }
  },
  "acceptedWasteKinds": {
    "type": "StructuredValue",
    "value": [
      "BiodegradableWaste",
      "GardenParkWaste",
      "FoodWaste"
    ]
  },
  "sfContains": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:WasteProcessingDevice:composter-01"
    ]
  },
  "wasteProcessingCapacity": {
    "type": "Number",
    "value": 500
  }
}
```

</details>

#### WasteProcessingSite NGSI-LD key-values Example

Here is an example of a WasteProcessingSite in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingSite:ecoparc-besos",
  "type": "WasteProcessingSite",
  "dateCreated": "2023-06-12T09:00:00Z",
  "dateModified": "2026-09-30T16:20:00Z",
  "source": "https://example.org/waste-management/sites/ecoparc-besos",
  "dataProvider": "AreaMetropolitanaDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [
      2.2185,
      41.4106
    ]
  },
  "acceptedWasteKinds": [
    "BiodegradableWaste",
    "GardenParkWaste",
    "FoodWaste"
  ],
  "sfContains": [
    "urn:ngsi-ld:WasteProcessingDevice:composter-01"
  ],
  "wasteProcessingCapacity": 500,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteProcessingSite/context.jsonld"
  ]
}
```

</details>

#### WasteProcessingSite NGSI-LD normalized Example

Here is an example of a WasteProcessingSite in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingSite:ecoparc-besos",
  "type": "WasteProcessingSite",
  "dateCreated": {
    "type": "Property",
    "value": "2023-06-12T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-30T16:20:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/sites/ecoparc-besos"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AreaMetropolitanaDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.2185,
        41.4106
      ]
    }
  },
  "acceptedWasteKinds": {
    "type": "Property",
    "value": [
      "BiodegradableWaste",
      "GardenParkWaste",
      "FoodWaste"
    ]
  },
  "sfContains": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:WasteProcessingDevice:composter-01"
    ]
  },
  "wasteProcessingCapacity": {
    "type": "Property",
    "value": 500
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteProcessingSite/context.jsonld"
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
