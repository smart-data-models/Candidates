<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Hotel
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Hotel, a specialization of AccommodationEstablishment (estur:AccommodationEstablishment via TourismOrRelatedFacility, SEGITTUR Core Tourism Ontology). NOTE: the source repository's README uses the misspelling 'AccomodationEstablishment' (single 'm'); the authoritative ontology spells it 'AccommodationEstablishment' (double 'm'), which is used throughout this candidate.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Hotel'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `name[string]`: Name of this accommodation establishment (estur:name). Model: [https://schema.org/name](https://schema.org/name)
- `registrationNumber[string]`: Official tourism registration number of the establishment (estur:registrationNumber).
- `numberOfAccommodationUnits[integer]`: Number of accommodation units (rooms/apartments) (estur:numberOfAccommodationUnits). NOTE: the real open-data example this was translated from used the misspelled term 'numberOfAccomodationUnits' (single 'm'), which does not exist in the authoritative SEGITTUR ontology; the correctly spelled 'numberOfAccommodationUnits' is used here.
- `numberOfBeds[integer]`: Number of beds (estur:numberOfBeds).
- `checkInHours[string]`: Check-in hours, e.g. '15:00' (estur:checkInHours).
- `checkOutHours[string]`: Check-out hours, e.g. '12:00' (estur:checkOutHours).
- `autonomousCheckIn[boolean]`: Whether autonomous (unattended) check-in is available (estur:autonomousCheckIn).
- `hasPriceClass[uri]`: Reference to a concept of the PriceClass controlled vocabulary (estur:hasPriceClass). Kept as a Relationship to the concept URI rather than an enumerated Property; see https://ontologia.segittur.es/turismo/kos/priceclass/ for the full vocabulary.
- `offersAdditionalAccommodationService[array]`: Additional services offered (e.g. restaurant, pool), from the AccommodationService controlled vocabulary (estur:offersAdditionalAccommodationService). See https://ontologia.segittur.es/turismo/kos/accommodationservice/ for the full vocabulary.
- `typeOfAccommodationRate[array]`: The types of rate offered (e.g. accommodation only, breakfast, half board, full board), from the AccommodationRateType controlled vocabulary (estur:typeOfAccommodationRate). NOTE: the real open-data example this was translated from used the term 'offersAccommodationRateType', which does not exist in the authoritative SEGITTUR ontology; the correct 'typeOfAccommodationRate' is used here. See https://ontologia.segittur.es/turismo/kos/accomodationratetype/ for the full vocabulary.
- `accommodationUnitCategory[uri]`: Reference to a concept of the AccommodationUnitCategory controlled vocabulary (estur:accommodationUnitCategory).
- `offersAdditionalTouristOrRelatedFacility[array]`: Additional tourist or related facility services offered (estur:offersAdditionalTouristOrRelatedFacility).
- `accommodationRating[uri]`: The Rating of this accommodation establishment (estur:accommodationRating).
- `hasLocation[uri]`: The Location of this accommodation establishment (estur:hasLocation).
- `hasContactPoint[uri]`: The ContactPoint of this accommodation establishment (estur:hasContactPoint).
- `hasDescription[uri]`: The Description of this accommodation establishment (estur:hasDescription).
- `hasBookingChannel[array]`: The BookingChannel(s) through which this accommodation can be booked (estur:hasBookingChannel). NOTE: the source ontology's own domain declaration for hasBookingChannel (TourismOrganisation/TourismResource/TourismService) does not formally include AccommodationEstablishment's actual superclass chain (TourismOrRelatedFacility/Place/TourismEntity) — a domain/usage inconsistency in the ontology itself. This property is included here because the ontology's own documentation example uses it directly on a Hotel instance.
- `hasMultimedia[array]`: Multimedia resources associated with this establishment (estur:hasMultimedia).
- `hasOpeningHours[uri]`: The opening hours of this establishment (estur:hasOpeningHours).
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
Hotel:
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
      - Hotel
      description: NGSI-LD Entity type. It must be equal to 'Hotel'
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
      description: Timestamp of the last modification of the entity.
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    name:
      type: string
      description: Name of this accommodation establishment (estur:name).
      x-ngsi:
        type: Property
        model: https://schema.org/name
    registrationNumber:
      type: string
      description: Official tourism registration number of the establishment (estur:registrationNumber).
      x-ngsi:
        type: Property
    numberOfAccommodationUnits:
      type: integer
      description: 'Number of accommodation units (rooms/apartments) (estur:numberOfAccommodationUnits). NOTE: the real open-data example this was translated from used the misspelled term ''numberOfAccomodationUnits'' (single ''m''), which does not exist in the authoritative SEGITTUR ontology; the correctly spelled ''numberOfAccommodationUnits'' is used here.'
      x-ngsi:
        type: Property
    numberOfBeds:
      type: integer
      description: Number of beds (estur:numberOfBeds).
      x-ngsi:
        type: Property
    checkInHours:
      type: string
      description: Check-in hours, e.g. '15:00' (estur:checkInHours).
      x-ngsi:
        type: Property
    checkOutHours:
      type: string
      description: Check-out hours, e.g. '12:00' (estur:checkOutHours).
      x-ngsi:
        type: Property
    autonomousCheckIn:
      type: boolean
      description: Whether autonomous (unattended) check-in is available (estur:autonomousCheckIn).
      x-ngsi:
        type: Property
    hasPriceClass:
      type: string
      format: uri
      description: Reference to a concept of the PriceClass controlled vocabulary (estur:hasPriceClass). Kept as a Relationship to the concept URI rather than an enumerated Property; see https://ontologia.segittur.es/turismo/kos/priceclass/ for the full vocabulary.
      x-ngsi:
        type: Relationship
    offersAdditionalAccommodationService:
      type: array
      items:
        type: string
        format: uri
      description: Additional services offered (e.g. restaurant, pool), from the AccommodationService controlled vocabulary (estur:offersAdditionalAccommodationService). See https://ontologia.segittur.es/turismo/kos/accommodationservice/ for the full vocabulary.
      x-ngsi:
        type: Relationship
    typeOfAccommodationRate:
      type: array
      items:
        type: string
        format: uri
      description: 'The types of rate offered (e.g. accommodation only, breakfast, half board, full board), from the AccommodationRateType controlled vocabulary (estur:typeOfAccommodationRate). NOTE: the real open-data example this was translated from used the term ''offersAccommodationRateType'', which does not exist in the authoritative SEGITTUR ontology; the correct ''typeOfAccommodationRate'' is used here. See https://ontologia.segittur.es/turismo/kos/accomodationratetype/ for the full vocabulary.'
      x-ngsi:
        type: Relationship
    accommodationUnitCategory:
      type: string
      format: uri
      description: Reference to a concept of the AccommodationUnitCategory controlled vocabulary (estur:accommodationUnitCategory).
      x-ngsi:
        type: Relationship
    offersAdditionalTouristOrRelatedFacility:
      type: array
      items:
        type: string
        format: uri
      description: Additional tourist or related facility services offered (estur:offersAdditionalTouristOrRelatedFacility).
      x-ngsi:
        type: Relationship
    accommodationRating:
      type: string
      format: uri
      description: The Rating of this accommodation establishment (estur:accommodationRating).
      x-ngsi:
        type: Relationship
    hasLocation:
      type: string
      format: uri
      description: The Location of this accommodation establishment (estur:hasLocation).
      x-ngsi:
        type: Relationship
    hasContactPoint:
      type: string
      format: uri
      description: The ContactPoint of this accommodation establishment (estur:hasContactPoint).
      x-ngsi:
        type: Relationship
    hasDescription:
      type: string
      format: uri
      description: The Description of this accommodation establishment (estur:hasDescription).
      x-ngsi:
        type: Relationship
    hasBookingChannel:
      type: array
      items:
        type: string
        format: uri
      description: 'The BookingChannel(s) through which this accommodation can be booked (estur:hasBookingChannel). NOTE: the source ontology''s own domain declaration for hasBookingChannel (TourismOrganisation/TourismResource/TourismService) does not formally include AccommodationEstablishment''s actual superclass chain (TourismOrRelatedFacility/Place/TourismEntity) — a domain/usage inconsistency in the ontology itself. This property is included here because the ontology''s own documentation example uses it directly on a Hotel instance.'
      x-ngsi:
        type: Relationship
    hasMultimedia:
      type: array
      items:
        type: string
        format: uri
      description: Multimedia resources associated with this establishment (estur:hasMultimedia).
      x-ngsi:
        type: Relationship
    hasOpeningHours:
      type: string
      format: uri
      description: The opening hours of this establishment (estur:hasOpeningHours).
      x-ngsi:
        type: Relationship
  type: object
  description: 'Hotel, a specialization of AccommodationEstablishment (estur:AccommodationEstablishment via TourismOrRelatedFacility, SEGITTUR Core Tourism Ontology). NOTE: the source repository''s README uses the misspelling ''AccomodationEstablishment'' (single ''m''); the authoritative ontology spells it ''AccommodationEstablishment'' (double ''m''), which is used throughout this candidate.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SEGITTUR,Tourism
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Hotel/schema.json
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

#### Hotel NGSI-v2 key-values Example

Here is an example of a Hotel in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Hotel:aragon-1",
  "type": "Hotel",
  "name": "ENCANTO TARAZONA",
  "dateCreated": "2026-07-23T00:00:00Z",
  "registrationNumber": "H-ZARAGOZA-21-006",
  "numberOfAccommodationUnits": 16,
  "numberOfBeds": 26,
  "accommodationRating": "urn:ngsi-ld:Rating:aragon-1",
  "hasContactPoint": "urn:ngsi-ld:ContactPoint:aragon-1",
  "hasDescription": "urn:ngsi-ld:Description:aragon-1",
  "hasLocation": "urn:ngsi-ld:Location:aragon-1"
}
```

</details>

#### Hotel NGSI-v2 normalized Example

Here is an example of a Hotel in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Hotel:aragon-1",
  "type": "Hotel",
  "name": {
    "type": "Text",
    "value": "ENCANTO TARAZONA"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-07-23T00:00:00Z"
  },
  "registrationNumber": {
    "type": "Text",
    "value": "H-ZARAGOZA-21-006"
  },
  "numberOfAccommodationUnits": {
    "type": "Number",
    "value": 16
  },
  "numberOfBeds": {
    "type": "Number",
    "value": 26
  },
  "accommodationRating": {
    "type": "URL",
    "value": "urn:ngsi-ld:Rating:aragon-1"
  },
  "hasContactPoint": {
    "type": "URL",
    "value": "urn:ngsi-ld:ContactPoint:aragon-1"
  },
  "hasDescription": {
    "type": "URL",
    "value": "urn:ngsi-ld:Description:aragon-1"
  },
  "hasLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:Location:aragon-1"
  }
}
```

</details>

#### Hotel NGSI-LD key-values Example

Here is an example of a Hotel in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Hotel:aragon-1",
  "type": "Hotel",
  "name": "ENCANTO TARAZONA",
  "dateCreated": "2026-07-23T00:00:00Z",
  "registrationNumber": "H-ZARAGOZA-21-006",
  "numberOfAccommodationUnits": 16,
  "numberOfBeds": 26,
  "accommodationRating": "urn:ngsi-ld:Rating:aragon-1",
  "hasContactPoint": "urn:ngsi-ld:ContactPoint:aragon-1",
  "hasDescription": "urn:ngsi-ld:Description:aragon-1",
  "hasLocation": "urn:ngsi-ld:Location:aragon-1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Hotel/context.jsonld"
  ]
}
```

</details>

#### Hotel NGSI-LD normalized Example

Here is an example of a Hotel in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Hotel:aragon-1",
  "type": "Hotel",
  "name": {
    "type": "Property",
    "value": "ENCANTO TARAZONA"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-07-23T00:00:00Z"
  },
  "registrationNumber": {
    "type": "Property",
    "value": "H-ZARAGOZA-21-006"
  },
  "numberOfAccommodationUnits": {
    "type": "Property",
    "value": 16
  },
  "numberOfBeds": {
    "type": "Property",
    "value": 26
  },
  "accommodationRating": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Rating:aragon-1"
  },
  "hasContactPoint": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ContactPoint:aragon-1"
  },
  "hasDescription": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Description:aragon-1"
  },
  "hasLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Location:aragon-1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-turismo/models/Hotel/context.jsonld"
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
