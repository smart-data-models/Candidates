<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WasteCollectionVehicle
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/WasteCollectionVehicle. Purpose-built vehicle for the collection and transport of waste, whereby the refuse is transferred by differential air pressure, a lifting device, mechanical means or hand (source: ISO 24161:2022, clause 3.2.2.6). In the case of human-powered waste collection vehicles, they are not necessarily purpose-built for the collection and transport of waste. Subclass of geo:Feature and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.2.1.6).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WasteCollectionVehicle'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the waste collection vehicle, expressed as a GeoJSON Point (current position).
  - `type[string]`
  - `coordinates[array]`
- `hasDepot[uri]`: A waste collection vehicle is assigned one depot. Links to a Depot entity. Model: [https://saref.etsi.org/saref4envi/hasDepot](https://saref.etsi.org/saref4envi/hasDepot)
- `maximumSpeed[number]`: Highest speed at which a waste collection vehicle can go. Unit: km/h. Model: [https://saref.etsi.org/saref4envi/MaximumSpeed](https://saref.etsi.org/saref4envi/MaximumSpeed)
- `vehicleKind[string]`: Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is s4envi:WasteCollectionVehicleKind -- not modelled as its own entity. Known individuals (non-exhaustive): 'CargoBicycle' (human-powered vehicle in the form of a bicycle featuring a storage area for transporting loads), 'Lorry' (electric, gas-powered or internal-combustion engine vehicle featuring a rear storage area for transporting loads).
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
WasteCollectionVehicle:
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
      - WasteCollectionVehicle
      description: NGSI-LD Entity type. It must be equal to 'WasteCollectionVehicle'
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
      description: Geolocation of the waste collection vehicle, expressed as a GeoJSON Point (current position).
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
    hasDepot:
      type: string
      format: uri
      description: A waste collection vehicle is assigned one depot. Links to a Depot entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/hasDepot
    maximumSpeed:
      type: number
      description: 'Highest speed at which a waste collection vehicle can go. Unit: km/h.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/MaximumSpeed
    vehicleKind:
      type: string
      description: 'Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is s4envi:WasteCollectionVehicleKind -- not modelled as its own entity. Known individuals (non-exhaustive): ''CargoBicycle'' (human-powered vehicle in the form of a bicycle featuring a storage area for transporting loads), ''Lorry'' (electric, gas-powered or internal-combustion engine vehicle featuring a rear storage area for transporting loads).'
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4envi/WasteCollectionVehicle. Purpose-built vehicle for the collection and transport of waste, whereby the refuse is transferred by differential air pressure, a lifting device, mechanical means or hand (source: ISO 24161:2022, clause 3.2.2.6). In the case of human-powered waste collection vehicles, they are not necessarily purpose-built for the collection and transport of waste. Subclass of geo:Feature and saref:FeatureOfInterest (ETSI TS 103 410-2 clause 6.2.2.1.6).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteCollectionVehicle/schema.json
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

#### WasteCollectionVehicle NGSI-v2 key-values Example

Here is an example of a WasteCollectionVehicle in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014",
  "type": "WasteCollectionVehicle",
  "dateCreated": "2025-05-10T08:00:00Z",
  "dateModified": "2026-10-13T11:05:00Z",
  "source": "https://example.org/waste-management/vehicles/lorry-014",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [2.1610, 41.3950]
  },
  "hasDepot": "urn:ngsi-ld:Depot:barcelona-zonafranca",
  "maximumSpeed": 90,
  "vehicleKind": "Lorry"
}
```

</details>

#### WasteCollectionVehicle NGSI-v2 normalized Example

Here is an example of a WasteCollectionVehicle in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014",
  "type": "WasteCollectionVehicle",
  "dateCreated": {
    "type": "DateTime",
    "value": "2025-05-10T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-13T11:05:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/vehicles/lorry-014"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.161,
        41.395
      ]
    }
  },
  "hasDepot": {
    "type": "URL",
    "value": "urn:ngsi-ld:Depot:barcelona-zonafranca"
  },
  "maximumSpeed": {
    "type": "Number",
    "value": 90
  },
  "vehicleKind": {
    "type": "Text",
    "value": "Lorry"
  }
}
```

</details>

#### WasteCollectionVehicle NGSI-LD key-values Example

Here is an example of a WasteCollectionVehicle in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014",
  "type": "WasteCollectionVehicle",
  "dateCreated": "2025-05-10T08:00:00Z",
  "dateModified": "2026-10-13T11:05:00Z",
  "source": "https://example.org/waste-management/vehicles/lorry-014",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [
      2.161,
      41.395
    ]
  },
  "hasDepot": "urn:ngsi-ld:Depot:barcelona-zonafranca",
  "maximumSpeed": 90,
  "vehicleKind": "Lorry",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteCollectionVehicle/context.jsonld"
  ]
}
```

</details>

#### WasteCollectionVehicle NGSI-LD normalized Example

Here is an example of a WasteCollectionVehicle in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteCollectionVehicle:lorry-014",
  "type": "WasteCollectionVehicle",
  "dateCreated": {
    "type": "Property",
    "value": "2025-05-10T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-13T11:05:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/vehicles/lorry-014"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.161,
        41.395
      ]
    }
  },
  "hasDepot": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Depot:barcelona-zonafranca"
  },
  "maximumSpeed": {
    "type": "Property",
    "value": 90
  },
  "vehicleKind": {
    "type": "Property",
    "value": "Lorry"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteCollectionVehicle/context.jsonld"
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
