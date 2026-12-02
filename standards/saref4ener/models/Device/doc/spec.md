<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Device
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/Device. A specialization of a saref:Device that exposes a power profile with power sequences to the CEM. Most of the existing devices can expose at most one power profile, but there are special cases in which more than one power profiles can be exposed by the same device. For example, consider the case of a combined fridge-freezer in which there are 2 logical devices (fridge and freezer) combined in 1 physical device. This combined device can expose 2 power profiles, one for the fridge and one for the freezer. A s4ee:Device (e.g. a household appliance or a smart meter) can also receive events about overload warning severity level and related load control commands (LoadControlEventData) Specializes saref:Device (core SAREF ontology, not itself translated in this candidate) with SAREF4ENER-specific properties.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Device'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `receives[uri]`: A relationship between a device (e.g., an appliance or a smart meter) and a load control event Relationship to LoadControlEventData.
- `brandName[string]`: Provides the name of the brand of a device. Useful where the name of the brand and the vendor differs.
- `deviceCode[string]`: Provides a device code for the device as defined by the manufacturer.
- `deviceName[string]`: Provides the name of the device as defined by the manufacturer.
- `hardwareRevision[string]`: Indicates the hardware revision of the device as defined by the manufacturer.
- `hasManufacturer[string]`: A reference to the manufacturer of the device (saref:Manufacturer, core SAREF concept not itself translated in this candidate).
- `serialNumber[string]`: Indicates the serial number of a device as defined by the manufacturer. Usually the same as printed on the case.
- `softwareRevision[string]`: Indicates the software revision of a device as defined by the manufacturer.
- `vendorCode[string]`: Provides a code for the vendor of the device as defined by the manufacturer.
- `vendorName[string]`: Provides the name of the vendor of the device as defined by the manufacturer.
- `hasPowerSource[string]`: Indicates the power source of a device. Possible values are e.g. mainsSinglePhase or battery Controlled vocabulary (PowerSource).
- `hasRole[uri]`: Each Resource Manager provides one or more energy Roles Relationship to Role.
- `firmwareVersion[string]`: Version identifier of the firmware used in the device (provided by the manufacturer)
- `hasManufacturerNodeIdentification[string]`: A node identification for the device as defined by the manufacturer. This could be used for the identification of a device, even if it was removed from the network and re-joined later with changed node address.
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
Device:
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
      - Device
      description: NGSI-LD Entity type. It must be equal to 'Device'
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
    receives:
      type: string
      format: uri
      description: A relationship between a device (e.g., an appliance or a smart meter) and a load control event Relationship to LoadControlEventData.
      x-ngsi:
        type: Relationship
    brandName:
      type: string
      description: Provides the name of the brand of a device. Useful where the name of the brand and the vendor differs.
      x-ngsi:
        type: Property
    deviceCode:
      type: string
      description: Provides a device code for the device as defined by the manufacturer.
      x-ngsi:
        type: Property
    deviceName:
      type: string
      description: Provides the name of the device as defined by the manufacturer.
      x-ngsi:
        type: Property
    hardwareRevision:
      type: string
      description: Indicates the hardware revision of the device as defined by the manufacturer.
      x-ngsi:
        type: Property
    hasManufacturer:
      type: string
      description: A reference to the manufacturer of the device (saref:Manufacturer, core SAREF concept not itself translated in this candidate).
      x-ngsi:
        type: Property
    serialNumber:
      type: string
      description: Indicates the serial number of a device as defined by the manufacturer. Usually the same as printed on the case.
      x-ngsi:
        type: Property
    softwareRevision:
      type: string
      description: Indicates the software revision of a device as defined by the manufacturer.
      x-ngsi:
        type: Property
    vendorCode:
      type: string
      description: Provides a code for the vendor of the device as defined by the manufacturer.
      x-ngsi:
        type: Property
    vendorName:
      type: string
      description: Provides the name of the vendor of the device as defined by the manufacturer.
      x-ngsi:
        type: Property
    hasPowerSource:
      type: string
      enum:
      - BatteryPowerSource
      - DCPowerSource
      - Mains3Phase
      - MainsSinglePhase
      description: Indicates the power source of a device. Possible values are e.g. mainsSinglePhase or battery Controlled vocabulary (PowerSource).
      x-ngsi:
        type: Property
    hasRole:
      type: string
      format: uri
      description: Each Resource Manager provides one or more energy Roles Relationship to Role.
      x-ngsi:
        type: Relationship
    firmwareVersion:
      type: string
      description: Version identifier of the firmware used in the device (provided by the manufacturer)
      x-ngsi:
        type: Property
    hasManufacturerNodeIdentification:
      type: string
      description: A node identification for the device as defined by the manufacturer. This could be used for the identification of a device, even if it was removed from the network and re-joined later with changed node address.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/Device. A specialization of a saref:Device that exposes a power profile with power sequences to the CEM. Most of the existing devices can expose at most one power profile, but there are special cases in which more than one power profiles can be exposed by the same device. For example, consider the case of a combined fridge-freezer in which there are 2 logical devices (fridge and freezer) combined in 1 physical device. This combined device can expose 2 power profiles, one for the fridge and one for the freezer. A s4ee:Device (e.g. a household appliance or a smart meter) can also receive events about overload warning severity level and related load control commands (LoadControlEventData) Specializes saref:Device (core SAREF ontology, not itself translated in this candidate) with SAREF4ENER-specific properties.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,DeviceRoles
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Device/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Device NGSI-v2 key-values Example

Here is an example of a Device in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:001",
  "type": "Device",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "receives": "urn:ngsi-ld:LoadControlEventData:001",
  "brandName": "Example brandName",
  "deviceCode": "EX-001",
  "deviceName": "Example deviceName",
  "hardwareRevision": "example-hardwareRevision",
  "hasManufacturer": "example-hasManufacturer",
  "serialNumber": "example-serialNumber",
  "softwareRevision": "example-softwareRevision",
  "vendorCode": "EX-001",
  "vendorName": "Example vendorName",
  "hasPowerSource": "MainsSinglePhase",
  "hasRole": "urn:ngsi-ld:Role:001",
  "firmwareVersion": "example-firmwareVersion",
  "hasManufacturerNodeIdentification": "example-hasManufacturerNodeIdentification"
}
```

</details>

#### Device NGSI-v2 normalized Example

Here is an example of a Device in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:001",
  "type": "Device",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "ETSI"
  },
  "receives": {
    "type": "URL",
    "value": "urn:ngsi-ld:LoadControlEventData:001"
  },
  "brandName": {
    "type": "Text",
    "value": "Example brandName"
  },
  "deviceCode": {
    "type": "Text",
    "value": "EX-001"
  },
  "deviceName": {
    "type": "Text",
    "value": "Example deviceName"
  },
  "hardwareRevision": {
    "type": "Text",
    "value": "example-hardwareRevision"
  },
  "hasManufacturer": {
    "type": "Text",
    "value": "example-hasManufacturer"
  },
  "serialNumber": {
    "type": "Text",
    "value": "example-serialNumber"
  },
  "softwareRevision": {
    "type": "Text",
    "value": "example-softwareRevision"
  },
  "vendorCode": {
    "type": "Text",
    "value": "EX-001"
  },
  "vendorName": {
    "type": "Text",
    "value": "Example vendorName"
  },
  "hasPowerSource": {
    "type": "Text",
    "value": "MainsSinglePhase"
  },
  "hasRole": {
    "type": "URL",
    "value": "urn:ngsi-ld:Role:001"
  },
  "firmwareVersion": {
    "type": "Text",
    "value": "example-firmwareVersion"
  },
  "hasManufacturerNodeIdentification": {
    "type": "Text",
    "value": "example-hasManufacturerNodeIdentification"
  }
}
```

</details>

#### Device NGSI-LD key-values Example

Here is an example of a Device in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:001",
  "type": "Device",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "receives": "urn:ngsi-ld:LoadControlEventData:001",
  "brandName": "Example brandName",
  "deviceCode": "EX-001",
  "deviceName": "Example deviceName",
  "hardwareRevision": "example-hardwareRevision",
  "hasManufacturer": "example-hasManufacturer",
  "serialNumber": "example-serialNumber",
  "softwareRevision": "example-softwareRevision",
  "vendorCode": "EX-001",
  "vendorName": "Example vendorName",
  "hasPowerSource": "MainsSinglePhase",
  "hasRole": "urn:ngsi-ld:Role:001",
  "firmwareVersion": "example-firmwareVersion",
  "hasManufacturerNodeIdentification": "example-hasManufacturerNodeIdentification",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Device/context.jsonld"
  ]
}
```

</details>

#### Device NGSI-LD normalized Example

Here is an example of a Device in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:001",
  "type": "Device",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ener/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "ETSI"
  },
  "receives": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LoadControlEventData:001"
  },
  "brandName": {
    "type": "Property",
    "value": "Example brandName"
  },
  "deviceCode": {
    "type": "Property",
    "value": "EX-001"
  },
  "deviceName": {
    "type": "Property",
    "value": "Example deviceName"
  },
  "hardwareRevision": {
    "type": "Property",
    "value": "example-hardwareRevision"
  },
  "hasManufacturer": {
    "type": "Property",
    "value": "example-hasManufacturer"
  },
  "serialNumber": {
    "type": "Property",
    "value": "example-serialNumber"
  },
  "softwareRevision": {
    "type": "Property",
    "value": "example-softwareRevision"
  },
  "vendorCode": {
    "type": "Property",
    "value": "EX-001"
  },
  "vendorName": {
    "type": "Property",
    "value": "Example vendorName"
  },
  "hasPowerSource": {
    "type": "Property",
    "value": "MainsSinglePhase"
  },
  "hasRole": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Role:001"
  },
  "firmwareVersion": {
    "type": "Property",
    "value": "example-firmwareVersion"
  },
  "hasManufacturerNodeIdentification": {
    "type": "Property",
    "value": "example-hasManufacturerNodeIdentification"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/Device/context.jsonld"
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
