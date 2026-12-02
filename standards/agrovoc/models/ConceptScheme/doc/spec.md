<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ConceptScheme
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A set of concepts, optionally including statements about semantic relationships between them (skos:ConceptScheme). Here, the AGROVOC thesaurus itself and its top concepts. Attributes are the properties actually used on AGROVOC concept schemes in release 2026-11-05 (counted on the AGROVOC SPARQL endpoint), named exactly as in SKOS, SKOS-XL, DCMI and the Agrontology.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ConceptScheme:&lt;AGROVOC local id&gt; (e.g. c_8373, xl_en_1299522993458, agrovoc).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ConceptScheme'
- `dateCreated[date-time]`: Entity creation timestamp (NGSI-LD system attribute; the source's own dct:created is 'created'). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification (NGSI-LD system attribute; the source's own dct:modified is 'modified'). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `sameAs[uri]`: Not an AGROVOC statement (Smart Data Models addition): the canonical AGROVOC IRI of this resource (http://aims.fao.org/aos/agrovoc/&lt;local id&gt;), which the NGSI-LD entity id is derived from. Model: [http://www.w3.org/2002/07/owl#sameAs](http://www.w3.org/2002/07/owl#sameAs)
- `hasTopConcept[array]`: Relates a concept scheme to a concept that is topmost in the broader/narrower hierarchy of that scheme. Used 25 times on 1 AGROVOC concept schemes (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://www.w3.org/2004/02/skos/core#hasTopConcept](http://www.w3.org/2004/02/skos/core#hasTopConcept)
- `modified[string]`: Date on which the resource was last changed (xsd:dateTime as published; some values have no timezone). Used 1 times on 1 AGROVOC concept schemes (release 2026-11-05). Model: [http://purl.org/dc/terms/modified](http://purl.org/dc/terms/modified)
- `prefLabel[object]`: The preferred lexical label for a resource, in a given language. Used 1 times on 1 AGROVOC concept schemes (release 2026-11-05). Language map: one string per BCP 47 language tag (can be exchanged as an NGSI-LD LanguageProperty). Model: [http://www.w3.org/2004/02/skos/core#prefLabel](http://www.w3.org/2004/02/skos/core#prefLabel)
- `skosxl:prefLabel[array]`: The preferred label of the concept, as a reified skosxl:Label resource (one per language). Used 1 times on 1 AGROVOC concept schemes (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://www.w3.org/2008/05/skos-xl#prefLabel](http://www.w3.org/2008/05/skos-xl#prefLabel)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `prefLabel`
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
ConceptScheme:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ConceptScheme:<AGROVOC local id> (e.g. c_8373, xl_en_1299522993458, agrovoc).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ConceptScheme
      description: NGSI-LD Entity type. It must be equal to 'ConceptScheme'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp (NGSI-LD system attribute; the source's own dct:created is 'created').
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification (NGSI-LD system attribute; the source's own dct:modified is 'modified').
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    source:
      type: string
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    sameAs:
      type: string
      format: uri
      description: 'Not an AGROVOC statement (Smart Data Models addition): the canonical AGROVOC IRI of this resource (http://aims.fao.org/aos/agrovoc/<local id>), which the NGSI-LD entity id is derived from.'
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2002/07/owl#sameAs
    hasTopConcept:
      type: array
      items:
        type: string
        format: uri
      description: Relates a concept scheme to a concept that is topmost in the broader/narrower hierarchy of that scheme. Used 25 times on 1 AGROVOC concept schemes (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#hasTopConcept
    modified:
      type: string
      pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
      description: Date on which the resource was last changed (xsd:dateTime as published; some values have no timezone). Used 1 times on 1 AGROVOC concept schemes (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://purl.org/dc/terms/modified
    prefLabel:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: string
      description: 'The preferred lexical label for a resource, in a given language. Used 1 times on 1 AGROVOC concept schemes (release 2026-11-05). Language map: one string per BCP 47 language tag (can be exchanged as an NGSI-LD LanguageProperty).'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#prefLabel
    skosxl:prefLabel:
      type: array
      items:
        type: string
        format: uri
      description: The preferred label of the concept, as a reified skosxl:Label resource (one per language). Used 1 times on 1 AGROVOC concept schemes (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2008/05/skos-xl#prefLabel
  type: object
  description: A set of concepts, optionally including statements about semantic relationships between them (skos:ConceptScheme). Here, the AGROVOC thesaurus itself and its top concepts. Attributes are the properties actually used on AGROVOC concept schemes in release 2026-11-05 (counted on the AGROVOC SPARQL endpoint), named exactly as in SKOS, SKOS-XL, DCMI and the Agrontology.
  required:
  - id
  - type
  - prefLabel
  x-version: 0.0.1
  x-model-tags: AGROVOC,FAO,SKOS,SKOS-XL,Agrontology,Thesaurus,Agrifood
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/ConceptScheme/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ConceptScheme NGSI-v2 key-values Example

Here is an example of a ConceptScheme in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConceptScheme:agrovoc",
  "type": "ConceptScheme",
  "hasTopConcept": [
    "urn:ngsi-ld:Concept:c_13586",
    "urn:ngsi-ld:Concept:c_330493",
    "urn:ngsi-ld:Concept:c_330704",
    "urn:ngsi-ld:Concept:c_330705",
    "urn:ngsi-ld:Concept:c_330829",
    "urn:ngsi-ld:Concept:c_330834",
    "urn:ngsi-ld:Concept:c_330892",
    "urn:ngsi-ld:Concept:c_330919",
    "urn:ngsi-ld:Concept:c_330979",
    "urn:ngsi-ld:Concept:c_330985",
    "urn:ngsi-ld:Concept:c_330988",
    "urn:ngsi-ld:Concept:c_330991",
    "urn:ngsi-ld:Concept:c_330995",
    "urn:ngsi-ld:Concept:c_330998",
    "urn:ngsi-ld:Concept:c_331000",
    "urn:ngsi-ld:Concept:c_331061",
    "urn:ngsi-ld:Concept:c_331093",
    "urn:ngsi-ld:Concept:c_4788",
    "urn:ngsi-ld:Concept:c_49874",
    "urn:ngsi-ld:Concept:c_49904",
    "urn:ngsi-ld:Concept:c_50227",
    "urn:ngsi-ld:Concept:c_6211",
    "urn:ngsi-ld:Concept:c_7644",
    "urn:ngsi-ld:Concept:c_7778",
    "urn:ngsi-ld:Concept:c_9001017"
  ],
  "modified": "2026-11-05T07:11:40Z",
  "prefLabel": {
    "en": "AGROVOC"
  },
  "skosxl:prefLabel": [
    "urn:ngsi-ld:Label:xl_en_4237c5f5"
  ],
  "sameAs": "http://aims.fao.org/aos/agrovoc",
  "source": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)",
  "dataProvider": "FAO AGROVOC"
}
```

</details>

#### ConceptScheme NGSI-v2 normalized Example

Here is an example of a ConceptScheme in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConceptScheme:agrovoc",
  "type": "ConceptScheme",
  "hasTopConcept": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Concept:c_13586",
      "urn:ngsi-ld:Concept:c_330493",
      "urn:ngsi-ld:Concept:c_330704",
      "urn:ngsi-ld:Concept:c_330705",
      "urn:ngsi-ld:Concept:c_330829",
      "urn:ngsi-ld:Concept:c_330834",
      "urn:ngsi-ld:Concept:c_330892",
      "urn:ngsi-ld:Concept:c_330919",
      "urn:ngsi-ld:Concept:c_330979",
      "urn:ngsi-ld:Concept:c_330985",
      "urn:ngsi-ld:Concept:c_330988",
      "urn:ngsi-ld:Concept:c_330991",
      "urn:ngsi-ld:Concept:c_330995",
      "urn:ngsi-ld:Concept:c_330998",
      "urn:ngsi-ld:Concept:c_331000",
      "urn:ngsi-ld:Concept:c_331061",
      "urn:ngsi-ld:Concept:c_331093",
      "urn:ngsi-ld:Concept:c_4788",
      "urn:ngsi-ld:Concept:c_49874",
      "urn:ngsi-ld:Concept:c_49904",
      "urn:ngsi-ld:Concept:c_50227",
      "urn:ngsi-ld:Concept:c_6211",
      "urn:ngsi-ld:Concept:c_7644",
      "urn:ngsi-ld:Concept:c_7778",
      "urn:ngsi-ld:Concept:c_9001017"
    ]
  },
  "modified": {
    "type": "Text",
    "value": "2026-11-05T07:11:40Z"
  },
  "prefLabel": {
    "type": "StructuredValue",
    "value": {
      "en": "AGROVOC"
    }
  },
  "skosxl:prefLabel": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Label:xl_en_4237c5f5"
    ]
  },
  "sameAs": {
    "type": "URL",
    "value": "http://aims.fao.org/aos/agrovoc"
  },
  "source": {
    "type": "Text",
    "value": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "FAO AGROVOC"
  }
}
```

</details>

#### ConceptScheme NGSI-LD key-values Example

Here is an example of a ConceptScheme in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConceptScheme:agrovoc",
  "type": "ConceptScheme",
  "hasTopConcept": [
    "urn:ngsi-ld:Concept:c_13586",
    "urn:ngsi-ld:Concept:c_330493",
    "urn:ngsi-ld:Concept:c_330704",
    "urn:ngsi-ld:Concept:c_330705",
    "urn:ngsi-ld:Concept:c_330829",
    "urn:ngsi-ld:Concept:c_330834",
    "urn:ngsi-ld:Concept:c_330892",
    "urn:ngsi-ld:Concept:c_330919",
    "urn:ngsi-ld:Concept:c_330979",
    "urn:ngsi-ld:Concept:c_330985",
    "urn:ngsi-ld:Concept:c_330988",
    "urn:ngsi-ld:Concept:c_330991",
    "urn:ngsi-ld:Concept:c_330995",
    "urn:ngsi-ld:Concept:c_330998",
    "urn:ngsi-ld:Concept:c_331000",
    "urn:ngsi-ld:Concept:c_331061",
    "urn:ngsi-ld:Concept:c_331093",
    "urn:ngsi-ld:Concept:c_4788",
    "urn:ngsi-ld:Concept:c_49874",
    "urn:ngsi-ld:Concept:c_49904",
    "urn:ngsi-ld:Concept:c_50227",
    "urn:ngsi-ld:Concept:c_6211",
    "urn:ngsi-ld:Concept:c_7644",
    "urn:ngsi-ld:Concept:c_7778",
    "urn:ngsi-ld:Concept:c_9001017"
  ],
  "modified": "2026-11-05T07:11:40Z",
  "prefLabel": {
    "en": "AGROVOC"
  },
  "skosxl:prefLabel": [
    "urn:ngsi-ld:Label:xl_en_4237c5f5"
  ],
  "sameAs": "http://aims.fao.org/aos/agrovoc",
  "source": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)",
  "dataProvider": "FAO AGROVOC",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/ConceptScheme/context.jsonld"
  ]
}
```

</details>

#### ConceptScheme NGSI-LD normalized Example

Here is an example of a ConceptScheme in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ConceptScheme:agrovoc",
  "type": "ConceptScheme",
  "hasTopConcept": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Concept:c_13586",
      "urn:ngsi-ld:Concept:c_330493",
      "urn:ngsi-ld:Concept:c_330704",
      "urn:ngsi-ld:Concept:c_330705",
      "urn:ngsi-ld:Concept:c_330829",
      "urn:ngsi-ld:Concept:c_330834",
      "urn:ngsi-ld:Concept:c_330892",
      "urn:ngsi-ld:Concept:c_330919",
      "urn:ngsi-ld:Concept:c_330979",
      "urn:ngsi-ld:Concept:c_330985",
      "urn:ngsi-ld:Concept:c_330988",
      "urn:ngsi-ld:Concept:c_330991",
      "urn:ngsi-ld:Concept:c_330995",
      "urn:ngsi-ld:Concept:c_330998",
      "urn:ngsi-ld:Concept:c_331000",
      "urn:ngsi-ld:Concept:c_331061",
      "urn:ngsi-ld:Concept:c_331093",
      "urn:ngsi-ld:Concept:c_4788",
      "urn:ngsi-ld:Concept:c_49874",
      "urn:ngsi-ld:Concept:c_49904",
      "urn:ngsi-ld:Concept:c_50227",
      "urn:ngsi-ld:Concept:c_6211",
      "urn:ngsi-ld:Concept:c_7644",
      "urn:ngsi-ld:Concept:c_7778",
      "urn:ngsi-ld:Concept:c_9001017"
    ]
  },
  "modified": {
    "type": "Property",
    "value": "2026-11-05T07:11:40Z"
  },
  "prefLabel": {
    "type": "Property",
    "value": {
      "en": "AGROVOC"
    }
  },
  "skosxl:prefLabel": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Label:xl_en_4237c5f5"
    ]
  },
  "sameAs": {
    "type": "Relationship",
    "object": "http://aims.fao.org/aos/agrovoc"
  },
  "source": {
    "type": "Property",
    "value": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "FAO AGROVOC"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/ConceptScheme/context.jsonld"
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
