<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Parking
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Parking for different types of vehicles, on-street or off-street, public or private (edintapar:Parking, subclass of edintinf:Facility). Collapses the source ontology's two concrete subclasses (OnStreetParking, OffStreetParking) into a single entity with a parkingType discriminator, since the source's own real example data never instantiates bare Parking directly and OnStreetParking's only distinguishing property (isPartOfZone) is small enough to keep as an always-optional field rather than a second entity type.**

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
- `infrastructureType[uri]`: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary. Inherited from Facility.
- `belongsTo[uri]`: Territorial unit (e.g. city district / 'Barrio') the parking belongs to. Inherited from Facility.
- `containsFacility[array]`: Other Facility entities physically contained within this one. Inherited from Facility.
- `hasObservationPoint[array]`: The ObservationPoint(s) associated with this parking, where access sensors are deployed (edint-infraestructura's ObservationPoint). Inherited from Facility; this is the ontology's own stated link between Parking and the Infrastructure ontology's sensor representation.
- `hasRegisteredOwner[uri]`: The Organization that is the registered owner of this parking (edint-infraestructura's Organization). Inherited from Facility.
- `openingHours[string]`: The general opening hours, e.g. 'Mo-Fr 09:00-21:00; Sa 09:00-15:00'. Inherited from Facility. Model: [https://schema.org/openingHours](https://schema.org/openingHours)
- `accessibility[string]`: Accessibility of the parking. Inherited from Facility (added there in source ontology v0.2.1).
- `isCadastralProperty[uri]`: Reference to the corresponding CadastralProperty entity in the city registry. Inherited from Facility (added there in source ontology v0.2.1).
- `locatedInZone[uri]`: Reference to the RegulatedZone the parking is located in (edint-zona-regulatoria's RegulatedZone). Inherited from Facility (added there in source ontology v0.2.1).
- `parkingType[string]`: Whether this is on-street parking (edintapar:OnStreetParking) or off-street parking (edintapar:OffStreetParking) -- the source ontology's only two concrete subclasses of Parking, collapsed into a single entity since bare 'Parking' is never directly instantiated in the source's own real example data. 'isPartOfZone' below only applies when this is 'OnStreet'.
- `isPartOfZone[uri]`: The RegulatedParkingZone this (on-street) parking belongs to (edintapar:isPartOfZone, edint-zona-regulatoria's RegulatedZone with zoneType=RegulatedParkingZone). Only declared on OnStreetParking in the source ontology; only meaningful when parkingType is 'OnStreet'.
- `hasParkingFee[uri]`: The ParkingFee that applies to this parking (edintapar:hasParkingFee).
- `hasParkingSpot[array]`: The individual ParkingSpot(s) this parking contains (edintapar:hasParkingSpot).
- `hasSpotsByParkingPermitType[array]`: Group(s) of parking spots by permit type, e.g. resident, rotation (edintapar:hasSpotsByParkingPermitType, ParkingSpotsByPermitType).
- `hasSpotsByVehicleType[array]`: Group(s) of parking spots by vehicle type, e.g. cars, motorcycles (edintapar:hasSpotsByVehicleType, ParkingSpotsByVehicleType).
- `numberOfParkingSpots[integer]`: Total number of parking spots in this parking (edintapar:numberOfParkingSpots).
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
      description: Reference to a concept of edint-infraestructura's InfrastructureType controlled vocabulary. Inherited from Facility.
      x-ngsi:
        type: Relationship
    belongsTo:
      type: string
      format: uri
      description: Territorial unit (e.g. city district / 'Barrio') the parking belongs to. Inherited from Facility.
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
      description: The ObservationPoint(s) associated with this parking, where access sensors are deployed (edint-infraestructura's ObservationPoint). Inherited from Facility; this is the ontology's own stated link between Parking and the Infrastructure ontology's sensor representation.
      x-ngsi:
        type: Relationship
    hasRegisteredOwner:
      type: string
      format: uri
      description: The Organization that is the registered owner of this parking (edint-infraestructura's Organization). Inherited from Facility.
      x-ngsi:
        type: Relationship
    openingHours:
      type: string
      description: The general opening hours, e.g. 'Mo-Fr 09:00-21:00; Sa 09:00-15:00'. Inherited from Facility.
      x-ngsi:
        type: Property
        model: https://schema.org/openingHours
    accessibility:
      type: string
      description: Accessibility of the parking. Inherited from Facility (added there in source ontology v0.2.1).
      x-ngsi:
        type: Property
    isCadastralProperty:
      type: string
      format: uri
      description: Reference to the corresponding CadastralProperty entity in the city registry. Inherited from Facility (added there in source ontology v0.2.1).
      x-ngsi:
        type: Relationship
    locatedInZone:
      type: string
      format: uri
      description: Reference to the RegulatedZone the parking is located in (edint-zona-regulatoria's RegulatedZone). Inherited from Facility (added there in source ontology v0.2.1).
      x-ngsi:
        type: Relationship
    parkingType:
      type: string
      enum:
      - OnStreet
      - OffStreet
      description: Whether this is on-street parking (edintapar:OnStreetParking) or off-street parking (edintapar:OffStreetParking) -- the source ontology's only two concrete subclasses of Parking, collapsed into a single entity since bare 'Parking' is never directly instantiated in the source's own real example data. 'isPartOfZone' below only applies when this is 'OnStreet'.
      x-ngsi:
        type: Property
    isPartOfZone:
      type: string
      format: uri
      description: The RegulatedParkingZone this (on-street) parking belongs to (edintapar:isPartOfZone, edint-zona-regulatoria's RegulatedZone with zoneType=RegulatedParkingZone). Only declared on OnStreetParking in the source ontology; only meaningful when parkingType is 'OnStreet'.
      x-ngsi:
        type: Relationship
    hasParkingFee:
      type: string
      format: uri
      description: The ParkingFee that applies to this parking (edintapar:hasParkingFee).
      x-ngsi:
        type: Relationship
    hasParkingSpot:
      type: array
      items:
        type: string
        format: uri
      description: The individual ParkingSpot(s) this parking contains (edintapar:hasParkingSpot).
      x-ngsi:
        type: Relationship
    hasSpotsByParkingPermitType:
      type: array
      items:
        type: string
        format: uri
      description: Group(s) of parking spots by permit type, e.g. resident, rotation (edintapar:hasSpotsByParkingPermitType, ParkingSpotsByPermitType).
      x-ngsi:
        type: Relationship
    hasSpotsByVehicleType:
      type: array
      items:
        type: string
        format: uri
      description: Group(s) of parking spots by vehicle type, e.g. cars, motorcycles (edintapar:hasSpotsByVehicleType, ParkingSpotsByVehicleType).
      x-ngsi:
        type: Relationship
    numberOfParkingSpots:
      type: integer
      description: Total number of parking spots in this parking (edintapar:numberOfParkingSpots).
      x-ngsi:
        type: Property
  type: object
  description: Parking for different types of vehicles, on-street or off-street, public or private (edintapar:Parking, subclass of edintinf:Facility). Collapses the source ontology's two concrete subclasses (OnStreetParking, OffStreetParking) into a single entity with a parkingType discriminator, since the source's own real example data never instantiates bare Parking directly and OnStreetParking's only distinguishing property (isPartOfZone) is small enough to keep as an always-optional field rather than a second entity type.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-aparcamiento/models/Parking/schema.json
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

#### Parking NGSI-v2 key-values Example

Here is an example of a Parking in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:parking-mad-101",
  "type": "Parking",
  "name": "Parking Calle Serrano",
  "description": "SER Madrid - Zona Azul de rotación en Distrito Salamanca.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento",
  "address": {
    "streetAddress": "Calle de Serrano",
    "addressLocality": "Madrid",
    "postalCode": "28001",
    "addressRegion": "Madrid",
    "addressCountry": "ES"
  },
  "openingHours": "Mo-Fr 09:00-21:00; Sa 09:00-15:00",
  "belongsTo": "urn:ngsi-ld:Barrio:SALAMANCA",
  "hasObservationPoint": [
    "urn:ngsi-ld:ObservationPoint:obs-mad-99"
  ],
  "hasRegisteredOwner": "urn:ngsi-ld:Organization:parking-mad-101",
  "parkingType": "OnStreet",
  "isPartOfZone": "urn:ngsi-ld:RegulatedZone:ser-salamanca",
  "hasParkingFee": "urn:ngsi-ld:ParkingFee:ser-azul-distrito4",
  "hasSpotsByParkingPermitType": [
    "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul"
  ],
  "hasSpotsByVehicleType": [
    "urn:ngsi-ld:ParkingSpotsByVehicleType:count-m-101"
  ]
}
```

</details>

#### Parking NGSI-v2 normalized Example

Here is an example of a Parking in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:parking-mad-101",
  "type": "Parking",
  "name": {
    "type": "Text",
    "value": "Parking Calle Serrano"
  },
  "description": {
    "type": "Text",
    "value": "SER Madrid - Zona Azul de rotación en Distrito Salamanca."
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento"
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "Calle de Serrano",
      "addressLocality": "Madrid",
      "postalCode": "28001",
      "addressRegion": "Madrid",
      "addressCountry": "ES"
    }
  },
  "openingHours": {
    "type": "Text",
    "value": "Mo-Fr 09:00-21:00; Sa 09:00-15:00"
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Barrio:SALAMANCA"
  },
  "hasObservationPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ObservationPoint:obs-mad-99"
    ]
  },
  "hasRegisteredOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:parking-mad-101"
  },
  "parkingType": {
    "type": "Text",
    "value": "OnStreet"
  },
  "isPartOfZone": {
    "type": "URL",
    "value": "urn:ngsi-ld:RegulatedZone:ser-salamanca"
  },
  "hasParkingFee": {
    "type": "URL",
    "value": "urn:ngsi-ld:ParkingFee:ser-azul-distrito4"
  },
  "hasSpotsByParkingPermitType": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul"
    ]
  },
  "hasSpotsByVehicleType": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ParkingSpotsByVehicleType:count-m-101"
    ]
  }
}
```

</details>

#### Parking NGSI-LD key-values Example

Here is an example of a Parking in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:parking-mad-101",
  "type": "Parking",
  "name": "Parking Calle Serrano",
  "description": "SER Madrid - Zona Azul de rotación en Distrito Salamanca.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento",
  "address": {
    "streetAddress": "Calle de Serrano",
    "addressLocality": "Madrid",
    "postalCode": "28001",
    "addressRegion": "Madrid",
    "addressCountry": "ES"
  },
  "openingHours": "Mo-Fr 09:00-21:00; Sa 09:00-15:00",
  "belongsTo": "urn:ngsi-ld:Barrio:SALAMANCA",
  "hasObservationPoint": [
    "urn:ngsi-ld:ObservationPoint:obs-mad-99"
  ],
  "hasRegisteredOwner": "urn:ngsi-ld:Organization:parking-mad-101",
  "parkingType": "OnStreet",
  "isPartOfZone": "urn:ngsi-ld:RegulatedZone:ser-salamanca",
  "hasParkingFee": "urn:ngsi-ld:ParkingFee:ser-azul-distrito4",
  "hasSpotsByParkingPermitType": [
    "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul"
  ],
  "hasSpotsByVehicleType": [
    "urn:ngsi-ld:ParkingSpotsByVehicleType:count-m-101"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-aparcamiento/models/Parking/context.jsonld"
  ]
}
```

</details>

#### Parking NGSI-LD normalized Example

Here is an example of a Parking in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Parking:parking-mad-101",
  "type": "Parking",
  "name": {
    "type": "Property",
    "value": "Parking Calle Serrano"
  },
  "description": {
    "type": "Property",
    "value": "SER Madrid - Zona Azul de rotación en Distrito Salamanca."
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-aparcamiento"
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "Calle de Serrano",
      "addressLocality": "Madrid",
      "postalCode": "28001",
      "addressRegion": "Madrid",
      "addressCountry": "ES"
    }
  },
  "openingHours": {
    "type": "Property",
    "value": "Mo-Fr 09:00-21:00; Sa 09:00-15:00"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Barrio:SALAMANCA"
  },
  "hasObservationPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ObservationPoint:obs-mad-99"
    ]
  },
  "hasRegisteredOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:parking-mad-101"
  },
  "parkingType": {
    "type": "Property",
    "value": "OnStreet"
  },
  "isPartOfZone": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RegulatedZone:ser-salamanca"
  },
  "hasParkingFee": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ParkingFee:ser-azul-distrito4"
  },
  "hasSpotsByParkingPermitType": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ParkingSpotsByPermitType:plaza-azul"
    ]
  },
  "hasSpotsByVehicleType": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ParkingSpotsByVehicleType:count-m-101"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-aparcamiento/models/Parking/context.jsonld"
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
