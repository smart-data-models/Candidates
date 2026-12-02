<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WaterDevice
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4watr/WaterDevice. A water device is a device that is also a water asset. Subclass of WaterAsset and saref:Device per the SAREF4WATR ontology (saref:Device imported, not separately modeled here). This is the root device class: FireHydrant, Pump and Valve inherit these properties with no additions of their own, while WaterMeter adds further properties of its own. Own properties: hasFabricationNumber, hasFirmwareVersion, hasHardwareVersion, operatesAtRadioFrequency, requiresPower.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WaterDevice'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasFabricationNumber[string]`: subPropertyOf saref:hasIdentifier. The fabrication number of a device. Maps to s4watr:hasFabricationNumber.
- `hasFirmwareVersion[string]`: subPropertyOf saref:hasVersion. The firmware version of a device. Maps to s4watr:hasFirmwareVersion.
- `hasHardwareVersion[string]`: subPropertyOf saref:hasVersion. The hardware version of a device. Maps to s4watr:hasHardwareVersion.
- `operatesAtRadioFrequency[number]`: The radio frequency (Hz) at which a device operates. Maps to s4watr:operatesAtRadioFrequency.
- `requiresPower[number]`: The power (W) required by a device. Maps to s4watr:requiresPower.
- `location[object]`: Geoproperty. Geojson reference to the item. Maps to geo:hasGeometry in the SAREF4WATR/GeoSPARQL ontology.
  - `type[string]`
  - `coordinates[array]`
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
WaterDevice:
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
      - WaterDevice
      description: NGSI-LD Entity type. It must be equal to 'WaterDevice'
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
  type: object
  description: 'https://saref.etsi.org/saref4watr/WaterDevice. A water device is a device that is also a water asset. Subclass of WaterAsset and saref:Device per the SAREF4WATR ontology (saref:Device imported, not separately modeled here). This is the root device class: FireHydrant, Pump and Valve inherit these properties with no additions of their own, while WaterMeter adds further properties of its own. Own properties: hasFabricationNumber, hasFirmwareVersion, hasHardwareVersion, operatesAtRadioFrequency, requiresPower.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WATR,Water,Device
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/WaterDevice/schema.json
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

#### WaterDevice NGSI-v2 key-values Example

Here is an example of a WaterDevice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterDevice:001",
  "type": "WaterDevice",
  "dateCreated": "2026-01-10T08:00:00Z",
  "dateModified": "2026-09-15T10:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/WaterDevice",
  "dataProvider": "Aqualia",
  "hasFabricationNumber": "WD-2024-00412",
  "hasFirmwareVersion": "3.1.0",
  "hasHardwareVersion": "2.0",
  "operatesAtRadioFrequency": 868000000,
  "requiresPower": 2.5,
  "location": {
    "type": "Point",
    "coordinates": [-3.7038, 40.4168]
  }
}
```

</details>

#### WaterDevice NGSI-v2 normalized Example

Here is an example of a WaterDevice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterDevice:001",
  "type": "WaterDevice",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-15T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4watr/WaterDevice"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Aqualia"
  },
  "hasFabricationNumber": {
    "type": "Text",
    "value": "WD-2024-00412"
  },
  "hasFirmwareVersion": {
    "type": "Text",
    "value": "3.1.0"
  },
  "hasHardwareVersion": {
    "type": "Text",
    "value": "2.0"
  },
  "operatesAtRadioFrequency": {
    "type": "Number",
    "value": 868000000
  },
  "requiresPower": {
    "type": "Number",
    "value": 2.5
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
  }
}
```

</details>

#### WaterDevice NGSI-LD key-values Example

Here is an example of a WaterDevice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterDevice:001",
  "type": "WaterDevice",
  "dateCreated": "2026-01-10T08:00:00Z",
  "dateModified": "2026-09-15T10:00:00Z",
  "source": "https://saref.etsi.org/saref4watr/WaterDevice",
  "dataProvider": "Aqualia",
  "hasFabricationNumber": "WD-2024-00412",
  "hasFirmwareVersion": "3.1.0",
  "hasHardwareVersion": "2.0",
  "operatesAtRadioFrequency": 868000000,
  "requiresPower": 2.5,
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7038,
      40.4168
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/WaterDevice/context.jsonld"
  ]
}
```

</details>

#### WaterDevice NGSI-LD normalized Example

Here is an example of a WaterDevice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WaterDevice:001",
  "type": "WaterDevice",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-15T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4watr/WaterDevice"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Aqualia"
  },
  "hasFabricationNumber": {
    "type": "Property",
    "value": "WD-2024-00412"
  },
  "hasFirmwareVersion": {
    "type": "Property",
    "value": "3.1.0"
  },
  "hasHardwareVersion": {
    "type": "Property",
    "value": "2.0"
  },
  "operatesAtRadioFrequency": {
    "type": "Property",
    "value": 868000000
  },
  "requiresPower": {
    "type": "Property",
    "value": 2.5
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
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/WaterDevice/context.jsonld"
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
