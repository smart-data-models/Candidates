<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EnergyAndPowerProperty
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/EnergyAndPowerProperty. Class to group those properties related to the energy and power of power lines. Subclass of saref:Property (core SAREF). SAREF4GRID does not aim to provide an exhaustive definition of all the properties defined in IEC 62056-6-2; instead it defines this set of general, named individual properties (listed in the propertyType enum below, e.g. s4grid:ActiveEnergy, s4grid:Voltage) and lets more specific, meter/OBIS-specific properties be related to them via SKOS (skos:broader/skos:narrower). This model represents one instance of such a (general or specific) property.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EnergyAndPowerProperty'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `propertyType[string]`: The specific kind of energy/power property this instance represents, drawn from the SAREF4GRID controlled vocabulary of named EnergyAndPowerProperty individuals (the 'general' properties of Figures 14-15 of the specification); a meter/OBIS-specific property narrower than one of these can reference it via broaderPropertyType.
- `broaderPropertyType[string]`: Property (skos:broader). When this instance represents a specific, narrower, OBIS-identified property (e.g. 'TotalIncrementalActiveEnergyImport'), this names the general EnergyAndPowerProperty individual it specializes.
- `hasObis[string]`: [COSEM/IEC 62056] OBIS code identifying this power-line property instance.
- `unitOfMeasure[string]`: Unit of measure of the property's values, where defined (om:... unit from the Ontology of units of Measure referenced by SAREF4GRID).
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `propertyType`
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
EnergyAndPowerProperty:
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
      - EnergyAndPowerProperty
      description: NGSI-LD Entity type. It must be equal to 'EnergyAndPowerProperty'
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
    propertyType:
      type: string
      enum:
      - ActiveEnergy
      - ActivePower
      - ApparentPower
      - Current
      - DemandRegister
      - PowerFactor
      - ReactiveEnergy
      - ReactivePower
      - Voltage
      description: The specific kind of energy/power property this instance represents, drawn from the SAREF4GRID controlled vocabulary of named EnergyAndPowerProperty individuals (the 'general' properties of Figures 14-15 of the specification); a meter/OBIS-specific property narrower than one of these can reference it via broaderPropertyType.
      x-ngsi:
        type: Property
    broaderPropertyType:
      type: string
      enum:
      - ActiveEnergy
      - ActivePower
      - ApparentPower
      - Current
      - DemandRegister
      - PowerFactor
      - ReactiveEnergy
      - ReactivePower
      - Voltage
      description: Property (skos:broader). When this instance represents a specific, narrower, OBIS-identified property (e.g. 'TotalIncrementalActiveEnergyImport'), this names the general EnergyAndPowerProperty individual it specializes.
    hasObis:
      type: string
      description: '[COSEM/IEC 62056] OBIS code identifying this power-line property instance.'
      x-ngsi:
        type: Property
    unitOfMeasure:
      type: string
      description: Unit of measure of the property's values, where defined (om:... unit from the Ontology of units of Measure referenced by SAREF4GRID).
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4grid/EnergyAndPowerProperty. Class to group those properties related to the energy and power of power lines. Subclass of saref:Property (core SAREF). SAREF4GRID does not aim to provide an exhaustive definition of all the properties defined in IEC 62056-6-2; instead it defines this set of general, named individual properties (listed in the propertyType enum below, e.g. s4grid:ActiveEnergy, s4grid:Voltage) and lets more specific, meter/OBIS-specific properties be related to them via SKOS (skos:broader/skos:narrower). This model represents one instance of such a (general or specific) property.
  required:
  - id
  - type
  - propertyType
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,PowerQuality,Metering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/EnergyAndPowerProperty/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### EnergyAndPowerProperty NGSI-v2 key-values Example

Here is an example of a EnergyAndPowerProperty in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyAndPowerProperty:001",
  "type": "EnergyAndPowerProperty",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "propertyType": "ActiveEnergy",
  "broaderPropertyType": "ActiveEnergy",
  "hasObis": "1.0.1.8.0.255",
  "unitOfMeasure": "kWh"
}
```

</details>

#### EnergyAndPowerProperty NGSI-v2 normalized Example

Here is an example of a EnergyAndPowerProperty in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyAndPowerProperty:001",
  "type": "EnergyAndPowerProperty",
  "dateCreated": {
    "type": "DateTime",
    "value": "2024-06-05T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2025-04-25T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4grid/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "propertyType": {
    "type": "Text",
    "value": "ActiveEnergy"
  },
  "broaderPropertyType": {
    "type": "Text",
    "value": "ActiveEnergy"
  },
  "hasObis": {
    "type": "Text",
    "value": "1.0.1.8.0.255"
  },
  "unitOfMeasure": {
    "type": "Text",
    "value": "kWh"
  }
}
```

</details>

#### EnergyAndPowerProperty NGSI-LD key-values Example

Here is an example of a EnergyAndPowerProperty in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyAndPowerProperty:001",
  "type": "EnergyAndPowerProperty",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "propertyType": "ActiveEnergy",
  "broaderPropertyType": "ActiveEnergy",
  "hasObis": "1.0.1.8.0.255",
  "unitOfMeasure": "kWh",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/EnergyAndPowerProperty/context.jsonld"
  ]
}
```

</details>

#### EnergyAndPowerProperty NGSI-LD normalized Example

Here is an example of a EnergyAndPowerProperty in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyAndPowerProperty:001",
  "type": "EnergyAndPowerProperty",
  "dateCreated": {
    "type": "Property",
    "value": "2024-06-05T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2025-04-25T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4grid/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "propertyType": {
    "type": "Property",
    "value": "ActiveEnergy"
  },
  "broaderPropertyType": {
    "type": "Property",
    "value": "ActiveEnergy"
  },
  "hasObis": {
    "type": "Property",
    "value": "1.0.1.8.0.255"
  },
  "unitOfMeasure": {
    "type": "Property",
    "value": "kWh"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/EnergyAndPowerProperty/context.jsonld"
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
