<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GridMeter
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/GridMeter. Metering device that remotely records real electricity consumption. This device allows to control all the information regarding consumption for any time range, automatically and remotely. Subclass of saref:Meter (core SAREF); inherited saref:Meter/saref:Device properties (e.g. hasManufacturer, hasModel) are documented on the core SAREF Meter model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GridMeter'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasActivityCalendar[uri]`: The activity calendar of a meter.
- `hasClock[uri]`: The clock of the meter.
- `hasFirmware[uri]`: The firmware of the meter.
- `hasNetworkInterface[uri]`: The network interface of the meter.
- `hasProfileGeneric[uri]`: The profile generic of a meter.
- `hasScriptTable[uri]`: The script table of a meter.
- `hasSingleScheduledAction[uri]`: The single scheduled action of a meter.
- `hasPropertyValue[uri]`: Relationship (saref:hasPropertyValue, core SAREF). Links the meter to a saref:PropertyValue (core SAREF class, not modelled in this standard) whose saref:isValueOfProperty must be a MeterProperty instance -- this is how a GridMeter's own property values (e.g. PowerLimit, Manufacturer, ScreenDisplay) are attached to it.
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
GridMeter:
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
      - GridMeter
      description: NGSI-LD Entity type. It must be equal to 'GridMeter'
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
    hasActivityCalendar:
      type: string
      format: uri
      description: The activity calendar of a meter.
      x-ngsi:
        type: Relationship
    hasClock:
      type: string
      format: uri
      description: The clock of the meter.
      x-ngsi:
        type: Relationship
    hasFirmware:
      type: string
      format: uri
      description: The firmware of the meter.
      x-ngsi:
        type: Relationship
    hasNetworkInterface:
      type: string
      format: uri
      description: The network interface of the meter.
      x-ngsi:
        type: Relationship
    hasProfileGeneric:
      type: string
      format: uri
      description: The profile generic of a meter.
      x-ngsi:
        type: Relationship
    hasScriptTable:
      type: string
      format: uri
      description: The script table of a meter.
      x-ngsi:
        type: Relationship
    hasSingleScheduledAction:
      type: string
      format: uri
      description: The single scheduled action of a meter.
      x-ngsi:
        type: Relationship
    hasPropertyValue:
      type: string
      format: uri
      description: Relationship (saref:hasPropertyValue, core SAREF). Links the meter to a saref:PropertyValue (core SAREF class, not modelled in this standard) whose saref:isValueOfProperty must be a MeterProperty instance -- this is how a GridMeter's own property values (e.g. PowerLimit, Manufacturer, ScreenDisplay) are attached to it.
  type: object
  description: https://saref.etsi.org/saref4grid/GridMeter. Metering device that remotely records real electricity consumption. This device allows to control all the information regarding consumption for any time range, automatically and remotely. Subclass of saref:Meter (core SAREF); inherited saref:Meter/saref:Device properties (e.g. hasManufacturer, hasModel) are documented on the core SAREF Meter model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,SmartMeter,DeviceManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/GridMeter/schema.json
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

#### GridMeter NGSI-v2 key-values Example

Here is an example of a GridMeter in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMeter:001",
  "type": "GridMeter",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasActivityCalendar": "urn:ngsi-ld:ActivityCalendar:ActivityCalendarContract1-1234",
  "hasClock": "urn:ngsi-ld:Clock:Clock1234",
  "hasFirmware": "urn:ngsi-ld:Firmware:ActivePLCFirmware",
  "hasNetworkInterface": "urn:ngsi-ld:NetworkInterface:MacAddress1234",
  "hasProfileGeneric": "urn:ngsi-ld:ProfileGeneric:IncrementalLoadProfile1234",
  "hasScriptTable": "urn:ngsi-ld:ScriptTable:DisconnectScriptTable",
  "hasSingleScheduledAction": "urn:ngsi-ld:SingleScheduledAction:DisconnectControlScheduler",
  "hasPropertyValue": "urn:ngsi-ld:PropertyValue:ScrollDisplayMode-Value1"
}
```

</details>

#### GridMeter NGSI-v2 normalized Example

Here is an example of a GridMeter in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMeter:001",
  "type": "GridMeter",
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
  "hasActivityCalendar": {
    "type": "URL",
    "value": "urn:ngsi-ld:ActivityCalendar:ActivityCalendarContract1-1234"
  },
  "hasClock": {
    "type": "URL",
    "value": "urn:ngsi-ld:Clock:Clock1234"
  },
  "hasFirmware": {
    "type": "URL",
    "value": "urn:ngsi-ld:Firmware:ActivePLCFirmware"
  },
  "hasNetworkInterface": {
    "type": "URL",
    "value": "urn:ngsi-ld:NetworkInterface:MacAddress1234"
  },
  "hasProfileGeneric": {
    "type": "URL",
    "value": "urn:ngsi-ld:ProfileGeneric:IncrementalLoadProfile1234"
  },
  "hasScriptTable": {
    "type": "URL",
    "value": "urn:ngsi-ld:ScriptTable:DisconnectScriptTable"
  },
  "hasSingleScheduledAction": {
    "type": "URL",
    "value": "urn:ngsi-ld:SingleScheduledAction:DisconnectControlScheduler"
  },
  "hasPropertyValue": {
    "type": "URL",
    "value": "urn:ngsi-ld:PropertyValue:ScrollDisplayMode-Value1"
  }
}
```

</details>

#### GridMeter NGSI-LD key-values Example

Here is an example of a GridMeter in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMeter:001",
  "type": "GridMeter",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasActivityCalendar": "urn:ngsi-ld:ActivityCalendar:ActivityCalendarContract1-1234",
  "hasClock": "urn:ngsi-ld:Clock:Clock1234",
  "hasFirmware": "urn:ngsi-ld:Firmware:ActivePLCFirmware",
  "hasNetworkInterface": "urn:ngsi-ld:NetworkInterface:MacAddress1234",
  "hasProfileGeneric": "urn:ngsi-ld:ProfileGeneric:IncrementalLoadProfile1234",
  "hasScriptTable": "urn:ngsi-ld:ScriptTable:DisconnectScriptTable",
  "hasSingleScheduledAction": "urn:ngsi-ld:SingleScheduledAction:DisconnectControlScheduler",
  "hasPropertyValue": "urn:ngsi-ld:PropertyValue:ScrollDisplayMode-Value1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/GridMeter/context.jsonld"
  ]
}
```

</details>

#### GridMeter NGSI-LD normalized Example

Here is an example of a GridMeter in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMeter:001",
  "type": "GridMeter",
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
  "hasActivityCalendar": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ActivityCalendar:ActivityCalendarContract1-1234"
  },
  "hasClock": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Clock:Clock1234"
  },
  "hasFirmware": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Firmware:ActivePLCFirmware"
  },
  "hasNetworkInterface": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NetworkInterface:MacAddress1234"
  },
  "hasProfileGeneric": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ProfileGeneric:IncrementalLoadProfile1234"
  },
  "hasScriptTable": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ScriptTable:DisconnectScriptTable"
  },
  "hasSingleScheduledAction": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SingleScheduledAction:DisconnectControlScheduler"
  },
  "hasPropertyValue": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PropertyValue:ScrollDisplayMode-Value1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/GridMeter/context.jsonld"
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
