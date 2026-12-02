<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: MobileCollectionPoint
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A temporary, mobile waste collection point, e.g. a scheduled collection van visiting a street on a set day/time (edintwaste:MobileCollectionPoint, subclass of edintwaste:CollectionPoint, edintwaste:WasteFacility, edint-infraestructura's Facility). Bare CollectionPoint/WasteFacility are not materialized as their own entities, matching this candidate family's precedent for abstract bases.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'MobileCollectionPoint'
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
- `address[object]`: The mailing address (reusing esdir:DireccionPostal). Inherited from WasteFacility. Model: [https://schema.org/address](https://schema.org/address)
  - `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
  - `addressLocality[string]`: . Model: [https://schema.org/addressLocality.](https://schema.org/addressLocality.)
  - `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
  - `addressRegion[string]`: . Model: [https://schema.org/addressRegion.](https://schema.org/addressRegion.)
  - `addressCountry[string]`: . Model: [https://schema.org/addressCountry.](https://schema.org/addressCountry.)
- `belongsTo[array]`: Territorial unit(s) (Barrio, Distrito or Municipio) this facility belongs to (edintwaste:belongsTo). Modeled as an array since the source's own real example data shows a WasteContainer belonging to both a Barrio and a Distrito simultaneously. Inherited from WasteFacility.
- `openingHours[string]`: Inherited from CollectionPoint. Model: [https://schema.org/openingHours](https://schema.org/openingHours)
- `contactPoint[object]`: Contact point for this facility. Model: [https://schema.org/ContactPoint](https://schema.org/ContactPoint)
  - `telephone[string]`: . Model: [https://schema.org/telephone.](https://schema.org/telephone.)
  - `faxNumber[string]`: . Model: [https://schema.org/faxNumber.](https://schema.org/faxNumber.)
- `acceptsWasteType[array]`: Waste type(s) accepted at this point, from the WasteType controlled vocabulary (edintwaste:acceptsWasteType). Inherited from CollectionPoint.
- `isPubliclyOwned[boolean]`: Whether the point is publicly owned (edintwaste:isPubliclyOwned). Inherited from CollectionPoint.
- `map[uri]`: A map/directions link for this mobile collection point (edintwaste:map).
- `admissibleWasteURL[uri]`: Link to information on admissible waste for this mobile collection point (edintwaste:admissibleWasteURL).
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
MobileCollectionPoint:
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
      - MobileCollectionPoint
      description: NGSI-LD Entity type. It must be equal to 'MobileCollectionPoint'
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
    address:
      type: object
      description: The mailing address (reusing esdir:DireccionPostal). Inherited from WasteFacility.
      x-ngsi:
        type: Property
        model: https://schema.org/address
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
    belongsTo:
      type: array
      items:
        type: string
        format: uri
      description: Territorial unit(s) (Barrio, Distrito or Municipio) this facility belongs to (edintwaste:belongsTo). Modeled as an array since the source's own real example data shows a WasteContainer belonging to both a Barrio and a Distrito simultaneously. Inherited from WasteFacility.
      x-ngsi:
        type: Relationship
    openingHours:
      type: string
      description: Inherited from CollectionPoint.
      x-ngsi:
        type: Property
        model: https://schema.org/openingHours
    contactPoint:
      type: object
      description: Contact point for this facility.
      x-ngsi:
        type: Property
        model: https://schema.org/ContactPoint
      properties:
        telephone:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/telephone.
        faxNumber:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/faxNumber.
    acceptsWasteType:
      type: array
      items:
        type: string
        enum:
        - ResiduosVoluminosos
        - ComponentesPeligrososRetiradosDeEquiposDesechados
        - ResiduosNoEspecificadosEnOtraCategoria
        - PlasticosMetalesYBriks
        - Vidrio
        - Restos
      description: Waste type(s) accepted at this point, from the WasteType controlled vocabulary (edintwaste:acceptsWasteType). Inherited from CollectionPoint.
      x-ngsi:
        type: Property
    isPubliclyOwned:
      type: boolean
      description: Whether the point is publicly owned (edintwaste:isPubliclyOwned). Inherited from CollectionPoint.
      x-ngsi:
        type: Property
    map:
      type: string
      format: uri
      description: A map/directions link for this mobile collection point (edintwaste:map).
      x-ngsi:
        type: Property
    admissibleWasteURL:
      type: string
      format: uri
      description: Link to information on admissible waste for this mobile collection point (edintwaste:admissibleWasteURL).
      x-ngsi:
        type: Property
  type: object
  description: A temporary, mobile waste collection point, e.g. a scheduled collection van visiting a street on a set day/time (edintwaste:MobileCollectionPoint, subclass of edintwaste:CollectionPoint, edintwaste:WasteFacility, edint-infraestructura's Facility). Bare CollectionPoint/WasteFacility are not materialized as their own entities, matching this candidate family's precedent for abstract bases.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-gestion-residuos/models/MobileCollectionPoint/schema.json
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

#### MobileCollectionPoint NGSI-v2 key-values Example

Here is an example of a MobileCollectionPoint in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MobileCollectionPoint:CalleCobre",
  "type": "MobileCollectionPoint",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.689229994,
      40.39373013
    ]
  },
  "map": "https://goo.gl/maps/mJnrT377bHTyQduM7",
  "openingHours": "Martes. Tarde. 17:30:00. 19:00:00",
  "admissibleWasteURL": "http://run.gob.es/PuntoMOVILResiduos",
  "belongsTo": [
    "urn:ngsi-ld:Distrito:ARGANZUELA"
  ]
}
```

</details>

#### MobileCollectionPoint NGSI-v2 normalized Example

Here is an example of a MobileCollectionPoint in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MobileCollectionPoint:CalleCobre",
  "type": "MobileCollectionPoint",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.689229994,
        40.39373013
      ]
    }
  },
  "map": {
    "type": "URL",
    "value": "https://goo.gl/maps/mJnrT377bHTyQduM7"
  },
  "openingHours": {
    "type": "Text",
    "value": "Martes. Tarde. 17:30:00. 19:00:00"
  },
  "admissibleWasteURL": {
    "type": "URL",
    "value": "http://run.gob.es/PuntoMOVILResiduos"
  },
  "belongsTo": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Distrito:ARGANZUELA"
    ]
  }
}
```

</details>

#### MobileCollectionPoint NGSI-LD key-values Example

Here is an example of a MobileCollectionPoint in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MobileCollectionPoint:CalleCobre",
  "type": "MobileCollectionPoint",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.689229994,
      40.39373013
    ]
  },
  "map": "https://goo.gl/maps/mJnrT377bHTyQduM7",
  "openingHours": "Martes. Tarde. 17:30:00. 19:00:00",
  "admissibleWasteURL": "http://run.gob.es/PuntoMOVILResiduos",
  "belongsTo": [
    "urn:ngsi-ld:Distrito:ARGANZUELA"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-gestion-residuos/models/MobileCollectionPoint/context.jsonld"
  ]
}
```

</details>

#### MobileCollectionPoint NGSI-LD normalized Example

Here is an example of a MobileCollectionPoint in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MobileCollectionPoint:CalleCobre",
  "type": "MobileCollectionPoint",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.689229994,
        40.39373013
      ]
    }
  },
  "map": {
    "type": "Relationship",
    "object": "https://goo.gl/maps/mJnrT377bHTyQduM7"
  },
  "openingHours": {
    "type": "Property",
    "value": "Martes. Tarde. 17:30:00. 19:00:00"
  },
  "admissibleWasteURL": {
    "type": "Relationship",
    "object": "http://run.gob.es/PuntoMOVILResiduos"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Distrito:ARGANZUELA"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-gestion-residuos/models/MobileCollectionPoint/context.jsonld"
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
