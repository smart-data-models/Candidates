<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: RegulatedZone
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Area to which a particular regulation or policy applies, e.g. a low emission zone, a regulated parking zone, a pedestrian zone or a historical center (edintzone:RegulatedZone). This entity collapses the source ontology's 22 subclasses of RegulatedZone into a single entity with a zoneType classification, since none of those subclasses declare any property of their own.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'RegulatedZone'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `zoneType[string]`: The specific category of regulated zone. The source ontology expresses this via rdf:type/subclassing (22 subclasses of edintzone:RegulatedZone: edintzone:EconomicInterestZone, edintzone:CommercialZone, ...) rather than a dedicated property; collapsed here into a single enumerated Property, mapped to schema:additionalType since no source property exists for it. EconomicInterestZone and RegulatedParkingZone are intermediate classes in the source ontology but are included here since the real Madrid SER example instantiates RegulatedParkingZone directly, not only its own further subclasses.
- `composedOf[array]`: One or more administrative entities (street, district, municipality...) that together define the zone's extent (edintzone:composedOf). An alternative to defining the zone via explicit geometry.
- `locatedIn[uri]`: The administrative municipality the zone belongs to (edintzone:locatedIn).
- `managedBy[uri]`: The Organization (public or private) responsible for managing and operating the zone (edintzone:managedBy).
- `startDate[date]`: Date from which the zone's regulation becomes effective (edintzone:startDate). The source ontology constrains this to xsd:date (no time component), unlike most other date properties in this candidate's sibling standards.
- `endDate[date]`: Date when the zone's regulation ceases to be effective (edintzone:endDate). xsd:date, no time component.
- `legalReference[uri]`: Link to the official document (bulletin, ordinance) establishing the zone (edintzone:legalReference).
- `scheduleDescription[string]`: Textual description of the zone's operating schedule, e.g. 'Monday to Friday from 07:00 to 20:00' (edintzone:scheduleDescription). The source ontology does not constrain this to a machine-readable format.
- `hasGeometry[uri]`: Reference to the zone's geometry, typically an external WKT resource (geosparql:hasGeometry). Modeled as an opaque Relationship rather than an inline GeoProperty, mirroring the source's own real examples (geometry is referenced externally, not embedded, since these files can be very large for complex urban zones).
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
RegulatedZone:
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
      - RegulatedZone
      description: NGSI-LD Entity type. It must be equal to 'RegulatedZone'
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
    zoneType:
      type: string
      enum:
      - EconomicInterestZone
      - CommercialZone
      - FreeTradeZone
      - HighTourismInfluxZone
      - IndustrialZone
      - LogisticsActivityZone
      - RegulatorySandbox
      - ScienceTechnologyPark
      - StreetVendingZone
      - GreenSpaceZone
      - HistoricalCenter
      - LeisureZone
      - LowEmissionZone
      - LowNoiseEmissionZone
      - PedestrianZone
      - RegulatedParkingZone
      - LoadingUnloadingZone
      - ParkAndRideZone
      - ReducedMobilityParkingZone
      - ResidentialParkingZone
      - ShortTermParkingZone
      - RestrictedAccessZone
      description: 'The specific category of regulated zone. The source ontology expresses this via rdf:type/subclassing (22 subclasses of edintzone:RegulatedZone: edintzone:EconomicInterestZone, edintzone:CommercialZone, ...) rather than a dedicated property; collapsed here into a single enumerated Property, mapped to schema:additionalType since no source property exists for it. EconomicInterestZone and RegulatedParkingZone are intermediate classes in the source ontology but are included here since the real Madrid SER example instantiates RegulatedParkingZone directly, not only its own further subclasses.'
      x-ngsi:
        type: Property
    composedOf:
      type: array
      items:
        type: string
        format: uri
      description: One or more administrative entities (street, district, municipality...) that together define the zone's extent (edintzone:composedOf). An alternative to defining the zone via explicit geometry.
      x-ngsi:
        type: Relationship
    locatedIn:
      type: string
      format: uri
      description: The administrative municipality the zone belongs to (edintzone:locatedIn).
      x-ngsi:
        type: Relationship
    managedBy:
      type: string
      format: uri
      description: The Organization (public or private) responsible for managing and operating the zone (edintzone:managedBy).
      x-ngsi:
        type: Relationship
    startDate:
      type: string
      format: date
      description: Date from which the zone's regulation becomes effective (edintzone:startDate). The source ontology constrains this to xsd:date (no time component), unlike most other date properties in this candidate's sibling standards.
      x-ngsi:
        type: Property
    endDate:
      type: string
      format: date
      description: Date when the zone's regulation ceases to be effective (edintzone:endDate). xsd:date, no time component.
      x-ngsi:
        type: Property
    legalReference:
      type: string
      format: uri
      description: Link to the official document (bulletin, ordinance) establishing the zone (edintzone:legalReference).
      x-ngsi:
        type: Property
    scheduleDescription:
      type: string
      description: Textual description of the zone's operating schedule, e.g. 'Monday to Friday from 07:00 to 20:00' (edintzone:scheduleDescription). The source ontology does not constrain this to a machine-readable format.
      x-ngsi:
        type: Property
    hasGeometry:
      type: string
      format: uri
      description: Reference to the zone's geometry, typically an external WKT resource (geosparql:hasGeometry). Modeled as an opaque Relationship rather than an inline GeoProperty, mirroring the source's own real examples (geometry is referenced externally, not embedded, since these files can be very large for complex urban zones).
      x-ngsi:
        type: Relationship
  type: object
  description: Area to which a particular regulation or policy applies, e.g. a low emission zone, a regulated parking zone, a pedestrian zone or a historical center (edintzone:RegulatedZone). This entity collapses the source ontology's 22 subclasses of RegulatedZone into a single entity with a zoneType classification, since none of those subclasses declare any property of their own.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-zona-regulatoria/models/RegulatedZone/schema.json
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

#### RegulatedZone NGSI-v2 key-values Example

Here is an example of a RegulatedZone in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegulatedZone:Zaragoza-Zona1-ESRO",
  "type": "RegulatedZone",
  "name": "Zona 1 - ESRO (Estacionamiento Rotación)",
  "description": "Área de Zona 1 destinada a estacionamiento de rotación (zona azul). Máximo 2 horas.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-zona-regulatoria",
  "zoneType": "ShortTermParkingZone",
  "locatedIn": "https://dbpedia.org/resource/Zaragoza",
  "managedBy": "urn:ngsi-ld:Organization:Zaragoza-ZMUTE",
  "scheduleDescription": "Lunes a Viernes de 09:00 a 14:00 y de 17:00 a 20:00. Sábados, domingos y festivos sin regulación.",
  "legalReference": "https://www.zaragoza.es/sede/servicio/normativa/13296#tit3-capitulo4",
  "composedOf": [
    "urn:ngsi-ld:Via:calle-eusebio-blasco",
    "urn:ngsi-ld:Via:calle-pedro-j-soler",
    "urn:ngsi-ld:Via:plaza-san-pedro-nolasco",
    "urn:ngsi-ld:Via:calle-san-andres",
    "urn:ngsi-ld:Via:calle-san-jorge",
    "urn:ngsi-ld:Via:calle-san-lorenzo",
    "urn:ngsi-ld:Via:calle-santo-dominguito-de-val",
    "urn:ngsi-ld:Via:calle-veronica"
  ]
}
```

</details>

#### RegulatedZone NGSI-v2 normalized Example

Here is an example of a RegulatedZone in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegulatedZone:Zaragoza-Zona1-ESRO",
  "type": "RegulatedZone",
  "name": {
    "type": "Text",
    "value": "Zona 1 - ESRO (Estacionamiento Rotación)"
  },
  "description": {
    "type": "Text",
    "value": "Área de Zona 1 destinada a estacionamiento de rotación (zona azul). Máximo 2 horas."
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-zona-regulatoria"
  },
  "zoneType": {
    "type": "Text",
    "value": "ShortTermParkingZone"
  },
  "locatedIn": {
    "type": "URL",
    "value": "https://dbpedia.org/resource/Zaragoza"
  },
  "managedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:Zaragoza-ZMUTE"
  },
  "scheduleDescription": {
    "type": "Text",
    "value": "Lunes a Viernes de 09:00 a 14:00 y de 17:00 a 20:00. Sábados, domingos y festivos sin regulación."
  },
  "legalReference": {
    "type": "URL",
    "value": "https://www.zaragoza.es/sede/servicio/normativa/13296#tit3-capitulo4"
  },
  "composedOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Via:calle-eusebio-blasco",
      "urn:ngsi-ld:Via:calle-pedro-j-soler",
      "urn:ngsi-ld:Via:plaza-san-pedro-nolasco",
      "urn:ngsi-ld:Via:calle-san-andres",
      "urn:ngsi-ld:Via:calle-san-jorge",
      "urn:ngsi-ld:Via:calle-san-lorenzo",
      "urn:ngsi-ld:Via:calle-santo-dominguito-de-val",
      "urn:ngsi-ld:Via:calle-veronica"
    ]
  }
}
```

</details>

#### RegulatedZone NGSI-LD key-values Example

Here is an example of a RegulatedZone in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegulatedZone:Zaragoza-Zona1-ESRO",
  "type": "RegulatedZone",
  "name": "Zona 1 - ESRO (Estacionamiento Rotación)",
  "description": "Área de Zona 1 destinada a estacionamiento de rotación (zona azul). Máximo 2 horas.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-zona-regulatoria",
  "zoneType": "ShortTermParkingZone",
  "locatedIn": "https://dbpedia.org/resource/Zaragoza",
  "managedBy": "urn:ngsi-ld:Organization:Zaragoza-ZMUTE",
  "scheduleDescription": "Lunes a Viernes de 09:00 a 14:00 y de 17:00 a 20:00. Sábados, domingos y festivos sin regulación.",
  "legalReference": "https://www.zaragoza.es/sede/servicio/normativa/13296#tit3-capitulo4",
  "composedOf": [
    "urn:ngsi-ld:Via:calle-eusebio-blasco",
    "urn:ngsi-ld:Via:calle-pedro-j-soler",
    "urn:ngsi-ld:Via:plaza-san-pedro-nolasco",
    "urn:ngsi-ld:Via:calle-san-andres",
    "urn:ngsi-ld:Via:calle-san-jorge",
    "urn:ngsi-ld:Via:calle-san-lorenzo",
    "urn:ngsi-ld:Via:calle-santo-dominguito-de-val",
    "urn:ngsi-ld:Via:calle-veronica"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-zona-regulatoria/models/RegulatedZone/context.jsonld"
  ]
}
```

</details>

#### RegulatedZone NGSI-LD normalized Example

Here is an example of a RegulatedZone in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RegulatedZone:Zaragoza-Zona1-ESRO",
  "type": "RegulatedZone",
  "name": {
    "type": "Property",
    "value": "Zona 1 - ESRO (Estacionamiento Rotación)"
  },
  "description": {
    "type": "Property",
    "value": "Área de Zona 1 destinada a estacionamiento de rotación (zona azul). Máximo 2 horas."
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-zona-regulatoria"
  },
  "zoneType": {
    "type": "Property",
    "value": "ShortTermParkingZone"
  },
  "locatedIn": {
    "type": "Relationship",
    "object": "https://dbpedia.org/resource/Zaragoza"
  },
  "managedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:Zaragoza-ZMUTE"
  },
  "scheduleDescription": {
    "type": "Property",
    "value": "Lunes a Viernes de 09:00 a 14:00 y de 17:00 a 20:00. Sábados, domingos y festivos sin regulación."
  },
  "legalReference": {
    "type": "Relationship",
    "object": "https://www.zaragoza.es/sede/servicio/normativa/13296#tit3-capitulo4"
  },
  "composedOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Via:calle-eusebio-blasco",
      "urn:ngsi-ld:Via:calle-pedro-j-soler",
      "urn:ngsi-ld:Via:plaza-san-pedro-nolasco",
      "urn:ngsi-ld:Via:calle-san-andres",
      "urn:ngsi-ld:Via:calle-san-jorge",
      "urn:ngsi-ld:Via:calle-san-lorenzo",
      "urn:ngsi-ld:Via:calle-santo-dominguito-de-val",
      "urn:ngsi-ld:Via:calle-veronica"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-zona-regulatoria/models/RegulatedZone/context.jsonld"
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
