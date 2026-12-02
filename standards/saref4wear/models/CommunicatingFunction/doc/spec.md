<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommunicatingFunction
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4wear/CommunicatingFunction. A function that allows a device to communicate with another device. Subclass of NotifyingFunction (itself a subclass of saref:EventFunction), per the SAREF4WEAR ontology (ETSI TS 103 410-9 clause 4.2.4). The ontology declares no own property for this class beyond the classification itself; communicationProtocol is added for a usable candidate model.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommunicatingFunction'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `communicationProtocol[string]`: Open-vocabulary protocol used by this communicating function, e.g. 'BLE', 'WiFi', 'LoRaWAN'.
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
CommunicatingFunction:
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
      - CommunicatingFunction
      description: NGSI-LD Entity type. It must be equal to 'CommunicatingFunction'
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
    communicationProtocol:
      type: string
      description: Open-vocabulary protocol used by this communicating function, e.g. 'BLE', 'WiFi', 'LoRaWAN'.
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4wear/CommunicatingFunction. A function that allows a device to communicate with another device. Subclass of NotifyingFunction (itself a subclass of saref:EventFunction), per the SAREF4WEAR ontology (ETSI TS 103 410-9 clause 4.2.4). The ontology declares no own property for this class beyond the classification itself; communicationProtocol is added for a usable candidate model.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WEAR,Wearables,Function
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/CommunicatingFunction/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### CommunicatingFunction NGSI-v2 key-values Example

Here is an example of a CommunicatingFunction in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01",
  "type": "CommunicatingFunction",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "communicationProtocol": "BLE"
}
```

</details>

#### CommunicatingFunction NGSI-v2 normalized Example

Here is an example of a CommunicatingFunction in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01",
  "type": "CommunicatingFunction",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4wear/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4WEAR"
  },
  "communicationProtocol": {
    "type": "Text",
    "value": "BLE"
  }
}
```

</details>

#### CommunicatingFunction NGSI-LD key-values Example

Here is an example of a CommunicatingFunction in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01",
  "type": "CommunicatingFunction",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "communicationProtocol": "BLE",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/CommunicatingFunction/context.jsonld"
  ]
}
```

</details>

#### CommunicatingFunction NGSI-LD normalized Example

Here is an example of a CommunicatingFunction in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01",
  "type": "CommunicatingFunction",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4wear/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4WEAR"
  },
  "communicationProtocol": {
    "type": "Property",
    "value": "BLE"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/CommunicatingFunction/context.jsonld"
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
