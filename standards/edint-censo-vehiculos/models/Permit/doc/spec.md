<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Permit
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Official permit, usually issued by the city council or the traffic authority, that allows a particular vehicle to access, drive through, or park in an area where entry is restricted or regulated (edintveh:Permit).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Permit'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `authorisesVehicle[uri]`: The Vehicle for which the permit is issued (edintveh:authorisesVehicle).
- `authorisesInSegment[uri]`: The street section where the permit authorises the vehicle to go through or park (edintveh:authorisesInSegment). The source ontology's range is an external 'Tramo' class from a different, older external ontology (ciudadesabiertas.es) that this candidate family's edint-infraestructura StreetSection entity has already superseded internally as of its v0.2.1 update -- kept pointing at StreetSection here rather than an unmodeled external class. This vehicle-census ontology has not itself been updated to reference that internal migration; see standard-metadata.yaml.
- `permitOwner[uri]`: The person or organisation for which the permit has been issued (edintveh:permitOwner). Same 'Owner' union-type handling as Vehicle.registeredOwner -- kept as an opaque Relationship.
- `permitPeriodicity[string]`: Periodicity of the permit, from the VehiclePermitPeriodicity controlled vocabulary (edintveh:permitPeriodicity).
- `permitStatus[string]`: Status of the permit, from the VehiclePermitStatus controlled vocabulary (edintveh:permitStatus).
- `permitType[string]`: Type of permit, from the VehiclePermitType controlled vocabulary (edintveh:permitType).
- `activationDate[date]`: The date on which the authorization is activated (edintveh:activationDate). xsd:date, no time component.
- `beginningDate[date]`: Starting date of the authorization period (edintveh:beginningDate). xsd:date, no time component.
- `endingDate[date]`: Permit expiration date (edintveh:endingDate). xsd:date, no time component.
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
Permit:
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
      - Permit
      description: NGSI-LD Entity type. It must be equal to 'Permit'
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
    authorisesVehicle:
      type: string
      format: uri
      description: The Vehicle for which the permit is issued (edintveh:authorisesVehicle).
      x-ngsi:
        type: Relationship
    authorisesInSegment:
      type: string
      format: uri
      description: The street section where the permit authorises the vehicle to go through or park (edintveh:authorisesInSegment). The source ontology's range is an external 'Tramo' class from a different, older external ontology (ciudadesabiertas.es) that this candidate family's edint-infraestructura StreetSection entity has already superseded internally as of its v0.2.1 update -- kept pointing at StreetSection here rather than an unmodeled external class. This vehicle-census ontology has not itself been updated to reference that internal migration; see standard-metadata.yaml.
      x-ngsi:
        type: Relationship
    permitOwner:
      type: string
      format: uri
      description: The person or organisation for which the permit has been issued (edintveh:permitOwner). Same 'Owner' union-type handling as Vehicle.registeredOwner -- kept as an opaque Relationship.
      x-ngsi:
        type: Relationship
    permitPeriodicity:
      type: string
      enum:
      - Annual
      - Monthly
      description: Periodicity of the permit, from the VehiclePermitPeriodicity controlled vocabulary (edintveh:permitPeriodicity).
      x-ngsi:
        type: Property
    permitStatus:
      type: string
      enum:
      - Active
      - Inactive
      - Rejected
      - InProcess
      description: Status of the permit, from the VehiclePermitStatus controlled vocabulary (edintveh:permitStatus).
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
      description: Type of permit, from the VehiclePermitType controlled vocabulary (edintveh:permitType).
      x-ngsi:
        type: Property
    activationDate:
      type: string
      format: date
      description: The date on which the authorization is activated (edintveh:activationDate). xsd:date, no time component.
      x-ngsi:
        type: Property
    beginningDate:
      type: string
      format: date
      description: Starting date of the authorization period (edintveh:beginningDate). xsd:date, no time component.
      x-ngsi:
        type: Property
    endingDate:
      type: string
      format: date
      description: Permit expiration date (edintveh:endingDate). xsd:date, no time component.
      x-ngsi:
        type: Property
  type: object
  description: Official permit, usually issued by the city council or the traffic authority, that allows a particular vehicle to access, drive through, or park in an area where entry is restricted or regulated (edintveh:Permit).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,Transportation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-vehiculos/models/Permit/schema.json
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

#### Permit NGSI-v2 key-values Example

Here is an example of a Permit in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:MAD-SER-00087452",
  "type": "Permit",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos",
  "authorisesVehicle": "urn:ngsi-ld:Vehicle:1234ABC",
  "authorisesInSegment": "urn:ngsi-ld:StreetSection:M30-12500",
  "permitOwner": "urn:ngsi-ld:Organization:10047540",
  "permitPeriodicity": "Annual",
  "permitStatus": "Active",
  "permitType": "Resident",
  "activationDate": "2026-01-15",
  "beginningDate": "2026-01-15",
  "endingDate": "2027-01-14"
}
```

</details>

#### Permit NGSI-v2 normalized Example

Here is an example of a Permit in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:MAD-SER-00087452",
  "type": "Permit",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos"
  },
  "authorisesVehicle": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:1234ABC"
  },
  "authorisesInSegment": {
    "type": "URL",
    "value": "urn:ngsi-ld:StreetSection:M30-12500"
  },
  "permitOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:10047540"
  },
  "permitPeriodicity": {
    "type": "Text",
    "value": "Annual"
  },
  "permitStatus": {
    "type": "Text",
    "value": "Active"
  },
  "permitType": {
    "type": "Text",
    "value": "Resident"
  },
  "activationDate": {
    "type": "DateTime",
    "value": "2026-01-15"
  },
  "beginningDate": {
    "type": "DateTime",
    "value": "2026-01-15"
  },
  "endingDate": {
    "type": "DateTime",
    "value": "2027-01-14"
  }
}
```

</details>

#### Permit NGSI-LD key-values Example

Here is an example of a Permit in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:MAD-SER-00087452",
  "type": "Permit",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos",
  "authorisesVehicle": "urn:ngsi-ld:Vehicle:1234ABC",
  "authorisesInSegment": "urn:ngsi-ld:StreetSection:M30-12500",
  "permitOwner": "urn:ngsi-ld:Organization:10047540",
  "permitPeriodicity": "Annual",
  "permitStatus": "Active",
  "permitType": "Resident",
  "activationDate": "2026-01-15",
  "beginningDate": "2026-01-15",
  "endingDate": "2027-01-14",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-vehiculos/models/Permit/context.jsonld"
  ]
}
```

</details>

#### Permit NGSI-LD normalized Example

Here is an example of a Permit in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:MAD-SER-00087452",
  "type": "Permit",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-vehiculos"
  },
  "authorisesVehicle": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:1234ABC"
  },
  "authorisesInSegment": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:StreetSection:M30-12500"
  },
  "permitOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:10047540"
  },
  "permitPeriodicity": {
    "type": "Property",
    "value": "Annual"
  },
  "permitStatus": {
    "type": "Property",
    "value": "Active"
  },
  "permitType": {
    "type": "Property",
    "value": "Resident"
  },
  "activationDate": {
    "type": "Property",
    "value": "2026-01-15"
  },
  "beginningDate": {
    "type": "Property",
    "value": "2026-01-15"
  },
  "endingDate": {
    "type": "Property",
    "value": "2027-01-14"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-vehiculos/models/Permit/context.jsonld"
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
