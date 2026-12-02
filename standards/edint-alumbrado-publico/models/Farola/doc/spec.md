<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Farola
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A complete point of light, composed of a post, one or more luminaires (which in turn contain lamps) and optionally a junction box (edintalu:Farola, subclass of edint-infraestructura's UrbanElement).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Farola'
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
- `address[object]`: The mailing address (edintalu:direccion, reusing esdir:DireccionPostal). Model: [https://schema.org/address](https://schema.org/address)
  - `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
  - `addressLocality[string]`: . Model: [https://schema.org/addressLocality.](https://schema.org/addressLocality.)
  - `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
  - `addressRegion[string]`: . Model: [https://schema.org/addressRegion.](https://schema.org/addressRegion.)
  - `addressCountry[string]`: . Model: [https://schema.org/addressCountry.](https://schema.org/addressCountry.)
- `infrastructureType[uri]`: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary, e.g. StreeLamp. Inherited from UrbanElement/Facility.
- `poste[uri]`: The Poste (physical support) of this streetlight -- exactly one (edintalu:poste).
- `luminaria[array]`: The Luminaria(s) of this streetlight, one or more, e.g. LED+DISCHARGE (edintalu:luminaria).
- `caja[uri]`: The Caja (junction box) of this streetlight, if it has an accessible one (edintalu:caja).
- `centroDeMando[uri]`: The CentroDeMando (control center) this streetlight depends on (edintalu:centroDeMando).
- `claseLuminotecnica[string]`: Lighting class per UNE-EN 13201 (edintalu:claseLuminotecnica): a=motorways, b=arterial, c=collector, d=residential, e=pedestrian.
- `estadoConservacion[string]`: Conservation status (edintalu:estadoConservacion).
- `tipoAlimentacion[string]`: Type of electrical supply (edintalu:tipoAlimentacion).
- `tipoAlumbrado[string]`: Lighting class per EN 13201 (edintalu:tipoAlumbrado): S/C/ME/CE series codes.
- `tipoIluminacion[string]`: Type of illumination regime (edintalu:tipoIluminacion): nighttime or permanent.
- `zonaAlumbrado[string]`: Light-pollution protection zone per REEAE RD 1890/2008 (edintalu:zonaAlumbrado): e1=maximum protection to e4=low protection.
- `calidadDato[string]`: Data quality code: B (good), R (regular), M (poor), E (under construction) (edintalu:calidadDato).
- `horasDeFuncionamiento[string]`: Schedule when the lighting is on, e.g. '22:00-07:00' (edintalu:horasDeFuncionamiento).
- `metodoDeControl[string]`: Method for switching the lighting on/off, e.g. astronomical clock, photocell, remote management (edintalu:metodoDeControl). The source ontology does not constrain this to a controlled vocabulary.
- `numeroDeLuminarias[integer]`: Number of luminaires in the streetlight (edintalu:numeroDeLuminarias).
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
Farola:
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
      - Farola
      description: NGSI-LD Entity type. It must be equal to 'Farola'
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
      description: The mailing address (edintalu:direccion, reusing esdir:DireccionPostal).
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
    infrastructureType:
      type: string
      format: uri
      description: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary, e.g. StreeLamp. Inherited from UrbanElement/Facility.
      x-ngsi:
        type: Relationship
    poste:
      type: string
      format: uri
      description: The Poste (physical support) of this streetlight -- exactly one (edintalu:poste).
      x-ngsi:
        type: Relationship
    luminaria:
      type: array
      items:
        type: string
        format: uri
      description: The Luminaria(s) of this streetlight, one or more, e.g. LED+DISCHARGE (edintalu:luminaria).
      x-ngsi:
        type: Relationship
    caja:
      type: string
      format: uri
      description: The Caja (junction box) of this streetlight, if it has an accessible one (edintalu:caja).
      x-ngsi:
        type: Relationship
    centroDeMando:
      type: string
      format: uri
      description: The CentroDeMando (control center) this streetlight depends on (edintalu:centroDeMando).
      x-ngsi:
        type: Relationship
    claseLuminotecnica:
      type: string
      enum:
      - a
      - b
      - c
      - d
      - e
      description: 'Lighting class per UNE-EN 13201 (edintalu:claseLuminotecnica): a=motorways, b=arterial, c=collector, d=residential, e=pedestrian.'
      x-ngsi:
        type: Property
    estadoConservacion:
      type: string
      enum:
      - excelente
      - bueno
      - regular
      - malo
      - en-ejecucion
      description: Conservation status (edintalu:estadoConservacion).
      x-ngsi:
        type: Property
    tipoAlimentacion:
      type: string
      enum:
      - subterranea
      - aerea
      - fachada
      - grapada
      - bateria
      description: Type of electrical supply (edintalu:tipoAlimentacion).
      x-ngsi:
        type: Property
    tipoAlumbrado:
      type: string
      enum:
      - m1
      - m2
      - m3
      - m4
      - m5
      - m6
      - c0
      - c1
      - c2
      - c3
      - c4
      - c5
      - s1
      - s2
      - s3
      - s4
      - s5
      - s6
      - me1
      - me2
      - me3a
      - me3b
      - me3c
      - me4
      - me5
      - me6
      - ce1
      - ce2
      - ce3
      - ce4
      - ce5
      description: 'Lighting class per EN 13201 (edintalu:tipoAlumbrado): S/C/ME/CE series codes.'
      x-ngsi:
        type: Property
    tipoIluminacion:
      type: string
      enum:
      - nocturna
      - permanente
      description: 'Type of illumination regime (edintalu:tipoIluminacion): nighttime or permanent.'
      x-ngsi:
        type: Property
    zonaAlumbrado:
      type: string
      enum:
      - e1
      - e2
      - e3
      - e4
      description: 'Light-pollution protection zone per REEAE RD 1890/2008 (edintalu:zonaAlumbrado): e1=maximum protection to e4=low protection.'
      x-ngsi:
        type: Property
    calidadDato:
      type: string
      description: 'Data quality code: B (good), R (regular), M (poor), E (under construction) (edintalu:calidadDato).'
      x-ngsi:
        type: Property
    horasDeFuncionamiento:
      type: string
      description: Schedule when the lighting is on, e.g. '22:00-07:00' (edintalu:horasDeFuncionamiento).
      x-ngsi:
        type: Property
    metodoDeControl:
      type: string
      description: Method for switching the lighting on/off, e.g. astronomical clock, photocell, remote management (edintalu:metodoDeControl). The source ontology does not constrain this to a controlled vocabulary.
      x-ngsi:
        type: Property
    numeroDeLuminarias:
      type: integer
      description: Number of luminaires in the streetlight (edintalu:numeroDeLuminarias).
      x-ngsi:
        type: Property
  type: object
  description: A complete point of light, composed of a post, one or more luminaires (which in turn contain lamps) and optionally a junction box (edintalu:Farola, subclass of edint-infraestructura's UrbanElement).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Energy
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Farola/schema.json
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

#### Farola NGSI-v2 key-values Example

Here is an example of a Farola in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farola:madrid-001",
  "type": "Farola",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7115,
      40.4299
    ]
  },
  "address": {
    "streetAddress": "Calle de Ramírez de Arellano 17",
    "addressLocality": "Madrid",
    "addressRegion": "Madrid",
    "addressCountry": "ES"
  },
  "infrastructureType": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/StreeLamp",
  "poste": "urn:ngsi-ld:Poste:madrid-001",
  "luminaria": [
    "urn:ngsi-ld:Luminaria:madrid-001"
  ],
  "numeroDeLuminarias": 1
}
```

</details>

#### Farola NGSI-v2 normalized Example

Here is an example of a Farola in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farola:madrid-001",
  "type": "Farola",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7115,
        40.4299
      ]
    }
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "Calle de Ramírez de Arellano 17",
      "addressLocality": "Madrid",
      "addressRegion": "Madrid",
      "addressCountry": "ES"
    }
  },
  "infrastructureType": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/StreeLamp"
  },
  "poste": {
    "type": "URL",
    "value": "urn:ngsi-ld:Poste:madrid-001"
  },
  "luminaria": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Luminaria:madrid-001"
    ]
  },
  "numeroDeLuminarias": {
    "type": "Number",
    "value": 1
  }
}
```

</details>

#### Farola NGSI-LD key-values Example

Here is an example of a Farola in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farola:madrid-001",
  "type": "Farola",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7115,
      40.4299
    ]
  },
  "address": {
    "streetAddress": "Calle de Ramírez de Arellano 17",
    "addressLocality": "Madrid",
    "addressRegion": "Madrid",
    "addressCountry": "ES"
  },
  "infrastructureType": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/StreeLamp",
  "poste": "urn:ngsi-ld:Poste:madrid-001",
  "luminaria": [
    "urn:ngsi-ld:Luminaria:madrid-001"
  ],
  "numeroDeLuminarias": 1,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Farola/context.jsonld"
  ]
}
```

</details>

#### Farola NGSI-LD normalized Example

Here is an example of a Farola in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Farola:madrid-001",
  "type": "Farola",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-alumbrado-publico"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7115,
        40.4299
      ]
    }
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "Calle de Ramírez de Arellano 17",
      "addressLocality": "Madrid",
      "addressRegion": "Madrid",
      "addressCountry": "ES"
    }
  },
  "infrastructureType": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/InfrastructureType/StreeLamp"
  },
  "poste": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Poste:madrid-001"
  },
  "luminaria": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Luminaria:madrid-001"
    ]
  },
  "numeroDeLuminarias": {
    "type": "Property",
    "value": 1
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-alumbrado-publico/models/Farola/context.jsonld"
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
