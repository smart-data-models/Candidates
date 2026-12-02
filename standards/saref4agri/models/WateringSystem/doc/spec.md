<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WateringSystem
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/WateringSystem. A class to describe a system that dispenses or irrigates water. Subclass of ssn:System (W3C SSN, not modeled here); inherited ssn:System vocabulary (ssn:implements, generic composition semantics) is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. See the ex:ArvalisIrrinovStation01 example in ETSI TS 103 410-6 clause 4.3.2, Figure 9, which has sub-systems (ssn:hasSubSystem) including SoilTensiometer sensors.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WateringSystem'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: A human-readable name for this watering system, e.g. 'ex:ArvalisIrrinovStation01'.
- `hasSubSystem[array]`: ssn:hasSubSystem (inverse: ssn:deployedSystem context). The components of this watering system, e.g. WateringGun, WateringValve and SoilTensiometer instances.
- `status[string]`: The current operational state of the watering system.
- `isHostedBy[uri]`: sosa:isHostedBy (inverse: sosa:hosts). The Platform hosting this system.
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
WateringSystem:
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
      - WateringSystem
      description: NGSI-LD Entity type. It must be equal to 'WateringSystem'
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
    name:
      type: string
      description: A human-readable name for this watering system, e.g. 'ex:ArvalisIrrinovStation01'.
      x-ngsi:
        type: Property
    hasSubSystem:
      type: array
      items:
        type: string
        format: uri
      description: 'ssn:hasSubSystem (inverse: ssn:deployedSystem context). The components of this watering system, e.g. WateringGun, WateringValve and SoilTensiometer instances.'
      x-ngsi:
        type: Relationship
    status:
      type: string
      enum:
      - active
      - inactive
      description: The current operational state of the watering system.
      x-ngsi:
        type: Property
    isHostedBy:
      type: string
      format: uri
      description: 'sosa:isHostedBy (inverse: sosa:hosts). The Platform hosting this system.'
      x-ngsi:
        type: Relationship
  type: object
  description: https://saref.etsi.org/saref4agri/WateringSystem. A class to describe a system that dispenses or irrigates water. Subclass of ssn:System (W3C SSN, not modeled here); inherited ssn:System vocabulary (ssn:implements, generic composition semantics) is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. See the ex:ArvalisIrrinovStation01 example in ETSI TS 103 410-6 clause 4.3.2, Figure 9, which has sub-systems (ssn:hasSubSystem) including SoilTensiometer sensors.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,SmartIrrigation,System
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/WateringSystem/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### WateringSystem NGSI-v2 key-values Example

Here is an example of a WateringSystem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01",
  "type": "WateringSystem",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-06-14T06:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "name": "Arvalis Irrinov Station 01",
  "hasSubSystem": [
    "urn:ngsi-ld:SoilTensiometer:ArvalisIrrinovStation01SoilSensor02",
    "urn:ngsi-ld:WateringValve:ArvalisIrrinovStation01Valve01"
  ],
  "status": "active",
  "isHostedBy": "urn:ngsi-ld:Platform:ArvalisLand07"
}
```

</details>

#### WateringSystem NGSI-v2 normalized Example

Here is an example of a WateringSystem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01",
  "type": "WateringSystem",
  "dateCreated": {
    "type": "DateTime",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2016-06-14T06:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Arvalis"
  },
  "name": {
    "type": "Text",
    "value": "Arvalis Irrinov Station 01"
  },
  "hasSubSystem": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:SoilTensiometer:ArvalisIrrinovStation01SoilSensor02",
      "urn:ngsi-ld:WateringValve:ArvalisIrrinovStation01Valve01"
    ]
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "isHostedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Platform:ArvalisLand07"
  }
}
```

</details>

#### WateringSystem NGSI-LD key-values Example

Here is an example of a WateringSystem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01",
  "type": "WateringSystem",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2016-06-14T06:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "name": "Arvalis Irrinov Station 01",
  "hasSubSystem": [
    "urn:ngsi-ld:SoilTensiometer:ArvalisIrrinovStation01SoilSensor02",
    "urn:ngsi-ld:WateringValve:ArvalisIrrinovStation01Valve01"
  ],
  "status": "active",
  "isHostedBy": "urn:ngsi-ld:Platform:ArvalisLand07",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/WateringSystem/context.jsonld"
  ]
}
```

</details>

#### WateringSystem NGSI-LD normalized Example

Here is an example of a WateringSystem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01",
  "type": "WateringSystem",
  "dateCreated": {
    "type": "Property",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2016-06-14T06:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Arvalis"
  },
  "name": {
    "type": "Property",
    "value": "Arvalis Irrinov Station 01"
  },
  "hasSubSystem": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:SoilTensiometer:ArvalisIrrinovStation01SoilSensor02",
      "urn:ngsi-ld:WateringValve:ArvalisIrrinovStation01Valve01"
    ]
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "isHostedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Platform:ArvalisLand07"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/WateringSystem/context.jsonld"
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
