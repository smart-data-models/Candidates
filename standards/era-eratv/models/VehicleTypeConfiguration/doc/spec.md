<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleTypeConfiguration
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle type configuration (era:VehicleTypeConfiguration's own definition, verbatim, in the source ontology): The combination of supported Gauge, Energy Systems and/or CCO Systems for a vehicle type**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleTypeConfiguration'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `forEnergySupplySystem[uri]`: Configuration corresponding to the rinf concept in energy supply system. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Energy Supply Systems' SKOS concept scheme (http://data.europa.eu/949/concepts/energy-supply-systems/EnergySupplySystems), 19 concepts, enumerated below from era-skos.
- `forOnBoardClassA[uri]`: Configuration corresponding to the rinf concept in ETC CCS. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'ETCS Equipment Levels' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/ETCSEquipmentLevels), 17 concepts, enumerated below from era-skos.
- `forOnBoardClassB[uri]`: Configuration corresponding to the rinf concept in Other Protection Control and Warnings concepts. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Other Protection Control and Warnings' SKOS concept scheme (http://data.europa.eu/949/concepts/other-protection-control-warning/OtherProtectionControlWarnings), 47 concepts, enumerated below from era-skos.
- `forWheelSetGauge[uri]`: Configuration corresponding to the rinf concept in wheel set gauge concepts Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Nominal Track Gauges' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.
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
VehicleTypeConfiguration:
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
      - VehicleTypeConfiguration
      description: NGSI-LD Entity type. It must be equal to 'VehicleTypeConfiguration'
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
    forEnergySupplySystem:
      type: string
      format: uri
      description: 'Configuration corresponding to the rinf concept in energy supply system. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Energy Supply Systems'' SKOS concept scheme (http://data.europa.eu/949/concepts/energy-supply-systems/EnergySupplySystems), 19 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/energy-supply-systems/AC10
      - http://data.europa.eu/949/concepts/energy-supply-systems/AC20
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC30
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC40
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC60
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC70
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC80
      - http://data.europa.eu/949/concepts/energy-supply-systems/DC90
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1-2kv
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1000V-ac-16-2-3hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1000v-ac-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/1500v-ac-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/3x400v-50hz
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/autonomous
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/dc-1-5kv-specific-case-fr
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/hybrid
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/none-for-hauled-passenger-vehicles-and-special-vehicles
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/notFitted
      - http://data.europa.eu/949/concepts/energy-supply-systems/eratv/three-phase
    forOnBoardClassA:
      type: string
      format: uri
      description: 'Configuration corresponding to the rinf concept in ETC CCS. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''ETCS Equipment Levels'' SKOS concept scheme (http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/ETCSEquipmentLevels), 17 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_860_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2008_386_EC_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_463_EU_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_696_EU_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2012_696_EU_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2015_14_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2015_14_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2019_776_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2019_776_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2020_420_Only_German_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation_EU_2020_420_Only_German_Set_3
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Implementing_Regulation__EU_2020_387_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_1
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_2
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Regulation_2016_919_Set_3
      - http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/eratv/Regulation_2020_387_Set_3
    forOnBoardClassB:
      type: string
      format: uri
      description: 'Configuration corresponding to the rinf concept in Other Protection Control and Warnings concepts. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Other Protection Control and Warnings'' SKOS concept scheme (http://data.europa.eu/949/concepts/other-protection-control-warning/OtherProtectionControlWarnings), 47 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/other-protection-control-warning/01
      - http://data.europa.eu/949/concepts/other-protection-control-warning/02
      - http://data.europa.eu/949/concepts/other-protection-control-warning/04
      - http://data.europa.eu/949/concepts/other-protection-control-warning/07
      - http://data.europa.eu/949/concepts/other-protection-control-warning/09
      - http://data.europa.eu/949/concepts/other-protection-control-warning/10
      - http://data.europa.eu/949/concepts/other-protection-control-warning/100
      - http://data.europa.eu/949/concepts/other-protection-control-warning/12
      - http://data.europa.eu/949/concepts/other-protection-control-warning/13
      - http://data.europa.eu/949/concepts/other-protection-control-warning/16
      - http://data.europa.eu/949/concepts/other-protection-control-warning/19
      - http://data.europa.eu/949/concepts/other-protection-control-warning/21
      - http://data.europa.eu/949/concepts/other-protection-control-warning/23
      - http://data.europa.eu/949/concepts/other-protection-control-warning/25
      - http://data.europa.eu/949/concepts/other-protection-control-warning/26
      - http://data.europa.eu/949/concepts/other-protection-control-warning/27
      - http://data.europa.eu/949/concepts/other-protection-control-warning/28
      - http://data.europa.eu/949/concepts/other-protection-control-warning/29
      - http://data.europa.eu/949/concepts/other-protection-control-warning/30
      - http://data.europa.eu/949/concepts/other-protection-control-warning/32
      - http://data.europa.eu/949/concepts/other-protection-control-warning/33
      - http://data.europa.eu/949/concepts/other-protection-control-warning/34
      - http://data.europa.eu/949/concepts/other-protection-control-warning/36
      - http://data.europa.eu/949/concepts/other-protection-control-warning/37
      - http://data.europa.eu/949/concepts/other-protection-control-warning/38
      - http://data.europa.eu/949/concepts/other-protection-control-warning/39
      - http://data.europa.eu/949/concepts/other-protection-control-warning/40
      - http://data.europa.eu/949/concepts/other-protection-control-warning/41
      - http://data.europa.eu/949/concepts/other-protection-control-warning/42
      - http://data.europa.eu/949/concepts/other-protection-control-warning/43
      - http://data.europa.eu/949/concepts/other-protection-control-warning/44
      - http://data.europa.eu/949/concepts/other-protection-control-warning/45
      - http://data.europa.eu/949/concepts/other-protection-control-warning/46
      - http://data.europa.eu/949/concepts/other-protection-control-warning/47
      - http://data.europa.eu/949/concepts/other-protection-control-warning/48
      - http://data.europa.eu/949/concepts/other-protection-control-warning/49
      - http://data.europa.eu/949/concepts/other-protection-control-warning/50
      - http://data.europa.eu/949/concepts/other-protection-control-warning/51
      - http://data.europa.eu/949/concepts/other-protection-control-warning/52
      - http://data.europa.eu/949/concepts/other-protection-control-warning/53
      - http://data.europa.eu/949/concepts/other-protection-control-warning/55
      - http://data.europa.eu/949/concepts/other-protection-control-warning/56
      - http://data.europa.eu/949/concepts/other-protection-control-warning/57
      - http://data.europa.eu/949/concepts/other-protection-control-warning/58
      - http://data.europa.eu/949/concepts/other-protection-control-warning/59
      - http://data.europa.eu/949/concepts/other-protection-control-warning/60
      - http://data.europa.eu/949/concepts/other-protection-control-warning/61
    forWheelSetGauge:
      type: string
      format: uri
      description: 'Configuration corresponding to the rinf concept in wheel set gauge concepts Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Nominal Track Gauges'' SKOS concept scheme (http://data.europa.eu/949/concepts/nominal-track-gauges/NominalTrackGauges), 8 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/nominal-track-gauges/10
      - http://data.europa.eu/949/concepts/nominal-track-gauges/20
      - http://data.europa.eu/949/concepts/nominal-track-gauges/30
      - http://data.europa.eu/949/concepts/nominal-track-gauges/40
      - http://data.europa.eu/949/concepts/nominal-track-gauges/50
      - http://data.europa.eu/949/concepts/nominal-track-gauges/60
      - http://data.europa.eu/949/concepts/nominal-track-gauges/70
      - http://data.europa.eu/949/concepts/nominal-track-gauges/80
  type: object
  description: 'Vehicle type configuration (era:VehicleTypeConfiguration''s own definition, verbatim, in the source ontology): The combination of supported Gauge, Energy Systems and/or CCO Systems for a vehicle type'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeConfiguration/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VehicleTypeConfiguration NGSI-v2 key-values Example

Here is an example of a VehicleTypeConfiguration in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "type": "VehicleTypeConfiguration",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "forEnergySupplySystem": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10",
  "forOnBoardClassA": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1",
  "forOnBoardClassB": "http://data.europa.eu/949/concepts/other-protection-control-warning/01",
  "forWheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
}
```

</details>

#### VehicleTypeConfiguration NGSI-v2 normalized Example

Here is an example of a VehicleTypeConfiguration in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "type": "VehicleTypeConfiguration",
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
  "forEnergySupplySystem": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10"
  },
  "forOnBoardClassA": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1"
  },
  "forOnBoardClassB": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/other-protection-control-warning/01"
  },
  "forWheelSetGauge": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  }
}
```

</details>

#### VehicleTypeConfiguration NGSI-LD key-values Example

Here is an example of a VehicleTypeConfiguration in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "type": "VehicleTypeConfiguration",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "forEnergySupplySystem": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10",
  "forOnBoardClassA": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1",
  "forOnBoardClassB": "http://data.europa.eu/949/concepts/other-protection-control-warning/01",
  "forWheelSetGauge": "http://data.europa.eu/949/concepts/nominal-track-gauges/30",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeConfiguration/context.jsonld"
  ]
}
```

</details>

#### VehicleTypeConfiguration NGSI-LD normalized Example

Here is an example of a VehicleTypeConfiguration in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeConfiguration:vtc1",
  "type": "VehicleTypeConfiguration",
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
  "forEnergySupplySystem": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/energy-supply-systems/AC10"
  },
  "forOnBoardClassA": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/etcs-equipment-on-board-level/Decision_2006_679_EC_Set_1"
  },
  "forOnBoardClassB": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/other-protection-control-warning/01"
  },
  "forWheelSetGauge": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/nominal-track-gauges/30"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeConfiguration/context.jsonld"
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
