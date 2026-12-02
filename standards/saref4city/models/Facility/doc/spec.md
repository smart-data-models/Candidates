<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Facility
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4city/Facility. A place, amenity, or piece of equipment provided for a particular purpose (definition taken from https://en.oxforddictionaries.com/definition/facility). Used in SAREF4CITY as the place where an Event takes place (s4city:takesPlaceAtFacility) or a PublicService is involved (s4city:involvesFacility). Subclass of geo:Feature (http://www.opengis.net/ont/geosparql#Feature), from which it inherits the topology pattern used throughout SAREF4CITY: a geospatial position (mapped here to the standard NGSI-LD `location` GeoProperty, derived from geo:hasGeometry) and the geo:sfContains / geo:sfWithin containment relationships.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Facility'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: GeoJSON reference to the item, derived from geo:hasGeometry. Point providing the geographical position of the facility.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `sfContains[array]`: Other geo:Feature entities spatially contained within this facility. Model: [http://www.opengis.net/ont/geosparql#sfContains](http://www.opengis.net/ont/geosparql#sfContains)
- `sfWithin[uri]`: The geo:Feature (e.g. an AdministrativeArea) that this facility is spatially within. Model: [http://www.opengis.net/ont/geosparql#sfWithin](http://www.opengis.net/ont/geosparql#sfWithin)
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
Facility:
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
      - Facility
      description: NGSI-LD Entity type. It must be equal to 'Facility'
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
      description: GeoJSON reference to the item, derived from geo:hasGeometry. Point providing the geographical position of the facility.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
          description: Coordinates of the Point, in WGS84 [longitude, latitude] order.
          x-ngsi:
            type: Property
      required:
      - type
      - coordinates
    sfContains:
      type: array
      items:
        type: string
        format: uri
      description: Other geo:Feature entities spatially contained within this facility.
      x-ngsi:
        type: Relationship
        model: http://www.opengis.net/ont/geosparql#sfContains
    sfWithin:
      type: string
      format: uri
      description: The geo:Feature (e.g. an AdministrativeArea) that this facility is spatially within.
      x-ngsi:
        type: Relationship
        model: http://www.opengis.net/ont/geosparql#sfWithin
  type: object
  description: 'https://saref.etsi.org/saref4city/Facility. A place, amenity, or piece of equipment provided for a particular purpose (definition taken from https://en.oxforddictionaries.com/definition/facility). Used in SAREF4CITY as the place where an Event takes place (s4city:takesPlaceAtFacility) or a PublicService is involved (s4city:involvesFacility). Subclass of geo:Feature (http://www.opengis.net/ont/geosparql#Feature), from which it inherits the topology pattern used throughout SAREF4CITY: a geospatial position (mapped here to the standard NGSI-LD `location` GeoProperty, derived from geo:hasGeometry) and the geo:sfContains / geo:sfWithin containment relationships.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4CITY,SmartCity,Facility,Topology
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Facility/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4city
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Facility NGSI-v2 key-values Example

Here is an example of a Facility in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:WiZinkCenter",
  "type": "Facility",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6679,
      40.4234
    ]
  },
  "sfWithin": "urn:ngsi-ld:Neighbourhood:Pacifico"
}
```

</details>

#### Facility NGSI-v2 normalized Example

Here is an example of a Facility in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:WiZinkCenter",
  "type": "Facility",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Ayuntamiento de Madrid"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6679,
        40.4234
      ]
    }
  },
  "sfWithin": {
    "type": "URL",
    "value": "urn:ngsi-ld:Neighbourhood:Pacifico"
  }
}
```

</details>

#### Facility NGSI-LD key-values Example

Here is an example of a Facility in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:WiZinkCenter",
  "type": "Facility",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-01-10T09:00:00Z",
  "source": "https://datos.madrid.es",
  "dataProvider": "Ayuntamiento de Madrid",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6679,
      40.4234
    ]
  },
  "sfWithin": "urn:ngsi-ld:Neighbourhood:Pacifico",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Facility/context.jsonld"
  ]
}
```

</details>

#### Facility NGSI-LD normalized Example

Here is an example of a Facility in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:WiZinkCenter",
  "type": "Facility",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Ayuntamiento de Madrid"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6679,
        40.4234
      ]
    }
  },
  "sfWithin": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Neighbourhood:Pacifico"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4city/models/Facility/context.jsonld"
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
