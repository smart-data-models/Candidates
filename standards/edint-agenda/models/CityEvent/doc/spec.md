<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CityEvent
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An event that will take place in a city, e.g. a cultural, sports or social activity published in a municipal public agenda (edintagenda:CityEvent, subclass of geosparql:Feature and schema:Event).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CityEvent'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the event in the source data (dct:identifier), e.g. '50280843'.
- `startDate[date-time]`: The date and time the event starts (schema:startDate). Inherited from Event. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `endDate[date-time]`: The date and time the event ends (schema:endDate). Inherited from Event. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `address[object]`: The mailing address of the event venue. Model: [https://schema.org/address](https://schema.org/address)
  - `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
  - `addressLocality[string]`: . Model: [https://schema.org/addressLocality.](https://schema.org/addressLocality.)
  - `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
  - `addressRegion[string]`: . Model: [https://schema.org/addressRegion.](https://schema.org/addressRegion.)
  - `addressCountry[string]`: . Model: [https://schema.org/addressCountry.](https://schema.org/addressCountry.)
- `isAccessibleForFree[boolean]`: Whether attending the event is free of charge. Not formally declared as a property in this ontology's own ontology.ttl, but used in the source's own real example data (reusing the genuine schema.org term directly); included per that real usage. Model: [https://schema.org/isAccessibleForFree](https://schema.org/isAccessibleForFree)
- `eventStatus[string]`: Current status of the event, from the EventStatus controlled vocabulary. NOTE: this ontology's own ontology.ttl formally declares an 'eventStatus' property under its own agenda# namespace, but the source's own real example data instead uses the genuine schema.org 'eventStatus' term directly. Modeled here under schema:eventStatus, per the real, demonstrated usage; see standard-metadata.yaml. Model: [https://schema.org/eventStatus](https://schema.org/eventStatus)
- `attendanceMode[string]`: Attendance mode -- in person, online, or mixed -- from the AttendanceMode controlled vocabulary (edintagenda:attendanceMode).
- `eventType[string]`: Type of event, from the EventType controlled vocabulary (edintagenda:eventType). Includes both the 3 top-level categories (Cultural, Sports, Social) and 5 narrower concepts (e.g. Concierto/Concert, a narrower term under Cultural) -- the source's own KOS scheme mixes both levels without excluding the broader ones from direct use, and the real example data instantiates a narrower concept (Ferias) directly.
- `schedule[string]`: The schedule of the event specifying the hours each day (edintagenda:schedule). The source ontology does not constrain this to a structured format; the real example uses a comma-separated day-of-week abbreviation list.
- `documentation[uri]`: A document with more information about the event (edintagenda:documentation). Model: [https://schema.org/DigitalDocument](https://schema.org/DigitalDocument)
- `takesPlaceIn[uri]`: The venue (edint-infraestructura's Facility) where the event takes place (edintagenda:takesPlaceIn).
- `organizedBy[uri]`: The Organization that manages the event (edintagenda:organizedBy).
- `isHeldIn[uri]`: The administrative entity (e.g. Barrio, Distrito, Municipio) where the event is held (edintagenda:isHeldIn). These territorial classes are external and not modeled by this candidate family; kept as an opaque Relationship.
- `interior[boolean]`: Whether the event takes place in an enclosed location (edintagenda:interior).
- `price[string]`: The price of the event (edintagenda:price). The source ontology does not constrain this to a structured currency format.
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
CityEvent:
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
      - CityEvent
      description: NGSI-LD Entity type. It must be equal to 'CityEvent'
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
    identifier:
      type: string
      description: A human-readable code identifying the event in the source data (dct:identifier), e.g. '50280843'.
      x-ngsi:
        type: Property
    startDate:
      type: string
      format: date-time
      description: The date and time the event starts (schema:startDate). Inherited from Event.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    endDate:
      type: string
      format: date-time
      description: The date and time the event ends (schema:endDate). Inherited from Event.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    address:
      type: object
      description: The mailing address of the event venue.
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
    isAccessibleForFree:
      type: boolean
      description: Whether attending the event is free of charge. Not formally declared as a property in this ontology's own ontology.ttl, but used in the source's own real example data (reusing the genuine schema.org term directly); included per that real usage.
      x-ngsi:
        type: Property
        model: https://schema.org/isAccessibleForFree
    eventStatus:
      type: string
      enum:
      - Scheduled
      - Cancelled
      - Postponed
      - Rescheduled
      description: 'Current status of the event, from the EventStatus controlled vocabulary. NOTE: this ontology''s own ontology.ttl formally declares an ''eventStatus'' property under its own agenda# namespace, but the source''s own real example data instead uses the genuine schema.org ''eventStatus'' term directly. Modeled here under schema:eventStatus, per the real, demonstrated usage; see standard-metadata.yaml.'
      x-ngsi:
        type: Property
        model: https://schema.org/eventStatus
    attendanceMode:
      type: string
      enum:
      - InPerson
      - Online
      - Mixed
      description: Attendance mode -- in person, online, or mixed -- from the AttendanceMode controlled vocabulary (edintagenda:attendanceMode).
      x-ngsi:
        type: Property
    eventType:
      type: string
      enum:
      - Cultural
      - Sports
      - Social
      - Concierto
      - Ferias
      - Exposicion
      - ActividadesDeportivas
      - ArtesEscenicasSocial
      description: Type of event, from the EventType controlled vocabulary (edintagenda:eventType). Includes both the 3 top-level categories (Cultural, Sports, Social) and 5 narrower concepts (e.g. Concierto/Concert, a narrower term under Cultural) -- the source's own KOS scheme mixes both levels without excluding the broader ones from direct use, and the real example data instantiates a narrower concept (Ferias) directly.
      x-ngsi:
        type: Property
    schedule:
      type: string
      description: The schedule of the event specifying the hours each day (edintagenda:schedule). The source ontology does not constrain this to a structured format; the real example uses a comma-separated day-of-week abbreviation list.
      x-ngsi:
        type: Property
    documentation:
      type: string
      format: uri
      description: A document with more information about the event (edintagenda:documentation).
      x-ngsi:
        type: Relationship
        model: https://schema.org/DigitalDocument
    takesPlaceIn:
      type: string
      format: uri
      description: The venue (edint-infraestructura's Facility) where the event takes place (edintagenda:takesPlaceIn).
      x-ngsi:
        type: Relationship
    organizedBy:
      type: string
      format: uri
      description: The Organization that manages the event (edintagenda:organizedBy).
      x-ngsi:
        type: Relationship
    isHeldIn:
      type: string
      format: uri
      description: The administrative entity (e.g. Barrio, Distrito, Municipio) where the event is held (edintagenda:isHeldIn). These territorial classes are external and not modeled by this candidate family; kept as an opaque Relationship.
      x-ngsi:
        type: Relationship
    interior:
      type: boolean
      description: Whether the event takes place in an enclosed location (edintagenda:interior).
      x-ngsi:
        type: Property
    price:
      type: string
      description: The price of the event (edintagenda:price). The source ontology does not constrain this to a structured currency format.
      x-ngsi:
        type: Property
  type: object
  description: An event that will take place in a city, e.g. a cultural, sports or social activity published in a municipal public agenda (edintagenda:CityEvent, subclass of geosparql:Feature and schema:Event).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SmartCities
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-agenda/models/CityEvent/schema.json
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

#### CityEvent NGSI-v2 key-values Example

Here is an example of a CityEvent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityEvent:madrid-cultural-50280843",
  "type": "CityEvent",
  "name": "10.ª Feria del libro en Puente de Vallecas",
  "source": "https://datos.madrid.es",
  "identifier": "50280843",
  "startDate": "2026-05-08T00:00:00+02:00",
  "endDate": "2026-05-24T23:59:00+02:00",
  "address": {
    "streetAddress": "CALLE PEÑA GORBEA 17",
    "addressLocality": "Madrid",
    "addressRegion": "PUENTE DE VALLECAS",
    "postalCode": "28053",
    "addressCountry": "ES"
  },
  "isAccessibleForFree": false,
  "eventStatus": "Scheduled",
  "attendanceMode": "InPerson",
  "eventType": "Ferias",
  "schedule": "L,M,X,J,V,S,D",
  "documentation": "http://vocab.linkeddata.es/datosabiertos/recurso/documento-digital/madrid-cultural-50280843",
  "takesPlaceIn": "urn:ngsi-ld:Facility:jardin-del-bulevar-de-pena-gorbea",
  "organizedBy": "urn:ngsi-ld:Organization:ayuntamiento-madrid"
}
```

</details>

#### CityEvent NGSI-v2 normalized Example

Here is an example of a CityEvent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityEvent:madrid-cultural-50280843",
  "type": "CityEvent",
  "name": {
    "type": "Text",
    "value": "10.ª Feria del libro en Puente de Vallecas"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "identifier": {
    "type": "Text",
    "value": "50280843"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-05-08T00:00:00+02:00"
  },
  "endDate": {
    "type": "DateTime",
    "value": "2026-05-24T23:59:00+02:00"
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "CALLE PEÑA GORBEA 17",
      "addressLocality": "Madrid",
      "addressRegion": "PUENTE DE VALLECAS",
      "postalCode": "28053",
      "addressCountry": "ES"
    }
  },
  "isAccessibleForFree": {
    "type": "Boolean",
    "value": false
  },
  "eventStatus": {
    "type": "Text",
    "value": "Scheduled"
  },
  "attendanceMode": {
    "type": "Text",
    "value": "InPerson"
  },
  "eventType": {
    "type": "Text",
    "value": "Ferias"
  },
  "schedule": {
    "type": "Text",
    "value": "L,M,X,J,V,S,D"
  },
  "documentation": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/recurso/documento-digital/madrid-cultural-50280843"
  },
  "takesPlaceIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Facility:jardin-del-bulevar-de-pena-gorbea"
  },
  "organizedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:ayuntamiento-madrid"
  }
}
```

</details>

#### CityEvent NGSI-LD key-values Example

Here is an example of a CityEvent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityEvent:madrid-cultural-50280843",
  "type": "CityEvent",
  "name": "10.ª Feria del libro en Puente de Vallecas",
  "source": "https://datos.madrid.es",
  "identifier": "50280843",
  "startDate": "2026-05-08T00:00:00+02:00",
  "endDate": "2026-05-24T23:59:00+02:00",
  "address": {
    "streetAddress": "CALLE PEÑA GORBEA 17",
    "addressLocality": "Madrid",
    "addressRegion": "PUENTE DE VALLECAS",
    "postalCode": "28053",
    "addressCountry": "ES"
  },
  "isAccessibleForFree": false,
  "eventStatus": "Scheduled",
  "attendanceMode": "InPerson",
  "eventType": "Ferias",
  "schedule": "L,M,X,J,V,S,D",
  "documentation": "http://vocab.linkeddata.es/datosabiertos/recurso/documento-digital/madrid-cultural-50280843",
  "takesPlaceIn": "urn:ngsi-ld:Facility:jardin-del-bulevar-de-pena-gorbea",
  "organizedBy": "urn:ngsi-ld:Organization:ayuntamiento-madrid",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-agenda/models/CityEvent/context.jsonld"
  ]
}
```

</details>

#### CityEvent NGSI-LD normalized Example

Here is an example of a CityEvent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CityEvent:madrid-cultural-50280843",
  "type": "CityEvent",
  "name": {
    "type": "Property",
    "value": "10.ª Feria del libro en Puente de Vallecas"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "identifier": {
    "type": "Property",
    "value": "50280843"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-05-08T00:00:00+02:00"
  },
  "endDate": {
    "type": "Property",
    "value": "2026-05-24T23:59:00+02:00"
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "CALLE PEÑA GORBEA 17",
      "addressLocality": "Madrid",
      "addressRegion": "PUENTE DE VALLECAS",
      "postalCode": "28053",
      "addressCountry": "ES"
    }
  },
  "isAccessibleForFree": {
    "type": "Property",
    "value": false
  },
  "eventStatus": {
    "type": "Property",
    "value": "Scheduled"
  },
  "attendanceMode": {
    "type": "Property",
    "value": "InPerson"
  },
  "eventType": {
    "type": "Property",
    "value": "Ferias"
  },
  "schedule": {
    "type": "Property",
    "value": "L,M,X,J,V,S,D"
  },
  "documentation": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/recurso/documento-digital/madrid-cultural-50280843"
  },
  "takesPlaceIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Facility:jardin-del-bulevar-de-pena-gorbea"
  },
  "organizedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:ayuntamiento-madrid"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-agenda/models/CityEvent/context.jsonld"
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
