<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SharedVehicleStation
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Place where you can both leave and pick up shared vehicles, composed of docks (edintvc:SharedVehicleStation, subclass of sosa:Platform, sosa:FeatureOfInterest and edint-infraestructura's Facility). Not the same entity as this candidate family's existing BikeSharingStation (edint-infraestructura) -- see standard-metadata.yaml.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SharedVehicleStation'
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
- `address[object]`: The mailing address. Model: [https://schema.org/address](https://schema.org/address)
  - `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
  - `addressLocality[string]`: . Model: [https://schema.org/addressLocality.](https://schema.org/addressLocality.)
  - `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
  - `addressRegion[string]`: . Model: [https://schema.org/addressRegion.](https://schema.org/addressRegion.)
  - `addressCountry[string]`: . Model: [https://schema.org/addressCountry.](https://schema.org/addressCountry.)
- `infrastructureType[uri]`: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary. Inherited from Facility.
- `belongsTo[uri]`: Territorial unit the station belongs to. Inherited from Facility.
- `containsFacility[array]`: Other Facility entities physically contained within this one. Inherited from Facility.
- `hasObservationPoint[array]`: The ObservationPoint(s) associated with this station. Inherited from Facility.
- `hasRegisteredOwner[uri]`: The Organization that is the registered owner of this station. Inherited from Facility.
- `openingHours[string]`: Inherited from Facility. Model: [https://schema.org/openingHours](https://schema.org/openingHours)
- `hasDock[array]`: The Dock(s) that belong to this station (edintvc:hasDock).
- `operatedBy[uri]`: The Organization that operates this station (edintvc:operatedBy).
- `stationState[string]`: The station's operational state, from the StationState controlled vocabulary (edintvc:stationState).
- `closureDate[date]`: Date when the station ceases operation (edintvc:closureDate).
- `comissioningDate[date]`: Date the station was certified and officially put into service (edintvc:comissioningDate -- property name copied verbatim from the source, including its apparent typo for 'commissioningDate').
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
SharedVehicleStation:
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
      - SharedVehicleStation
      description: NGSI-LD Entity type. It must be equal to 'SharedVehicleStation'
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
      description: The mailing address.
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
      description: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary. Inherited from Facility.
      x-ngsi:
        type: Relationship
    belongsTo:
      type: string
      format: uri
      description: Territorial unit the station belongs to. Inherited from Facility.
      x-ngsi:
        type: Relationship
    containsFacility:
      type: array
      items:
        type: string
        format: uri
      description: Other Facility entities physically contained within this one. Inherited from Facility.
      x-ngsi:
        type: Relationship
    hasObservationPoint:
      type: array
      items:
        type: string
        format: uri
      description: The ObservationPoint(s) associated with this station. Inherited from Facility.
      x-ngsi:
        type: Relationship
    hasRegisteredOwner:
      type: string
      format: uri
      description: The Organization that is the registered owner of this station. Inherited from Facility.
      x-ngsi:
        type: Relationship
    openingHours:
      type: string
      description: Inherited from Facility.
      x-ngsi:
        type: Property
        model: https://schema.org/openingHours
    hasDock:
      type: array
      items:
        type: string
        format: uri
      description: The Dock(s) that belong to this station (edintvc:hasDock).
      x-ngsi:
        type: Relationship
    operatedBy:
      type: string
      format: uri
      description: The Organization that operates this station (edintvc:operatedBy).
      x-ngsi:
        type: Relationship
    stationState:
      type: string
      enum:
      - Operative
      - NotOperative
      description: The station's operational state, from the StationState controlled vocabulary (edintvc:stationState).
      x-ngsi:
        type: Property
    closureDate:
      type: string
      format: date
      description: Date when the station ceases operation (edintvc:closureDate).
      x-ngsi:
        type: Property
    comissioningDate:
      type: string
      format: date
      description: Date the station was certified and officially put into service (edintvc:comissioningDate -- property name copied verbatim from the source, including its apparent typo for 'commissioningDate').
      x-ngsi:
        type: Property
  type: object
  description: Place where you can both leave and pick up shared vehicles, composed of docks (edintvc:SharedVehicleStation, subclass of sosa:Platform, sosa:FeatureOfInterest and edint-infraestructura's Facility). Not the same entity as this candidate family's existing BikeSharingStation (edint-infraestructura) -- see standard-metadata.yaml.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-vehiculos-compartidos/models/SharedVehicleStation/schema.json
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

#### SharedVehicleStation NGSI-v2 key-values Example

Here is an example of a SharedVehicleStation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SharedVehicleStation:BiciMAD-001",
  "type": "SharedVehicleStation",
  "name": "BiciMAD - Puerta del Sol",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7038,
      40.4169
    ]
  },
  "operatedBy": "urn:ngsi-ld:Organization:10047540",
  "stationState": "Operative",
  "comissioningDate": "2014-06-23",
  "hasDock": [
    "urn:ngsi-ld:Dock:BiciMAD-001-01",
    "urn:ngsi-ld:Dock:BiciMAD-001-02"
  ]
}
```

</details>

#### SharedVehicleStation NGSI-v2 normalized Example

Here is an example of a SharedVehicleStation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SharedVehicleStation:BiciMAD-001",
  "type": "SharedVehicleStation",
  "name": {
    "type": "Text",
    "value": "BiciMAD - Puerta del Sol"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4169
      ]
    }
  },
  "operatedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:10047540"
  },
  "stationState": {
    "type": "Text",
    "value": "Operative"
  },
  "comissioningDate": {
    "type": "DateTime",
    "value": "2014-06-23"
  },
  "hasDock": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Dock:BiciMAD-001-01",
      "urn:ngsi-ld:Dock:BiciMAD-001-02"
    ]
  }
}
```

</details>

#### SharedVehicleStation NGSI-LD key-values Example

Here is an example of a SharedVehicleStation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SharedVehicleStation:BiciMAD-001",
  "type": "SharedVehicleStation",
  "name": "BiciMAD - Puerta del Sol",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7038,
      40.4169
    ]
  },
  "operatedBy": "urn:ngsi-ld:Organization:10047540",
  "stationState": "Operative",
  "comissioningDate": "2014-06-23",
  "hasDock": [
    "urn:ngsi-ld:Dock:BiciMAD-001-01",
    "urn:ngsi-ld:Dock:BiciMAD-001-02"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-vehiculos-compartidos/models/SharedVehicleStation/context.jsonld"
  ]
}
```

</details>

#### SharedVehicleStation NGSI-LD normalized Example

Here is an example of a SharedVehicleStation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SharedVehicleStation:BiciMAD-001",
  "type": "SharedVehicleStation",
  "name": {
    "type": "Property",
    "value": "BiciMAD - Puerta del Sol"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-vehiculos-compartidos"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4169
      ]
    }
  },
  "operatedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:10047540"
  },
  "stationState": {
    "type": "Property",
    "value": "Operative"
  },
  "comissioningDate": {
    "type": "Property",
    "value": "2014-06-23"
  },
  "hasDock": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Dock:BiciMAD-001-01",
      "urn:ngsi-ld:Dock:BiciMAD-001-02"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-vehiculos-compartidos/models/SharedVehicleStation/context.jsonld"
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
