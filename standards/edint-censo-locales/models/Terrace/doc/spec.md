<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Terrace
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An open area connected to a bar, restaurant, etc., serving as an outdoor sitting area for clients (edintcom:Terrace, subclass of edint-infraestructura's Facility).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Terrace'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `location[object]`: Geojson reference to the item. Point providing the geographical position of the entity.
  - `type[string]`
  - `coordinates[array]`: Coordinates of the Point, in WGS84 [longitude, latitude] order.
- `identifier[string]`: A human-readable code identifying the terrace in the source data (dct:identifier), e.g. 'TER-0001'.
- `address[object]`: . Model: [https://schema.org/address.](https://schema.org/address.)
  - `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
  - `addressLocality[string]`: . Model: [https://schema.org/addressLocality.](https://schema.org/addressLocality.)
  - `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
  - `addressRegion[string]`: . Model: [https://schema.org/addressRegion.](https://schema.org/addressRegion.)
  - `addressCountry[string]`: . Model: [https://schema.org/addressCountry.](https://schema.org/addressCountry.)
- `openingHours[string]`: Inherited from Facility. Model: [https://schema.org/openingHours](https://schema.org/openingHours)
- `belongsTo[uri]`: Territorial unit (e.g. city district / 'Barrio') the terrace belongs to. Inherited from Facility (edint-infraestructura).
- `infrastructureType[uri]`: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary, e.g. Terrace. Inherited from Facility.
- `floorSize[number]`: The terrace's floor area, e.g. in square meters. Model: [https://schema.org/floorSize](https://schema.org/floorSize)
- `maximumAttendeeCapacity[integer]`: The maximum number of people the terrace can accommodate. Model: [https://schema.org/maximumAttendeeCapacity](https://schema.org/maximumAttendeeCapacity)
- `hasTerracePeriod[string]`: The period during which the terrace operates, from the TerracePeriod controlled vocabulary (edintcom:hasTerracePeriod): yearly or seasonal.
- `numberOfPermitedTables[integer]`: Maximum number of tables the terrace is authorized to have (edintcom:numberOfPermitedTables in the source ontology; NOTE the source's own real example data uses a different, Spanish property name -- 'numeroMesasAutorizadas' -- for this same concept instead. Modeled here under the ontology's own declared English name; see standard-metadata.yaml for the discrepancy).
- `numberOfPermitedChairs[integer]`: Maximum number of chairs the terrace is authorized to have (edintcom:numberOfPermitedChairs in the source ontology; same real-example naming discrepancy as numberOfPermitedTables -- the example uses 'numeroSillasAutorizadas' instead).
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
Terrace:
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
      - Terrace
      description: NGSI-LD Entity type. It must be equal to 'Terrace'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    location:
      type: object
      description: Geojson reference to the item. Point providing the geographical position of the entity.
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
    identifier:
      type: string
      description: A human-readable code identifying the terrace in the source data (dct:identifier), e.g. 'TER-0001'.
      x-ngsi:
        type: Property
    address:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://schema.org/address.
      properties:
        streetAddress:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/streetAddress.
        addressLocality:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/addressLocality.
        postalCode:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/postalCode.
        addressRegion:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/addressRegion.
        addressCountry:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/addressCountry.
    openingHours:
      type: string
      description: Inherited from Facility.
      x-ngsi:
        type: Property
        model: https://schema.org/openingHours
    belongsTo:
      type: string
      format: uri
      description: Territorial unit (e.g. city district / 'Barrio') the terrace belongs to. Inherited from Facility (edint-infraestructura).
      x-ngsi:
        type: Relationship
    infrastructureType:
      type: string
      format: uri
      description: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary, e.g. Terrace. Inherited from Facility.
      x-ngsi:
        type: Relationship
    floorSize:
      type: number
      description: The terrace's floor area, e.g. in square meters.
      x-ngsi:
        type: Property
        model: https://schema.org/floorSize
    maximumAttendeeCapacity:
      type: integer
      description: The maximum number of people the terrace can accommodate.
      x-ngsi:
        type: Property
        model: https://schema.org/maximumAttendeeCapacity
    hasTerracePeriod:
      type: string
      enum:
      - yearly
      - seasonal
      description: 'The period during which the terrace operates, from the TerracePeriod controlled vocabulary (edintcom:hasTerracePeriod): yearly or seasonal.'
      x-ngsi:
        type: Property
    numberOfPermitedTables:
      type: integer
      description: Maximum number of tables the terrace is authorized to have (edintcom:numberOfPermitedTables in the source ontology; NOTE the source's own real example data uses a different, Spanish property name -- 'numeroMesasAutorizadas' -- for this same concept instead. Modeled here under the ontology's own declared English name; see standard-metadata.yaml for the discrepancy).
      x-ngsi:
        type: Property
    numberOfPermitedChairs:
      type: integer
      description: Maximum number of chairs the terrace is authorized to have (edintcom:numberOfPermitedChairs in the source ontology; same real-example naming discrepancy as numberOfPermitedTables -- the example uses 'numeroSillasAutorizadas' instead).
      x-ngsi:
        type: Property
  type: object
  description: An open area connected to a bar, restaurant, etc., serving as an outdoor sitting area for clients (edintcom:Terrace, subclass of edint-infraestructura's Facility).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/Terrace/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Terrace NGSI-v2 key-values Example

Here is an example of a Terrace in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Terrace:TER-0001",
  "type": "Terrace",
  "name": "Terraza Cafetería Chamberí",
  "description": "Zona de degustación vinculada a cafetería-pastelería dentro del Mercado de Chamberí, orientada a consumo en horario diurno y de restauración.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "TER-0001",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7002,
      40.4343
    ]
  },
  "address": {
    "postalCode": "28010"
  },
  "openingHours": "Tu-Sa 12:30-16:30; Tu-Sa 19:00-00:00; Su 12:30-16:30",
  "belongsTo": "urn:ngsi-ld:Barrio:TRAFALGAR",
  "infrastructureType": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/Terrace",
  "floorSize": 14.5,
  "maximumAttendeeCapacity": 18,
  "hasTerracePeriod": "yearly",
  "numberOfPermitedTables": 6,
  "numberOfPermitedChairs": 18
}
```

</details>

#### Terrace NGSI-v2 normalized Example

Here is an example of a Terrace in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Terrace:TER-0001",
  "type": "Terrace",
  "name": {
    "type": "Text",
    "value": "Terraza Cafetería Chamberí"
  },
  "description": {
    "type": "Text",
    "value": "Zona de degustación vinculada a cafetería-pastelería dentro del Mercado de Chamberí, orientada a consumo en horario diurno y de restauración."
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Text",
    "value": "TER-0001"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7002,
        40.4343
      ]
    }
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "postalCode": "28010"
    }
  },
  "openingHours": {
    "type": "Text",
    "value": "Tu-Sa 12:30-16:30; Tu-Sa 19:00-00:00; Su 12:30-16:30"
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Barrio:TRAFALGAR"
  },
  "infrastructureType": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/Terrace"
  },
  "floorSize": {
    "type": "Number",
    "value": 14.5
  },
  "maximumAttendeeCapacity": {
    "type": "Number",
    "value": 18
  },
  "hasTerracePeriod": {
    "type": "Text",
    "value": "yearly"
  },
  "numberOfPermitedTables": {
    "type": "Number",
    "value": 6
  },
  "numberOfPermitedChairs": {
    "type": "Number",
    "value": 18
  }
}
```

</details>

#### Terrace NGSI-LD key-values Example

Here is an example of a Terrace in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Terrace:TER-0001",
  "type": "Terrace",
  "name": "Terraza Cafetería Chamberí",
  "description": "Zona de degustación vinculada a cafetería-pastelería dentro del Mercado de Chamberí, orientada a consumo en horario diurno y de restauración.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "TER-0001",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7002,
      40.4343
    ]
  },
  "address": {
    "postalCode": "28010"
  },
  "openingHours": "Tu-Sa 12:30-16:30; Tu-Sa 19:00-00:00; Su 12:30-16:30",
  "belongsTo": "urn:ngsi-ld:Barrio:TRAFALGAR",
  "infrastructureType": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/Terrace",
  "floorSize": 14.5,
  "maximumAttendeeCapacity": 18,
  "hasTerracePeriod": "yearly",
  "numberOfPermitedTables": 6,
  "numberOfPermitedChairs": 18,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/Terrace/context.jsonld"
  ]
}
```

</details>

#### Terrace NGSI-LD normalized Example

Here is an example of a Terrace in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Terrace:TER-0001",
  "type": "Terrace",
  "name": {
    "type": "Property",
    "value": "Terraza Cafetería Chamberí"
  },
  "description": {
    "type": "Property",
    "value": "Zona de degustación vinculada a cafetería-pastelería dentro del Mercado de Chamberí, orientada a consumo en horario diurno y de restauración."
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Property",
    "value": "TER-0001"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7002,
        40.4343
      ]
    }
  },
  "address": {
    "type": "Property",
    "value": {
      "postalCode": "28010"
    }
  },
  "openingHours": {
    "type": "Property",
    "value": "Tu-Sa 12:30-16:30; Tu-Sa 19:00-00:00; Su 12:30-16:30"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Barrio:TRAFALGAR"
  },
  "infrastructureType": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/Terrace"
  },
  "floorSize": {
    "type": "Property",
    "value": 14.5
  },
  "maximumAttendeeCapacity": {
    "type": "Property",
    "value": 18
  },
  "hasTerracePeriod": {
    "type": "Property",
    "value": "yearly"
  },
  "numberOfPermitedTables": {
    "type": "Property",
    "value": 6
  },
  "numberOfPermitedChairs": {
    "type": "Property",
    "value": 18
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/Terrace/context.jsonld"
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
