<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EnergyConstraint
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ener/EnergyConstraint. The energy constraint described in the Allowed Limit Range or Power Limit.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EnergyConstraint'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `allowedLimitRange[uri]`: This property indicates the various AllowedLimitRanges or PowerLimits that this PowerConstraint object consists of. Relationship to AllowedLimitRange.
- `rangeBoundary[uri]`: Boundaries of the power range of this PEBC.AllowedLimitRange. The CEM is allowed to choose values within this range for the power envelope for the limit as described in limit_type. The start of the range shall be smaller or equal than the end of the range. Relationship to NumberRange.
- `hasLowerAveragePower[integer]`: The lower average power associated with this Energy constraint.
- `hasUpperAveragePower[integer]`: The upper average power of an Energy constraint of a Power Envelope profile.
- `hasStartTime[date-time]`: The moment this constraint becomes valid.
- `hasEndTime[string]`: The moment until which this constraint is valid. ISO 8601 duration (e.g. 'PT30M').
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
EnergyConstraint:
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
      - EnergyConstraint
      description: NGSI-LD Entity type. It must be equal to 'EnergyConstraint'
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
    allowedLimitRange:
      type: string
      format: uri
      description: This property indicates the various AllowedLimitRanges or PowerLimits that this PowerConstraint object consists of. Relationship to AllowedLimitRange.
      x-ngsi:
        type: Relationship
    rangeBoundary:
      type: string
      format: uri
      description: Boundaries of the power range of this PEBC.AllowedLimitRange. The CEM is allowed to choose values within this range for the power envelope for the limit as described in limit_type. The start of the range shall be smaller or equal than the end of the range. Relationship to NumberRange.
      x-ngsi:
        type: Relationship
    hasLowerAveragePower:
      type: integer
      description: The lower average power associated with this Energy constraint.
      x-ngsi:
        type: Property
    hasUpperAveragePower:
      type: integer
      description: The upper average power of an Energy constraint of a Power Envelope profile.
      x-ngsi:
        type: Property
    hasStartTime:
      type: string
      format: date-time
      description: The moment this constraint becomes valid.
      x-ngsi:
        type: Property
    hasEndTime:
      type: string
      description: The moment until which this constraint is valid. ISO 8601 duration (e.g. 'PT30M').
      x-ngsi:
        type: Property
  type: object
  description: https://saref.etsi.org/saref4ener/EnergyConstraint. The energy constraint described in the Allowed Limit Range or Power Limit.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENER,PowerLimitation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/EnergyConstraint/schema.json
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

#### EnergyConstraint NGSI-v2 key-values Example

Here is an example of a EnergyConstraint in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyConstraint:001",
  "type": "EnergyConstraint",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "allowedLimitRange": "urn:ngsi-ld:AllowedLimitRange:001",
  "rangeBoundary": "urn:ngsi-ld:NumberRange:001",
  "hasLowerAveragePower": 3,
  "hasUpperAveragePower": 3,
  "hasStartTime": "2026-10-14T10:00:00Z",
  "hasEndTime": "PT30M"
}
```

</details>

#### EnergyConstraint NGSI-v2 normalized Example

Here is an example of a EnergyConstraint in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyConstraint:001",
  "type": "EnergyConstraint",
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
  "allowedLimitRange": {
    "type": "URL",
    "value": "urn:ngsi-ld:AllowedLimitRange:001"
  },
  "rangeBoundary": {
    "type": "URL",
    "value": "urn:ngsi-ld:NumberRange:001"
  },
  "hasLowerAveragePower": {
    "type": "Number",
    "value": 3
  },
  "hasUpperAveragePower": {
    "type": "Number",
    "value": 3
  },
  "hasStartTime": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasEndTime": {
    "type": "Text",
    "value": "PT30M"
  }
}
```

</details>

#### EnergyConstraint NGSI-LD key-values Example

Here is an example of a EnergyConstraint in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyConstraint:001",
  "type": "EnergyConstraint",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ener/v2.1.1/",
  "dataProvider": "ETSI",
  "allowedLimitRange": "urn:ngsi-ld:AllowedLimitRange:001",
  "rangeBoundary": "urn:ngsi-ld:NumberRange:001",
  "hasLowerAveragePower": 3,
  "hasUpperAveragePower": 3,
  "hasStartTime": "2026-10-14T10:00:00Z",
  "hasEndTime": "PT30M",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/EnergyConstraint/context.jsonld"
  ]
}
```

</details>

#### EnergyConstraint NGSI-LD normalized Example

Here is an example of a EnergyConstraint in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EnergyConstraint:001",
  "type": "EnergyConstraint",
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
  "allowedLimitRange": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AllowedLimitRange:001"
  },
  "rangeBoundary": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:NumberRange:001"
  },
  "hasLowerAveragePower": {
    "type": "Property",
    "value": 3
  },
  "hasUpperAveragePower": {
    "type": "Property",
    "value": 3
  },
  "hasStartTime": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "hasEndTime": {
    "type": "Property",
    "value": "PT30M"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ener/models/EnergyConstraint/context.jsonld"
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
