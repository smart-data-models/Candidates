<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Classifications
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-classifications)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A single code value within one of the FEDeRATED Classifications ontology's controlled vocabularies -- document types, cargo/container/package/equipment types, dangerous goods and nature-of-cargo codes, transport modality and movement types, seal condition codes, TEN-T core network corridor names, etc. (classifications:Classifications and its ~14 subclasses). Modeled generically -- see the classificationScheme property -- rather than as one entity type per subclass, since the source ontology is a codelist/taxonomy, not a set of independently-structured entity types.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Classifications'. Name preserved verbatim from the base ontology's own root class (rdfs:label 'Classifications', plural).
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label (rdfs:label in the source, where declared -- not every individual has one). Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: rdfs:comment in the source, where declared.
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `code[string]`: The code value's own identifier within its scheme (e.g. 'CMR', 'BILL_OF_LADING', 'bulk'). Not a literal property declared in the source ontology -- each code value is represented there purely as a NamedIndividual's fragment identifier; this candidate exposes that identifier as a `code` property, mapped in context.jsonld to the standard SKOS skos:notation term (a deliberate modeling choice, not an asserted source term).
- `classificationScheme[uri]`: The specific Classifications subclass (scheme) this code value belongs to, e.g. https://ontology.tno.nl/logistics/federated/Classifications#DocumentType or .../Classifications#TransportModality. Mapped to rdf:type in context.jsonld, the same technique this repository's brick-schema candidate uses for brickClass.
- `transportMovementCode[string]`: classifications:transportMovementCode. The code of the transport movement code. Declared with domain TransportMovementType in the source ontology -- applicable only when classificationScheme is TransportMovementType.
- `transportMovementID[string]`: classifications:transportMovementID. The ID of the transport movement type. Declared with domain TransportMovementType in the source ontology -- applicable only when classificationScheme is TransportMovementType.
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
Classifications:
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
      - Classifications
      description: NGSI-LD Entity type. It must be equal to 'Classifications'. Name preserved verbatim from the base ontology's own root class (rdfs:label 'Classifications', plural).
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
    name:
      type: string
      description: Human-readable label (rdfs:label in the source, where declared -- not every individual has one).
      x-ngsi:
        type: Property
        model: https://schema.org/name
    description:
      type: string
      description: rdfs:comment in the source, where declared.
      x-ngsi:
        type: Property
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
    code:
      type: string
      description: The code value's own identifier within its scheme (e.g. 'CMR', 'BILL_OF_LADING', 'bulk'). Not a literal property declared in the source ontology -- each code value is represented there purely as a NamedIndividual's fragment identifier; this candidate exposes that identifier as a `code` property, mapped in context.jsonld to the standard SKOS skos:notation term (a deliberate modeling choice, not an asserted source term).
      x-ngsi:
        type: Property
    classificationScheme:
      type: string
      format: uri
      description: The specific Classifications subclass (scheme) this code value belongs to, e.g. https://ontology.tno.nl/logistics/federated/Classifications#DocumentType or .../Classifications#TransportModality. Mapped to rdf:type in context.jsonld, the same technique this repository's brick-schema candidate uses for brickClass.
      x-ngsi:
        type: Relationship
    transportMovementCode:
      type: string
      description: classifications:transportMovementCode. The code of the transport movement code. Declared with domain TransportMovementType in the source ontology -- applicable only when classificationScheme is TransportMovementType.
      x-ngsi:
        type: Property
    transportMovementID:
      type: string
      description: classifications:transportMovementID. The ID of the transport movement type. Declared with domain TransportMovementType in the source ontology -- applicable only when classificationScheme is TransportMovementType.
      x-ngsi:
        type: Property
  type: object
  description: A single code value within one of the FEDeRATED Classifications ontology's controlled vocabularies -- document types, cargo/container/package/equipment types, dangerous goods and nature-of-cargo codes, transport modality and movement types, seal condition codes, TEN-T core network corridor names, etc. (classifications:Classifications and its ~14 subclasses). Modeled generically -- see the classificationScheme property -- rather than as one entity type per subclass, since the source ontology is a codelist/taxonomy, not a set of independently-structured entity types.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,Classifications
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-classifications/models/Classifications/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-classifications
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Classifications NGSI-v2 key-values Example

Here is an example of a Classifications in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Classifications:CMR",
  "type": "Classifications",
  "name": "CMR",
  "description": "International road consignment note (Convention relative au contrat de transport international de Marchandises par Route).",
  "code": "CMR",
  "classificationScheme": "https://ontology.tno.nl/logistics/federated/Classifications#DocumentType"
}
```

</details>

#### Classifications NGSI-v2 normalized Example

Here is an example of a Classifications in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Classifications:CMR",
  "type": "Classifications",
  "name": {
    "type": "Text",
    "value": "CMR"
  },
  "description": {
    "type": "Text",
    "value": "International road consignment note (Convention relative au contrat de transport international de Marchandises par Route)."
  },
  "code": {
    "type": "Text",
    "value": "CMR"
  },
  "classificationScheme": {
    "type": "URL",
    "value": "https://ontology.tno.nl/logistics/federated/Classifications#DocumentType"
  }
}
```

</details>

#### Classifications NGSI-LD key-values Example

Here is an example of a Classifications in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Classifications:CMR",
  "type": "Classifications",
  "name": "CMR",
  "description": "International road consignment note (Convention relative au contrat de transport international de Marchandises par Route).",
  "code": "CMR",
  "classificationScheme": "https://ontology.tno.nl/logistics/federated/Classifications#DocumentType",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-classifications/models/Classifications/context.jsonld"
  ]
}
```

</details>

#### Classifications NGSI-LD normalized Example

Here is an example of a Classifications in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Classifications:CMR",
  "type": "Classifications",
  "name": {
    "type": "Property",
    "value": "CMR"
  },
  "description": {
    "type": "Property",
    "value": "International road consignment note (Convention relative au contrat de transport international de Marchandises par Route)."
  },
  "code": {
    "type": "Property",
    "value": "CMR"
  },
  "classificationScheme": {
    "type": "Relationship",
    "object": "https://ontology.tno.nl/logistics/federated/Classifications#DocumentType"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-classifications/models/Classifications/context.jsonld"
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
