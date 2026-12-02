<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Facility
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **It refers to service buildings (public or private), leisure areas, commercial areas or any other element that directly affects mobility, acting as a focus of attraction for persons or vehicles. Source: EDINT Infrastructure Ontology (edintinf:Facility).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Facility'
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
- `accessibility[string]`: Added in source ontology v0.2.1 (edintinf:accessibility). Accessibility of the facility, e.g. access and movement in interior and common areas of sports, cultural, social centers and other buildings.
- `isCadastralProperty[uri]`: Added in source ontology v0.2.1 (edintinf:isCadastralProperty). Reference to the corresponding CadastralProperty entity in the city registry (Catastro).
- `locatedInZone[uri]`: Added in source ontology v0.2.1 (vehiculos-compartidos:locatedInZone, domain widened to Facility). Reference to the RegulatedZone the facility is located in.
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
Facility:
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
      - Facility
      description: NGSI-LD Entity type. It must be equal to 'Facility'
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
    accessibility:
      type: string
      description: Added in source ontology v0.2.1 (edintinf:accessibility). Accessibility of the facility, e.g. access and movement in interior and common areas of sports, cultural, social centers and other buildings.
      x-ngsi:
        type: Property
    isCadastralProperty:
      type: string
      format: uri
      description: Added in source ontology v0.2.1 (edintinf:isCadastralProperty). Reference to the corresponding CadastralProperty entity in the city registry (Catastro).
      x-ngsi:
        type: Relationship
    locatedInZone:
      type: string
      format: uri
      description: Added in source ontology v0.2.1 (vehiculos-compartidos:locatedInZone, domain widened to Facility). Reference to the RegulatedZone the facility is located in.
      x-ngsi:
        type: Relationship
  type: object
  description: 'It refers to service buildings (public or private), leisure areas, commercial areas or any other element that directly affects mobility, acting as a focus of attraction for persons or vehicles. Source: EDINT Infrastructure Ontology (edintinf:Facility).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/Facility/schema.json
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

#### Facility NGSI-v2 key-values Example

Here is an example of a Facility in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:10047540",
  "type": "Facility",
  "name": "Centro de Día Municipal 'Nicanor Barroso'",
  "dateCreated": "2026-01-30T00:00:00Z",
  "dateModified": "2026-01-30T00:00:00Z",
  "source": "https://datos.madrid.es",
  "openingHours": "De 8,15 a 18 horas de Lunes a Viernes.",
  "address": {
    "streetAddress": "Calle de Fuente Carrantona",
    "addressLocality": "Madrid",
    "postalCode": "28030",
    "addressRegion": "Madrid",
    "addressCountry": "ES"
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6597,
      40.4082
    ]
  },
  "belongsTo": "urn:ngsi-ld:Barrio:FONTARRON",
  "infrastructureType": "https://edint.es/kos/InfrastructureType/CentrosDiaMayores",
  "hasObservationPoint": [
    "urn:ngsi-ld:ObservationPoint:1398"
  ],
  "hasRegisteredOwner": "urn:ngsi-ld:Organization:10047540",
  "publicService": [
    "MedicalAndNursingCare"
  ],
  "accessibility": "Accesible en silla de ruedas, con rampa de acceso y aseo adaptado.",
  "isCadastralProperty": "urn:ngsi-ld:CadastralProperty:2807910VK4720N",
  "locatedInZone": "urn:ngsi-ld:RegulatedZone:FONTARRON-APR"
}
```

</details>

#### Facility NGSI-v2 normalized Example

Here is an example of a Facility in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:10047540",
  "type": "Facility",
  "name": {
    "type": "Text",
    "value": "Centro de Día Municipal 'Nicanor Barroso'"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-30T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-30T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://datos.madrid.es"
  },
  "openingHours": {
    "type": "Text",
    "value": "De 8,15 a 18 horas de Lunes a Viernes."
  },
  "address": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "Calle de Fuente Carrantona",
      "addressLocality": "Madrid",
      "postalCode": "28030",
      "addressRegion": "Madrid",
      "addressCountry": "ES"
    }
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6597,
        40.4082
      ]
    }
  },
  "belongsTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Barrio:FONTARRON"
  },
  "infrastructureType": {
    "type": "URL",
    "value": "https://edint.es/kos/InfrastructureType/CentrosDiaMayores"
  },
  "hasObservationPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ObservationPoint:1398"
    ]
  },
  "hasRegisteredOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:10047540"
  },
  "publicService": {
    "type": "StructuredValue",
    "value": [
      "MedicalAndNursingCare"
    ]
  },
  "accessibility": {
    "type": "Text",
    "value": "Accesible en silla de ruedas, con rampa de acceso y aseo adaptado."
  },
  "isCadastralProperty": {
    "type": "URL",
    "value": "urn:ngsi-ld:CadastralProperty:2807910VK4720N"
  },
  "locatedInZone": {
    "type": "URL",
    "value": "urn:ngsi-ld:RegulatedZone:FONTARRON-APR"
  }
}
```

</details>

#### Facility NGSI-LD key-values Example

Here is an example of a Facility in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:10047540",
  "type": "Facility",
  "name": "Centro de Día Municipal 'Nicanor Barroso'",
  "dateCreated": "2026-01-30T00:00:00Z",
  "dateModified": "2026-01-30T00:00:00Z",
  "source": "https://datos.madrid.es",
  "openingHours": "De 8,15 a 18 horas de Lunes a Viernes.",
  "address": {
    "streetAddress": "Calle de Fuente Carrantona",
    "addressLocality": "Madrid",
    "postalCode": "28030",
    "addressRegion": "Madrid",
    "addressCountry": "ES"
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -3.6597,
      40.4082
    ]
  },
  "belongsTo": "urn:ngsi-ld:Barrio:FONTARRON",
  "infrastructureType": "https://edint.es/kos/InfrastructureType/CentrosDiaMayores",
  "hasObservationPoint": [
    "urn:ngsi-ld:ObservationPoint:1398"
  ],
  "hasRegisteredOwner": "urn:ngsi-ld:Organization:10047540",
  "publicService": [
    "MedicalAndNursingCare"
  ],
  "accessibility": "Accesible en silla de ruedas, con rampa de acceso y aseo adaptado.",
  "isCadastralProperty": "urn:ngsi-ld:CadastralProperty:2807910VK4720N",
  "locatedInZone": "urn:ngsi-ld:RegulatedZone:FONTARRON-APR",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/Facility/context.jsonld"
  ]
}
```

</details>

#### Facility NGSI-LD normalized Example

Here is an example of a Facility in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Facility:10047540",
  "type": "Facility",
  "name": {
    "type": "Property",
    "value": "Centro de Día Municipal 'Nicanor Barroso'"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-30T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-30T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://datos.madrid.es"
  },
  "openingHours": {
    "type": "Property",
    "value": "De 8,15 a 18 horas de Lunes a Viernes."
  },
  "address": {
    "type": "Property",
    "value": {
      "streetAddress": "Calle de Fuente Carrantona",
      "addressLocality": "Madrid",
      "postalCode": "28030",
      "addressRegion": "Madrid",
      "addressCountry": "ES"
    }
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.6597,
        40.4082
      ]
    }
  },
  "belongsTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Barrio:FONTARRON"
  },
  "infrastructureType": {
    "type": "Relationship",
    "object": "https://edint.es/kos/InfrastructureType/CentrosDiaMayores"
  },
  "hasObservationPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ObservationPoint:1398"
    ]
  },
  "hasRegisteredOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:10047540"
  },
  "publicService": {
    "type": "Property",
    "value": [
      "MedicalAndNursingCare"
    ]
  },
  "accessibility": {
    "type": "Property",
    "value": "Accesible en silla de ruedas, con rampa de acceso y aseo adaptado."
  },
  "isCadastralProperty": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CadastralProperty:2807910VK4720N"
  },
  "locatedInZone": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:RegulatedZone:FONTARRON-APR"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-infraestructura/models/Facility/context.jsonld"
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
