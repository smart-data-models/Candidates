<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Parking
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Facility specialization for on-street and off-street parking areas. The source ontology (edintinf:Parking) defines no attributes beyond those inherited from Facility; it is distinguished only by its NGSI-LD type and, typically, its infrastructureType value. NOTE: this concept is likely to overlap with the already-existing official Smart Data Models 'dataModel.Parking' subject (e.g. OffStreetParking/OnStreetParking) — check for duplication before promoting this candidate.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Parking'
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
- `infrastructureType[uri]`: Reference to a concept of the InfrastructureType controlled vocabulary (234 concepts covering education, culture, sports, health, social and parking facility types; see kos/skos-InfrastructureType.ttl in the source ontology). Too large to enumerate as a fixed list; kept as a Relationship to the concept URI.
- `belongsTo[uri]`: Territorial unit (e.g. city district / 'Barrio') the facility belongs to. Defined in an external territorial ontology not included in the source repository; kept as an opaque Relationship.
- `containsFacility[array]`: Other Facility entities physically contained within this one (e.g. an exhibition hall inside a cultural center).
- `hasObservationPoint[array]`: The ObservationPoint(s) associated with this facility, where access or counting sensors are deployed.
- `hasRegisteredOwner[uri]`: The Organization that is the registered owner of this facility.
- `openingHours[string]`: The general opening hours, e.g. 'Mo,Tu,We,Th,Fr 08:00-18:00'. Model: [https://schema.org/openingHours](https://schema.org/openingHours)
- `regularActivity[array]`: Regular activity offered at the facility, from the RegularActivity controlled vocabulary.
- `publicService[array]`: Public service provided by the facility, from the PublicService controlled vocabulary.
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
Parking:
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
      - Parking
      description: NGSI-LD Entity type. It must be equal to 'Parking'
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
      description: Reference to a concept of the InfrastructureType controlled vocabulary (234 concepts covering education, culture, sports, health, social and parking facility types; see kos/skos-InfrastructureType.ttl in the source ontology). Too large to enumerate as a fixed list; kept as a Relationship to the concept URI.
      x-ngsi:
        type: Relationship
    belongsTo:
      type: string
      format: uri
      description: Territorial unit (e.g. city district / 'Barrio') the facility belongs to. Defined in an external territorial ontology not included in the source repository; kept as an opaque Relationship.
      x-ngsi:
        type: Relationship
    containsFacility:
      type: array
      items:
        type: string
        format: uri
      description: Other Facility entities physically contained within this one (e.g. an exhibition hall inside a cultural center).
      x-ngsi:
        type: Relationship
    hasObservationPoint:
      type: array
      items:
        type: string
        format: uri
      description: The ObservationPoint(s) associated with this facility, where access or counting sensors are deployed.
      x-ngsi:
        type: Relationship
    hasRegisteredOwner:
      type: string
      format: uri
      description: The Organization that is the registered owner of this facility.
      x-ngsi:
        type: Relationship
    openingHours:
      type: string
      description: The general opening hours, e.g. 'Mo,Tu,We,Th,Fr 08:00-18:00'.
      x-ngsi:
        type: Property
        model: https://schema.org/openingHours
    regularActivity:
      type: array
      items:
        type: string
        enum:
        - CulturalCenterActivity
        - Exhibition
        - Concert
        - Theatre
        - Workshop
        description: Regular activity offered at the facility, from the RegularActivity controlled vocabulary.
        x-ngsi:
          type: Property
      description: Regular activity offered at the facility, from the RegularActivity controlled vocabulary.
      x-ngsi:
        type: Property
    publicService:
      type: array
      items:
        type: string
        enum:
        - ComplementaryService
        - WifiZone
        - PhoneSupport
        - Cafeteria
        - HealthFacilityService
        - MedicalAndNursingCare
        - HealthPrograms
        - DiagnosisAndMinorSurgery
        - PhysiotherapyAndRehabilitation
        description: Public service provided by the facility, from the PublicService controlled vocabulary.
        x-ngsi:
          type: Property
      description: Public service provided by the facility, from the PublicService controlled vocabulary.
      x-ngsi:
        type: Property
  type: object
  description: 'A Facility specialization for on-street and off-street parking areas. The source ontology (edintinf:Parking) defines no attributes beyond those inherited from Facility; it is distinguished only by its NGSI-LD type and, typically, its infrastructureType value. NOTE: this concept is likely to overlap with the already-existing official Smart Data Models ''dataModel.Parking'' subject (e.g. OffStreetParking/OnStreetParking) — check for duplication before promoting this candidate.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/Parking/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-SA-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Parking NGSI-v2 key-values Example

Here is an example of a Parking in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:APR0034",
  "type": "Parking",
  "name": "Aparcamiento Plaza de España",
  "dateCreated": "2026-02-01T00:00:00Z",
  "address": {
    "streetAddress": "Plaza de España, 5",
    "addressLocality": "Madrid",
    "postalCode": "28008",
    "addressCountry": "ES"
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7123,
      40.4238
    ]
  },
  "infrastructureType": "https://edint.es/kos/InfrastructureType/AparcamientosSubterraneos",
  "hasObservationPoint": [
    "urn:ngsi-ld:ObservationPoint:2201"
  ],
  "hasRegisteredOwner": "urn:ngsi-ld:Organization:EMT-Madrid"
}
```

</details>

#### Parking NGSI-v2 normalized Example

Here is an example of a Parking in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:APR0034",
  "type": "Parking",
  "name": {
    "type": "Text",
    "value": "Aparcamiento Plaza de España"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-02-01T00:00:00Z"
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "Plaza de España, 5",
      "addressLocality": "Madrid",
      "postalCode": "28008",
      "addressCountry": "ES"
    }
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7123,
        40.4238
      ]
    }
  },
  "infrastructureType": {
    "type": "URL",
    "value": "https://edint.es/kos/InfrastructureType/AparcamientosSubterraneos"
  },
  "hasObservationPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ObservationPoint:2201"
    ]
  },
  "hasRegisteredOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:EMT-Madrid"
  }
}
```

</details>

#### Parking NGSI-LD key-values Example

Here is an example of a Parking in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:APR0034",
  "type": "Parking",
  "name": "Aparcamiento Plaza de España",
  "dateCreated": "2026-02-01T00:00:00Z",
  "address": {
    "streetAddress": "Plaza de España, 5",
    "addressLocality": "Madrid",
    "postalCode": "28008",
    "addressCountry": "ES"
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7123,
      40.4238
    ]
  },
  "infrastructureType": "https://edint.es/kos/InfrastructureType/AparcamientosSubterraneos",
  "hasObservationPoint": [
    "urn:ngsi-ld:ObservationPoint:2201"
  ],
  "hasRegisteredOwner": "urn:ngsi-ld:Organization:EMT-Madrid",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/Parking/context.jsonld"
  ]
}
```

</details>

#### Parking NGSI-LD normalized Example

Here is an example of a Parking in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:APR0034",
  "type": "Parking",
  "name": {
    "type": "Property",
    "value": "Aparcamiento Plaza de España"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-02-01T00:00:00Z"
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "Plaza de España, 5",
      "addressLocality": "Madrid",
      "postalCode": "28008",
      "addressCountry": "ES"
    }
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7123,
        40.4238
      ]
    }
  },
  "infrastructureType": {
    "type": "Relationship",
    "object": "https://edint.es/kos/InfrastructureType/AparcamientosSubterraneos"
  },
  "hasObservationPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ObservationPoint:2201"
    ]
  },
  "hasRegisteredOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:EMT-Madrid"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/Parking/context.jsonld"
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
