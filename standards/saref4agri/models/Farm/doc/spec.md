<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Farm
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/Farm. A plot of land used for the scope of farming which can contain buildings and parcels. Subclass of geo:Feature (GeoSPARQL, not modeled here); as a geo:Feature, a Farm inherits the possibility of a physical geometric description via geo:Geometry, exposed here as the NGSI-LD 'location' GeoProperty. See the ex:Farm_Jansen_and_Son_Eindhoven example in ETSI TS 103 410-6 clause 4.3.1, Figure 6. NOTE: the official dataModel.Agrifood subject publishes a conceptually similar but differently-named 'AgriFarm' entity.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Farm'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: The name of the farm (e.g. 'Farm_Jansen_and_Son_Eindhoven').
- `location[object]`: geo:hasGeometry (inherited from geo:Feature). The physical geometric description of the farm's land.
- `contains[array]`: geo:sfContains some s4bldg:Building or some Parcel. The buildings (e.g. barns, greenhouses; s4bldg:Building is a SAREF4BLDG class, not modeled here) and parcels contained in this farm.
- `area[number]`: Not a declared owl:Restriction on Farm in the ttl, but the s4agri:Area named individual ('The total area of a spatial entity, such as a parcel or a farm.') is explicitly documented as applicable to Parcel/Farm; exposed here as a convenience numeric attribute, in hectares.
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
Farm:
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
      - Farm
      description: NGSI-LD Entity type. It must be equal to 'Farm'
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
      description: The name of the farm (e.g. 'Farm_Jansen_and_Son_Eindhoven').
      x-ngsi:
        type: Property
    location:
      type: object
      description: geo:hasGeometry (inherited from geo:Feature). The physical geometric description of the farm's land.
      x-ngsi:
        type: GeoProperty
    contains:
      type: array
      items:
        type: string
        format: uri
      description: geo:sfContains some s4bldg:Building or some Parcel. The buildings (e.g. barns, greenhouses; s4bldg:Building is a SAREF4BLDG class, not modeled here) and parcels contained in this farm.
      x-ngsi:
        type: Relationship
    area:
      type: number
      description: Not a declared owl:Restriction on Farm in the ttl, but the s4agri:Area named individual ('The total area of a spatial entity, such as a parcel or a farm.') is explicitly documented as applicable to Parcel/Farm; exposed here as a convenience numeric attribute, in hectares.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4agri/Farm. A plot of land used for the scope of farming which can contain buildings and parcels. Subclass of geo:Feature (GeoSPARQL, not modeled here); as a geo:Feature, a Farm inherits the possibility of a physical geometric description via geo:Geometry, exposed here as the NGSI-LD ''location'' GeoProperty. See the ex:Farm_Jansen_and_Son_Eindhoven example in ETSI TS 103 410-6 clause 4.3.1, Figure 6. NOTE: the official dataModel.Agrifood subject publishes a conceptually similar but differently-named ''AgriFarm'' entity.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,Farm,Topology
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Farm/schema.json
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

#### Farm NGSI-v2 key-values Example

Here is an example of a Farm in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farm:JansenAndSonEindhoven",
  "type": "Farm",
  "dateCreated": "2010-01-01T00:00:00Z",
  "dateModified": "2019-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Jansen_and_Sons",
  "name": "Farm Jansen and Son Eindhoven",
  "location": {
    "type": "Point",
    "coordinates": [5.4697, 51.4416]
  },
  "contains": [
    "urn:ngsi-ld:Parcel:East",
    "urn:ngsi-ld:Parcel:West",
    "urn:ngsi-ld:Parcel:North",
    "urn:ngsi-ld:Parcel:South"
  ],
  "area": 42.8
}
```

</details>

#### Farm NGSI-v2 normalized Example

Here is an example of a Farm in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farm:JansenAndSonEindhoven",
  "type": "Farm",
  "dateCreated": {
    "type": "DateTime",
    "value": "2010-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2019-01-01T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Jansen_and_Sons"
  },
  "name": {
    "type": "Text",
    "value": "Farm Jansen and Son Eindhoven"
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
      "urn:ngsi-ld:Parcel:East",
      "urn:ngsi-ld:Parcel:West",
      "urn:ngsi-ld:Parcel:North",
      "urn:ngsi-ld:Parcel:South"
    ]
  },
  "area": {
    "type": "Number",
    "value": 42.8
  }
}
```

</details>

#### Farm NGSI-LD key-values Example

Here is an example of a Farm in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farm:JansenAndSonEindhoven",
  "type": "Farm",
  "dateCreated": "2010-01-01T00:00:00Z",
  "dateModified": "2019-01-01T00:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Jansen_and_Sons",
  "name": "Farm Jansen and Son Eindhoven",
  "location": {
    "type": "Point",
    "coordinates": [
      5.4697,
      51.4416
    ]
  },
  "contains": [
    "urn:ngsi-ld:Parcel:East",
    "urn:ngsi-ld:Parcel:West",
    "urn:ngsi-ld:Parcel:North",
    "urn:ngsi-ld:Parcel:South"
  ],
  "area": 42.8,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Farm/context.jsonld"
  ]
}
```

</details>

#### Farm NGSI-LD normalized Example

Here is an example of a Farm in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farm:JansenAndSonEindhoven",
  "type": "Farm",
  "dateCreated": {
    "type": "Property",
    "value": "2010-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2019-01-01T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Jansen_and_Sons"
  },
  "name": {
    "type": "Property",
    "value": "Farm Jansen and Son Eindhoven"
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
      "urn:ngsi-ld:Parcel:East",
      "urn:ngsi-ld:Parcel:West",
      "urn:ngsi-ld:Parcel:North",
      "urn:ngsi-ld:Parcel:South"
    ]
  },
  "area": {
    "type": "Property",
    "value": 42.8
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Farm/context.jsonld"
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
