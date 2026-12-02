<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Certificate
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eradis)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Certificate (era:Certificate's own definition, verbatim, in the source ontology): Base class for those Certificates in the ERADIS register, which allow a IOD/SD described process. Inherits attributes from era:Permission (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Certificate'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `areaOfOperation[uri]`: (33) ‘area of operation’ means a network or networks within one or more Member States where a railway undertaking intends to operate.; Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `borderPointStation[uri]`: Link a certificate to the border station for operations Target type (OperationalPoint/ReferenceBorderPoint) is published under the era-rinf standard.
- `coversDangerousGoods[boolean]`: Covers for a `type of operation` involving the freight transport of dangerous goods
- `coversHighSpeed[boolean]`: Covers for `type of operation` of passenger transport services at speeds higher than 250km/h, or speeds considered as such through TEN-T.
- `coversOnlyShunting[boolean]`: Covers for a `type of operation` limited to only shunting operations
- `relatedCertificate[string]`: Identification number of a related Certificate.
- `transportationVolumeFreight[string]`: The transportation volume for freight services.
- `transportationVolumePassenger[string]`: The transportation volume for passenger services.
- `vehicleTypeCategory[uri]`: Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.
- `vehicleTypeSubCategory[uri]`: Indicates the further classification (but not any family/platform) of vehicles within a vehicle category. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Sub Categories' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/SubCategories), 26 concepts, enumerated below from era-skos.
- `permissionStatus[uri]`: the status of the Permission, from a controlled Vocabulary, expressing how it evolves from being drafted to being valid and eventually possibly revoked/withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `permits[uri]`: the process, activity, role or other scope which the Permission allows to the Requesting Body to execute or hold Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `requestedIn[uri]`: aiming to be enabled to act as covered by the Permission and its conditions, by issuing Target type (Request) is not published as its own SDM model yet.
- `submittedIn[uri]`: The submission of a permission or evidence to a case Target type (Case) is not published as its own SDM model yet.
- `valid[uri]`: valid during a certain time Target type (Interval) is not published as its own SDM model yet.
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
Certificate:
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
      - Certificate
      description: NGSI-LD Entity type. It must be equal to 'Certificate'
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
    areaOfOperation:
      type: string
      format: uri
      description: '(33) ‘area of operation’ means a network or networks within one or more Member States where a railway undertaking intends to operate.; Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    borderPointStation:
      type: string
      format: uri
      description: Link a certificate to the border station for operations Target type (OperationalPoint/ReferenceBorderPoint) is published under the era-rinf standard.
      x-ngsi:
        type: Relationship
    coversDangerousGoods:
      type: boolean
      description: Covers for a `type of operation` involving the freight transport of dangerous goods
      x-ngsi:
        type: Property
    coversHighSpeed:
      type: boolean
      description: Covers for `type of operation` of passenger transport services at speeds higher than 250km/h, or speeds considered as such through TEN-T.
      x-ngsi:
        type: Property
    coversOnlyShunting:
      type: boolean
      description: Covers for a `type of operation` limited to only shunting operations
      x-ngsi:
        type: Property
    relatedCertificate:
      type: string
      description: Identification number of a related Certificate.
      x-ngsi:
        type: Property
    transportationVolumeFreight:
      type: string
      description: The transportation volume for freight services.
      x-ngsi:
        type: Property
    transportationVolumePassenger:
      type: string
      description: The transportation volume for passenger services.
      x-ngsi:
        type: Property
    vehicleTypeCategory:
      type: string
      format: uri
      description: 'Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/Categories), 4 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-types/1X
      - http://data.europa.eu/949/concepts/vehicle-types/3X-4X
      - http://data.europa.eu/949/concepts/vehicle-types/5X
      - http://data.europa.eu/949/concepts/vehicle-types/7X
    vehicleTypeSubCategory:
      type: string
      format: uri
      description: 'Indicates the further classification (but not any family/platform) of vehicles within a vehicle category. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Sub Categories'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-types/SubCategories), 26 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-types/CarCarrier
      - http://data.europa.eu/949/concepts/vehicle-types/Coach
      - http://data.europa.eu/949/concepts/vehicle-types/DrivingCoach
      - http://data.europa.eu/949/concepts/vehicle-types/DrivingVan
      - http://data.europa.eu/949/concepts/vehicle-types/EmergencyVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/EnvrionmentVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/FixedRakeOfCoaches
      - http://data.europa.eu/949/concepts/vehicle-types/FreightTrainset
      - http://data.europa.eu/949/concepts/vehicle-types/FreightWagon
      - http://data.europa.eu/949/concepts/vehicle-types/FreightWagonsRake
      - http://data.europa.eu/949/concepts/vehicle-types/HauledSpecialVehicle
      - http://data.europa.eu/949/concepts/vehicle-types/InfraInspectionVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/Locomotive
      - http://data.europa.eu/949/concepts/vehicle-types/OnTrackMachines
      - http://data.europa.eu/949/concepts/vehicle-types/OtherHauledPassenger
      - http://data.europa.eu/949/concepts/vehicle-types/OtherTractionVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/PassengerTrainset
      - http://data.europa.eu/949/concepts/vehicle-types/PersonnelCarriage
      - http://data.europa.eu/949/concepts/vehicle-types/PowerUnit
      - http://data.europa.eu/949/concepts/vehicle-types/Railcar
      - http://data.europa.eu/949/concepts/vehicle-types/RoadRailVehicles
      - http://data.europa.eu/949/concepts/vehicle-types/SelfPropelledSpecialVehicle
      - http://data.europa.eu/949/concepts/vehicle-types/SeparateRailBogies
      - http://data.europa.eu/949/concepts/vehicle-types/Shunter
      - http://data.europa.eu/949/concepts/vehicle-types/TramTrain
      - http://data.europa.eu/949/concepts/vehicle-types/Van
    permissionStatus:
      type: string
      format: uri
      description: 'the status of the Permission, from a controlled Vocabulary, expressing how it evolves from being drafted to being valid and eventually possibly revoked/withdrawn. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    permits:
      type: string
      format: uri
      description: 'the process, activity, role or other scope which the Permission allows to the Requesting Body to execute or hold Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    requestedIn:
      type: string
      format: uri
      description: aiming to be enabled to act as covered by the Permission and its conditions, by issuing Target type (Request) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    submittedIn:
      type: string
      format: uri
      description: The submission of a permission or evidence to a case Target type (Case) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    valid:
      type: string
      format: uri
      description: valid during a certain time Target type (Interval) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Certificate (era:Certificate''s own definition, verbatim, in the source ontology): Base class for those Certificates in the ERADIS register, which allow a IOD/SD described process. Inherits attributes from era:Permission (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERADIS,Railway,Certification,Compliance
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/Certificate/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eradis
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Certificate NGSI-v2 key-values Example

Here is an example of a Certificate in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Certificate:cert-fictorail-1",
  "type": "Certificate",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaOfOperation": "http://data.europa.eu/949/concepts/area-of-operation/FR-network",
  "borderPointStation": "urn:ngsi-ld:OperationalPoint:fictburg",
  "coversDangerousGoods": true,
  "coversHighSpeed": true,
  "coversOnlyShunting": true,
  "relatedCertificate": "SC-FR-2026-000123",
  "transportationVolumeFreight": "not applicable",
  "transportationVolumePassenger": "up to 8 million passenger-km/year",
  "vehicleTypeCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleTypeSubCategory": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier",
  "permissionStatus": "http://data.europa.eu/949/concepts/permission-status/Granted",
  "permits": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket",
  "requestedIn": "urn:ngsi-ld:Request:req1",
  "submittedIn": "urn:ngsi-ld:Case:case1",
  "valid": "urn:ngsi-ld:Interval:interval1"
}
```

</details>

#### Certificate NGSI-v2 normalized Example

Here is an example of a Certificate in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Certificate:cert-fictorail-1",
  "type": "Certificate",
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
  "areaOfOperation": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/area-of-operation/FR-network"
  },
  "borderPointStation": {
    "type": "URL",
    "value": "urn:ngsi-ld:OperationalPoint:fictburg"
  },
  "coversDangerousGoods": {
    "type": "Boolean",
    "value": true
  },
  "coversHighSpeed": {
    "type": "Boolean",
    "value": true
  },
  "coversOnlyShunting": {
    "type": "Boolean",
    "value": true
  },
  "relatedCertificate": {
    "type": "Text",
    "value": "SC-FR-2026-000123"
  },
  "transportationVolumeFreight": {
    "type": "Text",
    "value": "not applicable"
  },
  "transportationVolumePassenger": {
    "type": "Text",
    "value": "up to 8 million passenger-km/year"
  },
  "vehicleTypeCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleTypeSubCategory": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier"
  },
  "permissionStatus": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permission-status/Granted"
  },
  "permits": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket"
  },
  "requestedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:req1"
  },
  "submittedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Case:case1"
  },
  "valid": {
    "type": "URL",
    "value": "urn:ngsi-ld:Interval:interval1"
  }
}
```

</details>

#### Certificate NGSI-LD key-values Example

Here is an example of a Certificate in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Certificate:cert-fictorail-1",
  "type": "Certificate",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaOfOperation": "http://data.europa.eu/949/concepts/area-of-operation/FR-network",
  "borderPointStation": "urn:ngsi-ld:OperationalPoint:fictburg",
  "coversDangerousGoods": true,
  "coversHighSpeed": true,
  "coversOnlyShunting": true,
  "relatedCertificate": "SC-FR-2026-000123",
  "transportationVolumeFreight": "not applicable",
  "transportationVolumePassenger": "up to 8 million passenger-km/year",
  "vehicleTypeCategory": "http://data.europa.eu/949/concepts/vehicle-types/1X",
  "vehicleTypeSubCategory": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier",
  "permissionStatus": "http://data.europa.eu/949/concepts/permission-status/Granted",
  "permits": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket",
  "requestedIn": "urn:ngsi-ld:Request:req1",
  "submittedIn": "urn:ngsi-ld:Case:case1",
  "valid": "urn:ngsi-ld:Interval:interval1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/Certificate/context.jsonld"
  ]
}
```

</details>

#### Certificate NGSI-LD normalized Example

Here is an example of a Certificate in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Certificate:cert-fictorail-1",
  "type": "Certificate",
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
  "areaOfOperation": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/area-of-operation/FR-network"
  },
  "borderPointStation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OperationalPoint:fictburg"
  },
  "coversDangerousGoods": {
    "type": "Property",
    "value": true
  },
  "coversHighSpeed": {
    "type": "Property",
    "value": true
  },
  "coversOnlyShunting": {
    "type": "Property",
    "value": true
  },
  "relatedCertificate": {
    "type": "Property",
    "value": "SC-FR-2026-000123"
  },
  "transportationVolumeFreight": {
    "type": "Property",
    "value": "not applicable"
  },
  "transportationVolumePassenger": {
    "type": "Property",
    "value": "up to 8 million passenger-km/year"
  },
  "vehicleTypeCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-types/1X"
  },
  "vehicleTypeSubCategory": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-types/CarCarrier"
  },
  "permissionStatus": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permission-status/Granted"
  },
  "permits": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permits/PlaceOnMarket"
  },
  "requestedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:req1"
  },
  "submittedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Case:case1"
  },
  "valid": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Interval:interval1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eradis/models/Certificate/context.jsonld"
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
