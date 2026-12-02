<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ParkingSpotsByPermitType
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Group of parking spots for each type of permit, e.g. resident, rotation (edintapar:ParkingSpotsByPermitType). Indicates the number of slots for that permit type. NOTE: the source ontology's own 'permitType' property declares rdfs:domain :ParkingSpotsByVehicleType (not ParkingSpotsByPermitType) -- almost certainly a copy-paste error in the source, given the property's own name and comment ('Relationship between the group of places by TYPE OF PERMIT and the taxonomy of types of permit'). Assigned to this entity instead, per the property's evident intent; see standard-metadata.yaml.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ParkingSpotsByPermitType'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `hasParkingSpot[array]`: The individual ParkingSpot(s) in this group (edintapar:hasParkingSpot).
- `numberOfParkingSpots[integer]`: Number of parking spots for this permit type (edintapar:numberOfParkingSpots).
- `permitType[string]`: The permit type this group of spots is reserved for. The source ontology references a 'PermitType' concept scheme (http://vocab.linkeddata.es/datosabiertos/kos/edint/PermitType) that isn't itself published in this repository's kos/ directory; assumed to be the same controlled vocabulary as edint-censo-vehiculos's VehiclePermitType (identical purpose and domain overlap), reused here with the same 6 values.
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
ParkingSpotsByPermitType:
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
      - ParkingSpotsByPermitType
      description: NGSI-LD Entity type. It must be equal to 'ParkingSpotsByPermitType'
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
    hasParkingSpot:
      type: array
      items:
        type: string
        format: uri
      description: The individual ParkingSpot(s) in this group (edintapar:hasParkingSpot).
      x-ngsi:
        type: Relationship
    numberOfParkingSpots:
      type: integer
      description: Number of parking spots for this permit type (edintapar:numberOfParkingSpots).
      x-ngsi:
        type: Property
    permitType:
      type: string
      enum:
      - Resident
      - CommercialIndustrial
      - Temporal
      - Garage
      - MedicalServices
      - EssentialServices
      description: The permit type this group of spots is reserved for. The source ontology references a 'PermitType' concept scheme (http://vocab.linkeddata.es/datosabiertos/kos/edint/PermitType) that isn't itself published in this repository's kos/ directory; assumed to be the same controlled vocabulary as edint-censo-vehiculos's VehiclePermitType (identical purpose and domain overlap), reused here with the same 6 values.
      x-ngsi:
        type: Property
  type: object
  description: 'Group of parking spots for each type of permit, e.g. resident, rotation (edintapar:ParkingSpotsByPermitType). Indicates the number of slots for that permit type. NOTE: the source ontology''s own ''permitType'' property declares rdfs:domain :ParkingSpotsByVehicleType (not ParkingSpotsByPermitType) -- almost certainly a copy-paste error in the source, given the property''s own name and comment (''Relationship between the group of places by TYPE OF PERMIT and the taxonomy of types of permit''). Assigned to this entity instead, per the property''s evident intent; see standard-metadata.yaml.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-aparcamiento/models/ParkingSpotsByPermitType/schema.json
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

#### ParkingSpotsByPermitType NGSI-v2 key-values Example

Here is an example of a ParkingSpotsByPermitType in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul",
  "type": "ParkingSpotsByPermitType",
  "name": "Plazas SER Zona Azul - Rotación",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento",
  "permitType": "Temporal",
  "numberOfParkingSpots": 24,
  "hasParkingSpot": [
    "urn:ngsi-ld:ParkingSpot:plaza-azul-001"
  ]
}
```

</details>

#### ParkingSpotsByPermitType NGSI-v2 normalized Example

Here is an example of a ParkingSpotsByPermitType in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul",
  "type": "ParkingSpotsByPermitType",
  "name": {
    "type": "Text",
    "value": "Plazas SER Zona Azul - Rotación"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento"
  },
  "permitType": {
    "type": "Text",
    "value": "Temporal"
  },
  "numberOfParkingSpots": {
    "type": "Number",
    "value": 24
  },
  "hasParkingSpot": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ParkingSpot:plaza-azul-001"
    ]
  }
}
```

</details>

#### ParkingSpotsByPermitType NGSI-LD key-values Example

Here is an example of a ParkingSpotsByPermitType in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul",
  "type": "ParkingSpotsByPermitType",
  "name": "Plazas SER Zona Azul - Rotación",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento",
  "permitType": "Temporal",
  "numberOfParkingSpots": 24,
  "hasParkingSpot": [
    "urn:ngsi-ld:ParkingSpot:plaza-azul-001"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-aparcamiento/models/ParkingSpotsByPermitType/context.jsonld"
  ]
}
```

</details>

#### ParkingSpotsByPermitType NGSI-LD normalized Example

Here is an example of a ParkingSpotsByPermitType in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul",
  "type": "ParkingSpotsByPermitType",
  "name": {
    "type": "Property",
    "value": "Plazas SER Zona Azul - Rotación"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento"
  },
  "permitType": {
    "type": "Property",
    "value": "Temporal"
  },
  "numberOfParkingSpots": {
    "type": "Property",
    "value": 24
  },
  "hasParkingSpot": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ParkingSpot:plaza-azul-001"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-aparcamiento/models/ParkingSpotsByPermitType/context.jsonld"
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
