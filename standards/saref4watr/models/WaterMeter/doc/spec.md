<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WaterMeter
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4watr/WaterMeter. A water meter is an instrument intended to measure continuously, memorize, and display the volume of water passing through the meter. Subclass of WaterDevice and saref:Meter (saref:Meter imported, not separately modeled here) per the SAREF4WATR ontology, restricted to saref:hasProperty allValuesFrom s4watr:WaterMeterProperty and saref:observes someValuesFrom s4watr:WaterFlowProperty. WaterMeter adds real restrictions beyond WaterDevice so it is given a full schema here rather than a bare stub. Own properties: hasFabricationNumber, hasFirmwareVersion, hasHardwareVersion, operatesAtRadioFrequency, requiresPower (repeated from WaterDevice), plus hasProperty, observes.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WaterMeter'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geoproperty. Geojson reference to the item. Maps to geo:hasGeometry in the SAREF4WATR/GeoSPARQL ontology.
  - `type[string]`
  - `coordinates[array]`
- `hasFabricationNumber[string]`: subPropertyOf saref:hasIdentifier. The fabrication number of a device. Maps to s4watr:hasFabricationNumber.
- `hasFirmwareVersion[string]`: subPropertyOf saref:hasVersion. The firmware version of a device. Maps to s4watr:hasFirmwareVersion.
- `hasHardwareVersion[string]`: subPropertyOf saref:hasVersion. The hardware version of a device. Maps to s4watr:hasHardwareVersion.
- `operatesAtRadioFrequency[number]`: The radio frequency (Hz) at which a device operates. Maps to s4watr:operatesAtRadioFrequency.
- `requiresPower[number]`: The power (W) required by a device. Maps to s4watr:requiresPower.
- `hasProperty[array]`: The water-meter-specific properties (battery/operating-time telemetry) this meter reports, drawn from the SAREF4WATR WaterMeterProperty taxonomy. Maps to saref:hasProperty.
- `observes[array]`: The water-flow properties this meter observes/measures, drawn from the SAREF4WATR WaterFlowProperty taxonomy. Maps to saref:observes.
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
WaterMeter:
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
      - WaterMeter
      description: NGSI-LD Entity type. It must be equal to 'WaterMeter'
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
    location:
      type: object
      description: Geoproperty. Geojson reference to the item. Maps to geo:hasGeometry in the SAREF4WATR/GeoSPARQL ontology.
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
    hasFabricationNumber:
      type: string
      description: subPropertyOf saref:hasIdentifier. The fabrication number of a device. Maps to s4watr:hasFabricationNumber.
      x-ngsi:
        type: Property
    hasFirmwareVersion:
      type: string
      description: subPropertyOf saref:hasVersion. The firmware version of a device. Maps to s4watr:hasFirmwareVersion.
      x-ngsi:
        type: Property
    hasHardwareVersion:
      type: string
      description: subPropertyOf saref:hasVersion. The hardware version of a device. Maps to s4watr:hasHardwareVersion.
      x-ngsi:
        type: Property
    operatesAtRadioFrequency:
      type: number
      description: The radio frequency (Hz) at which a device operates. Maps to s4watr:operatesAtRadioFrequency.
      x-ngsi:
        type: Property
    requiresPower:
      type: number
      description: The power (W) required by a device. Maps to s4watr:requiresPower.
      x-ngsi:
        type: Property
    hasProperty:
      type: array
      description: The water-meter-specific properties (battery/operating-time telemetry) this meter reports, drawn from the SAREF4WATR WaterMeterProperty taxonomy. Maps to saref:hasProperty.
      x-ngsi:
        type: Property
      items:
        type: string
        enum:
        - BatteryOperatingTime
        - BatteryRemainingTime
        - BatteryLastChange
        - MeterOnTime
        - MeterOperatingTime
    observes:
      type: array
      description: The water-flow properties this meter observes/measures, drawn from the SAREF4WATR WaterFlowProperty taxonomy. Maps to saref:observes.
      x-ngsi:
        type: Property
      items:
        type: string
        enum:
        - FlowPressure
        - FlowRate
        - FlowTemperature
        - FlowVolume
  type: object
  description: 'https://saref.etsi.org/saref4watr/WaterMeter. A water meter is an instrument intended to measure continuously, memorize, and display the volume of water passing through the meter. Subclass of WaterDevice and saref:Meter (saref:Meter imported, not separately modeled here) per the SAREF4WATR ontology, restricted to saref:hasProperty allValuesFrom s4watr:WaterMeterProperty and saref:observes someValuesFrom s4watr:WaterFlowProperty. WaterMeter adds real restrictions beyond WaterDevice so it is given a full schema here rather than a bare stub. Own properties: hasFabricationNumber, hasFirmwareVersion, hasHardwareVersion, operatesAtRadioFrequency, requiresPower (repeated from WaterDevice), plus hasProperty, observes.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WATR,Water,Device
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/WaterMeter/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### WaterMeter NGSI-v2 key-values Example

Here is an example of a WaterMeter in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterMeter:001",
  "type": "WaterMeter",
  "dateCreated": "2026-01-05T06:00:00Z",
  "dateModified": "2026-01-05T06:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/WaterMeter",
  "dataProvider": "Aqualia",
  "location": {
    "type": "Point",
    "coordinates": [-3.7038, 40.4168]
  },
  "hasFabricationNumber": "WM-2024-00831",
  "hasFirmwareVersion": "2.3.1",
  "hasHardwareVersion": "1.0",
  "operatesAtRadioFrequency": 868000000,
  "requiresPower": 0.05,
  "hasProperty": ["BatteryRemainingTime", "MeterOperatingTime"],
  "observes": ["FlowRate", "FlowVolume"]
}
```

</details>

#### WaterMeter NGSI-v2 normalized Example

Here is an example of a WaterMeter in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterMeter:001",
  "type": "WaterMeter",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-05T06:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-01-05T06:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4watr/WaterMeter"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Aqualia"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4168
      ]
    }
  },
  "hasFabricationNumber": {
    "type": "Text",
    "value": "WM-2024-00831"
  },
  "hasFirmwareVersion": {
    "type": "Text",
    "value": "2.3.1"
  },
  "hasHardwareVersion": {
    "type": "Text",
    "value": "1.0"
  },
  "operatesAtRadioFrequency": {
    "type": "Number",
    "value": 868000000
  },
  "requiresPower": {
    "type": "Number",
    "value": 0.05
  },
  "hasProperty": {
    "type": "StructuredValue",
    "value": [
      "BatteryRemainingTime",
      "MeterOperatingTime"
    ]
  },
  "observes": {
    "type": "StructuredValue",
    "value": [
      "FlowRate",
      "FlowVolume"
    ]
  }
}
```

</details>

#### WaterMeter NGSI-LD key-values Example

Here is an example of a WaterMeter in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterMeter:001",
  "type": "WaterMeter",
  "dateCreated": "2026-01-05T06:00:00Z",
  "dateModified": "2026-01-05T06:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/WaterMeter",
  "dataProvider": "Aqualia",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7038,
      40.4168
    ]
  },
  "hasFabricationNumber": "WM-2024-00831",
  "hasFirmwareVersion": "2.3.1",
  "hasHardwareVersion": "1.0",
  "operatesAtRadioFrequency": 868000000,
  "requiresPower": 0.05,
  "hasProperty": [
    "BatteryRemainingTime",
    "MeterOperatingTime"
  ],
  "observes": [
    "FlowRate",
    "FlowVolume"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/WaterMeter/context.jsonld"
  ]
}
```

</details>

#### WaterMeter NGSI-LD normalized Example

Here is an example of a WaterMeter in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterMeter:001",
  "type": "WaterMeter",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-05T06:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-01-05T06:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4watr/WaterMeter"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Aqualia"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4168
      ]
    }
  },
  "hasFabricationNumber": {
    "type": "Property",
    "value": "WM-2024-00831"
  },
  "hasFirmwareVersion": {
    "type": "Property",
    "value": "2.3.1"
  },
  "hasHardwareVersion": {
    "type": "Property",
    "value": "1.0"
  },
  "operatesAtRadioFrequency": {
    "type": "Property",
    "value": 868000000
  },
  "requiresPower": {
    "type": "Property",
    "value": 0.05
  },
  "hasProperty": {
    "type": "Property",
    "value": [
      "BatteryRemainingTime",
      "MeterOperatingTime"
    ]
  },
  "observes": {
    "type": "Property",
    "value": [
      "FlowRate",
      "FlowVolume"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/WaterMeter/context.jsonld"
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
