<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: UUID
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4inma/UUID . A universally unique identifier (UUID) is a 128-bit number used to identify items, also known as a globally unique identifier (GUID); documented in ISO/IEC 11578:1996 and ITU-T Rec. X.667 | ISO/IEC 9834-8:2005. Subclass of s4inma:ID per the SAREF4INMA ontology; the generic hasIDValue property is inherited from ID and documented there (this class uses the equivalent, more specific hasUUIDValue property instead, which is declared in the ontology as a sub-property of hasIDValue).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'UUID'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasUUIDValue[uuid]`: The value of the UUID in its canonical 8-4-4-4-12 hexadecimal textual representation. Model: [https://saref.etsi.org/saref4inma/hasUUIDValue](https://saref.etsi.org/saref4inma/hasUUIDValue)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasUUIDValue`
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
UUID:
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
      - UUID
      description: NGSI-LD Entity type. It must be equal to 'UUID'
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
    hasUUIDValue:
      type: string
      format: uuid
      pattern: ^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$
      description: The value of the UUID in its canonical 8-4-4-4-12 hexadecimal textual representation.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4inma/hasUUIDValue
  type: object
  description: https://saref.etsi.org/saref4inma/UUID . A universally unique identifier (UUID) is a 128-bit number used to identify items, also known as a globally unique identifier (GUID); documented in ISO/IEC 11578:1996 and ITU-T Rec. X.667 | ISO/IEC 9834-8:2005. Subclass of s4inma:ID per the SAREF4INMA ontology; the generic hasIDValue property is inherited from ID and documented there (this class uses the equivalent, more specific hasUUIDValue property instead, which is declared in the ontology as a sub-property of hasIDValue).
  required:
  - id
  - type
  - hasUUIDValue
  x-version: 0.0.1
  x-model-tags: SAREF4INMA,Identifier,Manufacturing
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/UUID/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4inma
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### UUID NGSI-v2 key-values Example

Here is an example of a UUID in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UUID:f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "type": "UUID",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasUUIDValue": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
}
```

</details>

#### UUID NGSI-v2 normalized Example

Here is an example of a UUID in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UUID:f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "type": "UUID",
  "dateCreated": {
    "type": "DateTime",
    "value": "2024-09-02T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2024-09-02T08:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4inma/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4INMA"
  },
  "hasUUIDValue": {
    "type": "Text",
    "value": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
  }
}
```

</details>

#### UUID NGSI-LD key-values Example

Here is an example of a UUID in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UUID:f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "type": "UUID",
  "dateCreated": "2024-09-02T08:00:00Z",
  "dateModified": "2024-09-02T08:00:00Z",
  "source": "https://saref.etsi.org/saref4inma/v2.1.1/",
  "dataProvider": "SAREF4INMA",
  "hasUUIDValue": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/UUID/context.jsonld"
  ]
}
```

</details>

#### UUID NGSI-LD normalized Example

Here is an example of a UUID in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:UUID:f47ac10b-58cc-4372-a567-0e02b2c3d479",
  "type": "UUID",
  "dateCreated": {
    "type": "Property",
    "value": "2024-09-02T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2024-09-02T08:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4inma/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4INMA"
  },
  "hasUUIDValue": {
    "type": "Property",
    "value": "f47ac10b-58cc-4372-a567-0e02b2c3d479"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4inma/models/UUID/context.jsonld"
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
