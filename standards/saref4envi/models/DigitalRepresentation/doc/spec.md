<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DigitalRepresentation
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/DigitalRepresentation. A digital representation encapsulates a physical object accessible via Web services. Top-level class (general addition to SAREF, clause 5.1 of ETSI TS 103 410-2); not a subclass of any other SAREF4ENVI class.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DigitalRepresentation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hasTag[array]`: A relationship stating the tags that can be assigned to an entity (e.g., a digital representation). Model: [https://saref.etsi.org/saref4envi/hasTag](https://saref.etsi.org/saref4envi/hasTag)
- `encapsulates[uri]`: A relation between a digital representation and the physical object(s) it represents. Functional (single-valued) in the ontology. Links to any SAREF/SAREF4ENVI FeatureOfInterest or FeatureKind entity (e.g. a Container, a Waste, a Light). Model: [https://saref.etsi.org/saref4envi/encapsulates](https://saref.etsi.org/saref4envi/encapsulates)
- `isAccessibleThrough[uri]`: The relation between a digital representation and the saref:Service (or saref:ServiceOfInterest) which it is accessible through. Functional (single-valued); saref:Service belongs to SAREF Core, out of this candidate's scope. Model: [https://saref.etsi.org/saref4envi/isAccessibleThrough](https://saref.etsi.org/saref4envi/isAccessibleThrough)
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
DigitalRepresentation:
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
      - DigitalRepresentation
      description: NGSI-LD Entity type. It must be equal to 'DigitalRepresentation'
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
    hasTag:
      type: array
      items:
        type: string
      description: A relationship stating the tags that can be assigned to an entity (e.g., a digital representation).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/hasTag
    encapsulates:
      type: string
      format: uri
      description: A relation between a digital representation and the physical object(s) it represents. Functional (single-valued) in the ontology. Links to any SAREF/SAREF4ENVI FeatureOfInterest or FeatureKind entity (e.g. a Container, a Waste, a Light).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/encapsulates
    isAccessibleThrough:
      type: string
      format: uri
      description: The relation between a digital representation and the saref:Service (or saref:ServiceOfInterest) which it is accessible through. Functional (single-valued); saref:Service belongs to SAREF Core, out of this candidate's scope.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isAccessibleThrough
  type: object
  description: https://saref.etsi.org/saref4envi/DigitalRepresentation. A digital representation encapsulates a physical object accessible via Web services. Top-level class (general addition to SAREF, clause 5.1 of ETSI TS 103 410-2); not a subclass of any other SAREF4ENVI class.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,General
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/DigitalRepresentation/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### DigitalRepresentation NGSI-v2 key-values Example

Here is an example of a DigitalRepresentation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalRepresentation:container-0042-twin",
  "type": "DigitalRepresentation",
  "dateCreated": "2026-02-01T08:00:00Z",
  "dateModified": "2026-09-20T10:15:00Z",
  "source": "https://example.org/digital-twins/container-0042-twin",
  "dataProvider": "AjuntamentDeBarcelona",
  "hasTag": [
    "outdoor-asset",
    "waste-management",
    "public-infrastructure"
  ],
  "encapsulates": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "isAccessibleThrough": "urn:ngsi-ld:Service:digital-twin-api-01"
}
```

</details>

#### DigitalRepresentation NGSI-v2 normalized Example

Here is an example of a DigitalRepresentation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalRepresentation:container-0042-twin",
  "type": "DigitalRepresentation",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-02-01T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-20T10:15:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/digital-twins/container-0042-twin"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "hasTag": {
    "type": "StructuredValue",
    "value": [
      "outdoor-asset",
      "waste-management",
      "public-infrastructure"
    ]
  },
  "encapsulates": {
    "type": "URL",
    "value": "urn:ngsi-ld:Container:barcelona-eixample-0042"
  },
  "isAccessibleThrough": {
    "type": "URL",
    "value": "urn:ngsi-ld:Service:digital-twin-api-01"
  }
}
```

</details>

#### DigitalRepresentation NGSI-LD key-values Example

Here is an example of a DigitalRepresentation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalRepresentation:container-0042-twin",
  "type": "DigitalRepresentation",
  "dateCreated": "2026-02-01T08:00:00Z",
  "dateModified": "2026-09-20T10:15:00Z",
  "source": "https://example.org/digital-twins/container-0042-twin",
  "dataProvider": "AjuntamentDeBarcelona",
  "hasTag": [
    "outdoor-asset",
    "waste-management",
    "public-infrastructure"
  ],
  "encapsulates": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "isAccessibleThrough": "urn:ngsi-ld:Service:digital-twin-api-01",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/DigitalRepresentation/context.jsonld"
  ]
}
```

</details>

#### DigitalRepresentation NGSI-LD normalized Example

Here is an example of a DigitalRepresentation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DigitalRepresentation:container-0042-twin",
  "type": "DigitalRepresentation",
  "dateCreated": {
    "type": "Property",
    "value": "2026-02-01T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-20T10:15:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/digital-twins/container-0042-twin"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "hasTag": {
    "type": "Property",
    "value": [
      "outdoor-asset",
      "waste-management",
      "public-infrastructure"
    ]
  },
  "encapsulates": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Container:barcelona-eixample-0042"
  },
  "isAccessibleThrough": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Service:digital-twin-api-01"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/DigitalRepresentation/context.jsonld"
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
