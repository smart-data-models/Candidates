<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Vehicle
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle (era:Vehicle's own definition, verbatim, in the source ontology): A specific vehicle or wagon able and allowed to operate over railway infrastructure.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Vehicle'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasCompositeBrakeBlockRetrofitted[boolean]`: Indicates if a vehicle's composite brake block is retrofitted
- `inVehicleSeries[uri]`: Manufacturing series of a vehicle.
- `manufacturingCountry[uri]`: Indicates the country in which a vehicle or vehicle type is manufactured. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `manufacturingSerialNumber[string]`: Manufacturing serial number as marked on the vehicle frame.
- `manufacturingYear[integer]`: Indicates the year in which a vehicle is manufactured. (xsd:gYear)
- `operationalRestriction[uri]`: Indicates an operational restriction of vehicle or wagon. Parking brake type (if the vehicle is fitted with it). Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Restrictions' SKOS concept scheme (http://data.europa.eu/949/concepts/restrictions/Restrictions), 7 concepts, enumerated below from era-skos.
- `previousVehicleNumber[string]`: 
- `vehicleECM[uri]`: Indicates the organization that is charge of maintenance. Target type (OrganisationRole) is published under the era-rinf standard.
- `vehicleKeeper[uri]`: Indicates the organization that owns/operated a vehicle or wagon. Target type (OrganisationRole) is published under the era-rinf standard.
- `vehicleKeeperMarking[uri]`: Indicates the Vehicle Keeper Marking (VKM) associated with a vehicle.
- `vehicleNumber[string]`: European Vehicle Number. Numeric identification code as defined in Appendix 6 of Annex II of the EVR Regulation.
- `vehicleOwner[uri]`: Indicates the organization that owns a vehicle or wagon. Target type (OrganisationRole) is published under the era-rinf standard.
- `vehicleType[uri]`: Indicates the vehicle type of a specific vehicle or wagon. Target type (VehicleType) is published under the era-eratv standard.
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
Vehicle:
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
      - Vehicle
      description: NGSI-LD Entity type. It must be equal to 'Vehicle'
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
    hasCompositeBrakeBlockRetrofitted:
      type: boolean
      description: Indicates if a vehicle's composite brake block is retrofitted
      x-ngsi:
        type: Property
    inVehicleSeries:
      type: string
      format: uri
      description: Manufacturing series of a vehicle.
      x-ngsi:
        type: Relationship
    manufacturingCountry:
      type: string
      format: uri
      description: 'Indicates the country in which a vehicle or vehicle type is manufactured. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    manufacturingSerialNumber:
      type: string
      description: Manufacturing serial number as marked on the vehicle frame.
      x-ngsi:
        type: Property
    manufacturingYear:
      type: integer
      description: Indicates the year in which a vehicle is manufactured. (xsd:gYear)
      x-ngsi:
        type: Property
    operationalRestriction:
      type: string
      format: uri
      description: 'Indicates an operational restriction of vehicle or wagon. Parking brake type (if the vehicle is fitted with it). Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Restrictions'' SKOS concept scheme (http://data.europa.eu/949/concepts/restrictions/Restrictions), 7 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-1
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-2
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-3
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-4
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-5
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-6
      - http://data.europa.eu/949/concepts/restrictions/eratv/2-7-7
    previousVehicleNumber:
      type: string
      description: ''
      x-ngsi:
        type: Property
    vehicleECM:
      type: string
      format: uri
      description: Indicates the organization that is charge of maintenance. Target type (OrganisationRole) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
    vehicleKeeper:
      type: string
      format: uri
      description: Indicates the organization that owns/operated a vehicle or wagon. Target type (OrganisationRole) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
    vehicleKeeperMarking:
      type: string
      format: uri
      description: Indicates the Vehicle Keeper Marking (VKM) associated with a vehicle.
      x-ngsi:
        type: Relationship
    vehicleNumber:
      type: string
      description: European Vehicle Number. Numeric identification code as defined in Appendix 6 of Annex II of the EVR Regulation.
      x-ngsi:
        type: Property
    vehicleOwner:
      type: string
      format: uri
      description: Indicates the organization that owns a vehicle or wagon. Target type (OrganisationRole) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
    vehicleType:
      type: string
      format: uri
      description: Indicates the vehicle type of a specific vehicle or wagon. Target type (VehicleType) is published under the era-eratv standard.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Vehicle (era:Vehicle''s own definition, verbatim, in the source ontology): A specific vehicle or wagon able and allowed to operate over railway infrastructure.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,EVR,Railway,VehicleRegister
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/Vehicle/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Vehicle NGSI-v2 key-values Example

Here is an example of a Vehicle in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:veh-fictorail-x40-0001",
  "type": "Vehicle",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "hasCompositeBrakeBlockRetrofitted": true,
  "inVehicleSeries": "urn:ngsi-ld:VehicleSeries:vs1",
  "manufacturingCountry": "http://data.europa.eu/949/concepts/manufacturing-country/FR",
  "manufacturingSerialNumber": "FR-2026-X40-0001",
  "manufacturingYear": 2026,
  "operationalRestriction": "http://data.europa.eu/949/concepts/restrictions/eratv/2-7-1",
  "previousVehicleNumber": "not applicable",
  "vehicleECM": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleKeeper": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleKeeperMarking": "urn:ngsi-ld:VehicleKeeperMarking:vkm-fict",
  "vehicleNumber": "94 87 4040 001-2",
  "vehicleOwner": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleType": "urn:ngsi-ld:VehicleType:vt-fictorail-x40"
}
```

</details>

#### Vehicle NGSI-v2 normalized Example

Here is an example of a Vehicle in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:veh-fictorail-x40-0001",
  "type": "Vehicle",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "hasCompositeBrakeBlockRetrofitted": {
    "type": "Boolean",
    "value": true
  },
  "inVehicleSeries": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleSeries:vs1"
  },
  "manufacturingCountry": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/manufacturing-country/FR"
  },
  "manufacturingSerialNumber": {
    "type": "Text",
    "value": "FR-2026-X40-0001"
  },
  "manufacturingYear": {
    "type": "Number",
    "value": 2026
  },
  "operationalRestriction": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/restrictions/eratv/2-7-1"
  },
  "previousVehicleNumber": {
    "type": "Text",
    "value": "not applicable"
  },
  "vehicleECM": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleKeeper": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleKeeperMarking": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleKeeperMarking:vkm-fict"
  },
  "vehicleNumber": {
    "type": "Text",
    "value": "94 87 4040 001-2"
  },
  "vehicleOwner": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleType": {
    "type": "URL",
    "value": "urn:ngsi-ld:VehicleType:vt-fictorail-x40"
  }
}
```

</details>

#### Vehicle NGSI-LD key-values Example

Here is an example of a Vehicle in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:veh-fictorail-x40-0001",
  "type": "Vehicle",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "hasCompositeBrakeBlockRetrofitted": true,
  "inVehicleSeries": "urn:ngsi-ld:VehicleSeries:vs1",
  "manufacturingCountry": "http://data.europa.eu/949/concepts/manufacturing-country/FR",
  "manufacturingSerialNumber": "FR-2026-X40-0001",
  "manufacturingYear": 2026,
  "operationalRestriction": "http://data.europa.eu/949/concepts/restrictions/eratv/2-7-1",
  "previousVehicleNumber": "not applicable",
  "vehicleECM": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleKeeper": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleKeeperMarking": "urn:ngsi-ld:VehicleKeeperMarking:vkm-fict",
  "vehicleNumber": "94 87 4040 001-2",
  "vehicleOwner": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "vehicleType": "urn:ngsi-ld:VehicleType:vt-fictorail-x40",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/Vehicle/context.jsonld"
  ]
}
```

</details>

#### Vehicle NGSI-LD normalized Example

Here is an example of a Vehicle in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:veh-fictorail-x40-0001",
  "type": "Vehicle",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "hasCompositeBrakeBlockRetrofitted": {
    "type": "Property",
    "value": true
  },
  "inVehicleSeries": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleSeries:vs1"
  },
  "manufacturingCountry": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/manufacturing-country/FR"
  },
  "manufacturingSerialNumber": {
    "type": "Property",
    "value": "FR-2026-X40-0001"
  },
  "manufacturingYear": {
    "type": "Property",
    "value": 2026
  },
  "operationalRestriction": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/restrictions/eratv/2-7-1"
  },
  "previousVehicleNumber": {
    "type": "Property",
    "value": "not applicable"
  },
  "vehicleECM": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleKeeper": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleKeeperMarking": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleKeeperMarking:vkm-fict"
  },
  "vehicleNumber": {
    "type": "Property",
    "value": "94 87 4040 001-2"
  },
  "vehicleOwner": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "vehicleType": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:VehicleType:vt-fictorail-x40"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/Vehicle/context.jsonld"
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
