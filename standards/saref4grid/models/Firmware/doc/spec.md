<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Firmware
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4grid)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4grid/Firmware. [COSEM] This class holds identification information related to administration and maintenance of meters. They are not communication parameters but allow the device management.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Firmware'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasFirmwareVersion[string]`: [COSEM] Textual description of the firmware version running on the device.
- `hasVendorId[integer]`: [COSEM] Unique vendor identifier assigned by the PRIME Alliance.
- `hasProductId[integer]`: [COSEM] Vendor-assigned unique identifier for the specific product.
- `hasObis[string]`: [COSEM/IEC 62056] OBIS (OBject Identification System) code uniquely identifying this COSEM object instance within the metering equipment.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasFirmwareVersion`
- `hasProductId`
- `hasVendorId`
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
Firmware:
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
      - Firmware
      description: NGSI-LD Entity type. It must be equal to 'Firmware'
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
    hasFirmwareVersion:
      type: string
      description: '[COSEM] Textual description of the firmware version running on the device.'
      x-ngsi:
        type: Property
    hasVendorId:
      type: integer
      description: '[COSEM] Unique vendor identifier assigned by the PRIME Alliance.'
      x-ngsi:
        type: Property
    hasProductId:
      type: integer
      description: '[COSEM] Vendor-assigned unique identifier for the specific product.'
      x-ngsi:
        type: Property
    hasObis:
      type: string
      description: '[COSEM/IEC 62056] OBIS (OBject Identification System) code uniquely identifying this COSEM object instance within the metering equipment.'
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4grid/Firmware. [COSEM] This class holds identification information related to administration and maintenance of meters. They are not communication parameters but allow the device management.
  required:
  - id
  - type
  - hasFirmwareVersion
  - hasVendorId
  - hasProductId
  x-version: 0.0.1
  x-model-tags: SAREF4GRID,SmartGrid,SmartMeter,DeviceManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/Firmware/schema.json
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

#### Firmware NGSI-v2 key-values Example

Here is an example of a Firmware in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Firmware:001",
  "type": "Firmware",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasFirmwareVersion": "2.14.3",
  "hasVendorId": 1234,
  "hasProductId": 5678,
  "hasObis": "0.0.0.2.0.255"
}
```

</details>

#### Firmware NGSI-v2 normalized Example

Here is an example of a Firmware in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Firmware:001",
  "type": "Firmware",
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
  "hasFirmwareVersion": {
    "type": "Text",
    "value": "2.14.3"
  },
  "hasVendorId": {
    "type": "Number",
    "value": 1234
  },
  "hasProductId": {
    "type": "Number",
    "value": 5678
  },
  "hasObis": {
    "type": "Text",
    "value": "0.0.0.2.0.255"
  }
}
```

</details>

#### Firmware NGSI-LD key-values Example

Here is an example of a Firmware in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Firmware:001",
  "type": "Firmware",
  "dateCreated": "2024-06-05T10:00:00Z",
  "dateModified": "2025-04-25T10:00:00Z",
  "source": "https://saref.etsi.org/saref4grid/v2.1.1/",
  "dataProvider": "ETSI",
  "hasFirmwareVersion": "2.14.3",
  "hasVendorId": 1234,
  "hasProductId": 5678,
  "hasObis": "0.0.0.2.0.255",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/Firmware/context.jsonld"
  ]
}
```

</details>

#### Firmware NGSI-LD normalized Example

Here is an example of a Firmware in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Firmware:001",
  "type": "Firmware",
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
  "hasFirmwareVersion": {
    "type": "Property",
    "value": "2.14.3"
  },
  "hasVendorId": {
    "type": "Property",
    "value": 1234
  },
  "hasProductId": {
    "type": "Property",
    "value": 5678
  },
  "hasObis": {
    "type": "Property",
    "value": "0.0.0.2.0.255"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4grid/models/Firmware/context.jsonld"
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
