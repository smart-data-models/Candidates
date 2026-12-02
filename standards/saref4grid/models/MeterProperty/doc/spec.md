<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: MeterProperty
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/MeterProperty. Class to group those properties related to electric grid meters. Subclass of saref:Property (core SAREF). Same general/specific-via-SKOS pattern as EnergyAndPowerProperty, scoped to meter (device-level, not power-line) properties; these are the properties a GridMeter links to via saref:hasPropertyValue.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'MeterProperty'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `propertyType[string]`: The specific kind of meter property this instance represents, drawn from the SAREF4GRID controlled vocabulary of named MeterProperty individuals (the 'general' properties of Figure 6 of the specification).
- `broaderPropertyType[string]`: Property (skos:broader). When this instance represents a specific, narrower, OBIS-identified property (e.g. 'ActivePowerLimitContract1TariffPeriod1'), this names the general MeterProperty individual it specializes.
- `hasObis[string]`: [COSEM/IEC 62056] OBIS code identifying this meter property instance.
- `unitOfMeasure[string]`: Unit of measure of the property's values, where defined (e.g. om:watt). Notice that some meter properties do not specify a unit of measure.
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
MeterProperty:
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
      - MeterProperty
      description: NGSI-LD Entity type. It must be equal to 'MeterProperty'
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
      - BillingPeriod
      - LongPowerFailuresNumber
      - Manufacturer
      - Network
      - Phase
      - PhaseAngle
      - PowerLimit
      - PowerQuality
      - ProfileStatus
      - Quadrant
      - ScreenDisplay
      - Threshold
      - TimeThreshold
      - TransformerRatio
      - VoltageSagNumber
      - VoltageSwellNumber
      description: The specific kind of meter property this instance represents, drawn from the SAREF4GRID controlled vocabulary of named MeterProperty individuals (the 'general' properties of Figure 6 of the specification).
      x-ngsi:
        type: Property
    broaderPropertyType:
      type: string
      enum:
      - BillingPeriod
      - LongPowerFailuresNumber
      - Manufacturer
      - Network
      - Phase
      - PhaseAngle
      - PowerLimit
      - PowerQuality
      - ProfileStatus
      - Quadrant
      - ScreenDisplay
      - Threshold
      - TimeThreshold
      - TransformerRatio
      - VoltageSagNumber
      - VoltageSwellNumber
      description: Property (skos:broader). When this instance represents a specific, narrower, OBIS-identified property (e.g. 'ActivePowerLimitContract1TariffPeriod1'), this names the general MeterProperty individual it specializes.
    hasObis:
      type: string
      description: '[COSEM/IEC 62056] OBIS code identifying this meter property instance.'
      x-ngsi:
        type: Property
    unitOfMeasure:
      type: string
      description: Unit of measure of the property's values, where defined (e.g. om:watt). Notice that some meter properties do not specify a unit of measure.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4grid/MeterProperty. Class to group those properties related to electric grid meters. Subclass of saref:Property (core SAREF). Same general/specific-via-SKOS pattern as EnergyAndPowerProperty, scoped to meter (device-level, not power-line) properties; these are the properties a GridMeter links to via saref:hasPropertyValue.
  required:
  - id
  - type
  - propertyType
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,PowerQuality,Metering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/MeterProperty/schema.json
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

#### MeterProperty NGSI-v2 key-values Example

Here is an example of a MeterProperty in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeterProperty:001",
  "type": "MeterProperty",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "propertyType": "PowerLimit",
  "broaderPropertyType": "PowerLimit",
  "hasObis": "0.1.17.0.0.255",
  "unitOfMeasure": "W"
}
```

</details>

#### MeterProperty NGSI-v2 normalized Example

Here is an example of a MeterProperty in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeterProperty:001",
  "type": "MeterProperty",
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
    "value": "PowerLimit"
  },
  "broaderPropertyType": {
    "type": "Text",
    "value": "PowerLimit"
  },
  "hasObis": {
    "type": "Text",
    "value": "0.1.17.0.0.255"
  },
  "unitOfMeasure": {
    "type": "Text",
    "value": "W"
  }
}
```

</details>

#### MeterProperty NGSI-LD key-values Example

Here is an example of a MeterProperty in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeterProperty:001",
  "type": "MeterProperty",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "propertyType": "PowerLimit",
  "broaderPropertyType": "PowerLimit",
  "hasObis": "0.1.17.0.0.255",
  "unitOfMeasure": "W",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/MeterProperty/context.jsonld"
  ]
}
```

</details>

#### MeterProperty NGSI-LD normalized Example

Here is an example of a MeterProperty in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeterProperty:001",
  "type": "MeterProperty",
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
    "value": "PowerLimit"
  },
  "broaderPropertyType": {
    "type": "Property",
    "value": "PowerLimit"
  },
  "hasObis": {
    "type": "Property",
    "value": "0.1.17.0.0.255"
  },
  "unitOfMeasure": {
    "type": "Property",
    "value": "W"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/MeterProperty/context.jsonld"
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
