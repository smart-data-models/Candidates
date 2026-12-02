<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Parcel
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/Parcel. An area of land, which might be used for grazing animals or planting crops. The parcel is defined as an undividable logical area of land which contains homogeneous items. Subclass of geo:Feature (GeoSPARQL, not modeled here); as a geo:Feature, a Parcel inherits the possibility of a physical geometric description via geo:Geometry (ETSI TS 103 410-6 clause 4.2.7), exposed here as the NGSI-LD 'location' GeoProperty. NOTE: the official dataModel.Agrifood subject publishes a conceptually similar but differently-named 'AgriParcel' entity.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Parcel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: rdfs:label (max 1 per the ttl restriction). The name of the parcel (e.g. 'Parcel_West', 'Parcel_East').
- `location[object]`: geo:hasGeometry (inherited from geo:Feature). The physical geometric description of the parcel's area.
- `contains[array]`: geo:sfContains some Crop. The crop(s) grown in this parcel.
- `area[number]`: Not a declared owl:Restriction on Parcel in the ttl, but the s4agri:Area named individual ('The total area of a spatial entity, such as a parcel or a farm.') is explicitly documented as applicable to Parcel/Farm; exposed here as a convenience numeric attribute, in hectares.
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
Parcel:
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
      - Parcel
      description: NGSI-LD Entity type. It must be equal to 'Parcel'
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
    name:
      type: string
      description: rdfs:label (max 1 per the ttl restriction). The name of the parcel (e.g. 'Parcel_West', 'Parcel_East').
      x-ngsi:
        type: Property
    location:
      type: object
      description: geo:hasGeometry (inherited from geo:Feature). The physical geometric description of the parcel's area.
      x-ngsi:
        type: GeoProperty
    contains:
      type: array
      items:
        type: string
        format: uri
      description: geo:sfContains some Crop. The crop(s) grown in this parcel.
      x-ngsi:
        type: Relationship
    area:
      type: number
      description: Not a declared owl:Restriction on Parcel in the ttl, but the s4agri:Area named individual ('The total area of a spatial entity, such as a parcel or a farm.') is explicitly documented as applicable to Parcel/Farm; exposed here as a convenience numeric attribute, in hectares.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4agri/Parcel. An area of land, which might be used for grazing animals or planting crops. The parcel is defined as an undividable logical area of land which contains homogeneous items. Subclass of geo:Feature (GeoSPARQL, not modeled here); as a geo:Feature, a Parcel inherits the possibility of a physical geometric description via geo:Geometry (ETSI TS 103 410-6 clause 4.2.7), exposed here as the NGSI-LD ''location'' GeoProperty. NOTE: the official dataModel.Agrifood subject publishes a conceptually similar but differently-named ''AgriParcel'' entity.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,Parcel,Topology
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Parcel/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Parcel NGSI-v2 key-values Example

Here is an example of a Parcel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parcel:East",
  "type": "Parcel",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Farm_Jansen_and_Son_Eindhoven",
  "name": "Parcel East",
  "location": {
    "type": "Point",
    "coordinates": [5.4697, 51.4416]
  },
  "contains": [
    "urn:ngsi-ld:Crop:SugarSnaps1"
  ],
  "area": 2.35
}
```

</details>

#### Parcel NGSI-v2 normalized Example

Here is an example of a Parcel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parcel:East",
  "type": "Parcel",
  "dateCreated": {
    "type": "DateTime",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2016-01-01T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Farm_Jansen_and_Son_Eindhoven"
  },
  "name": {
    "type": "Text",
    "value": "Parcel East"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        5.4697,
        51.4416
      ]
    }
  },
  "contains": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Crop:SugarSnaps1"
    ]
  },
  "area": {
    "type": "Number",
    "value": 2.35
  }
}
```

</details>

#### Parcel NGSI-LD key-values Example

Here is an example of a Parcel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parcel:East",
  "type": "Parcel",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Farm_Jansen_and_Son_Eindhoven",
  "name": "Parcel East",
  "location": {
    "type": "Point",
    "coordinates": [
      5.4697,
      51.4416
    ]
  },
  "contains": [
    "urn:ngsi-ld:Crop:SugarSnaps1"
  ],
  "area": 2.35,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Parcel/context.jsonld"
  ]
}
```

</details>

#### Parcel NGSI-LD normalized Example

Here is an example of a Parcel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parcel:East",
  "type": "Parcel",
  "dateCreated": {
    "type": "Property",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2016-01-01T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Farm_Jansen_and_Son_Eindhoven"
  },
  "name": {
    "type": "Property",
    "value": "Parcel East"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        5.4697,
        51.4416
      ]
    }
  },
  "contains": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Crop:SugarSnaps1"
    ]
  },
  "area": {
    "type": "Property",
    "value": 2.35
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Parcel/context.jsonld"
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
