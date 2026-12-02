<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ManufacturingProcess
============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A planned process that is driven by the primary intent to transform objects A manufacturing process is always a transformative process. (PMD Core Ontology 3.1.2 class 'manufacturing process', https://w3id.org/pmd/co/PMD_0000833. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ManufacturingProcess'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `pmdClass[array]`: Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 68 non-deprecated classes of the 'manufacturing process' branch (pmd:PMD_0000833, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both 'steel' and 'structural material').
- `hasSpecifiedInput[array]`: PMDco 'has specified input': The inverse property of is specified input of Points to the Material or Object entities that enter the process (primary inputs). Model: [http://purl.obolibrary.org/obo/OBI_0000293](http://purl.obolibrary.org/obo/OBI_0000293)
- `hasSpecifiedOutput[array]`: PMDco 'has specified output': The inverse property of is specified output of Points to the Material or Object entities that the process produces (primary outputs). Model: [http://purl.obolibrary.org/obo/OBI_0000299](http://purl.obolibrary.org/obo/OBI_0000299)
- `hasParticipant[array]`: PMDco 'has participant': a relation between a process and a continuant, in which the continuant is somehow involved in the process Points to Device entities (and agents such as Organization entities) that take part in the process. Model: [http://purl.obolibrary.org/obo/RO_0000057](http://purl.obolibrary.org/obo/RO_0000057)
- `hasProcessAttribute[array]`: PMDco 'has process attribute': A relation between a process and a process attribute that depends on it. Flattened: each item gives the process attribute class (e.g. heating rate, deformation speed), the number and the unit. Model: [https://w3id.org/pmd/co/PMD_0000009](https://w3id.org/pmd/co/PMD_0000009)
- `hasFirstInstant[string]`: PMDco/BFO 'has first instant': the first instant of the temporal interval that the process occupies. Flattened from the PMDco 'temporal region' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known. Model: [http://purl.obolibrary.org/obo/BFO_0000222](http://purl.obolibrary.org/obo/BFO_0000222)
- `hasLastInstant[string]`: PMDco/BFO 'has last instant': the last instant of the temporal interval that the process occupies. Flattened from the PMDco 'temporal region' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known. Model: [http://purl.obolibrary.org/obo/BFO_0000224](http://purl.obolibrary.org/obo/BFO_0000224)
- `precededBy[array]`: PMDco 'preceded by': x is preceded by y if and only if the time point at which y ends is before or equivalent to the time point at which x starts. Formally: x preceded by y iff ω(y) &lt;= α(x), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come before this one in a process chain. Model: [http://purl.obolibrary.org/obo/BFO_0000062](http://purl.obolibrary.org/obo/BFO_0000062)
- `precedes[array]`: PMDco 'precedes': x precedes y if and only if the time point at which x ends is before or equivalent to the time point at which y starts. Formally: x precedes y iff ω(x) &lt;= α(y), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come after this one in a process chain. Model: [http://purl.obolibrary.org/obo/BFO_0000063](http://purl.obolibrary.org/obo/BFO_0000063)
- `isSubjectOf[array]`: PMDco 'is subject of': Inverse of 'is about'. Flattened: in PMDco the process is subject of (and realizes a plan that concretizes) a directive information entity such as a test standard or a plan specification; here each item is the title or designation of that document (e.g. DIN EN ISO 6892-1). Model: [https://w3id.org/pmd/co/PMD_0000004](https://w3id.org/pmd/co/PMD_0000004)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `pmdClass`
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
ManufacturingProcess:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ManufacturingProcess
      description: NGSI-LD Entity type. It must be equal to 'ManufacturingProcess'
      x-ngsi:
        type: Property
    name:
      type: string
      description: The name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    description:
      type: string
      description: A description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    pmdClass:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - assembling process
        - blow molding
        - burning
        - calendering
        - changing properties of material
        - cleaning
        - coating
        - coating by soldering
        - coating by welding
        - coating from the gaseous or vapour state
        - coating from the granular or powdery state
        - coating from the ionized state
        - coating from the liquid state
        - coating from the plastic state
        - coating from the pulpy or pasty state
        - compounding
        - compression molding
        - conditioning process
        - curing
        - curing (polymers)
        - disassembling
        - dividing
        - drawing forming
        - extrusion
        - filling
        - forming
        - forming by bending
        - forming under compressive and tensile conditions
        - forming under compressive conditions
        - forming under shearing conditions
        - forming under tensile conditions
        - glueing
        - hardening
        - hardening by forming
        - heat treatment
        - injection molding
        - injection-compression molding
        - ion-exchange hardening
        - irradiating
        - joining
        - joining by primary shaping
        - joining by shaping
        - joining by soldering
        - joining by welding
        - machining geometrically defined
        - machining geometrically undefined
        - magnetizing
        - manufacturing process
        - mixing
        - modelling
        - photochemical process
        - pressing on - in
        - primary shaping
        - primary shaping by additive manufacturing
        - primary shaping by welding
        - primary shaping from the chip or fiber state
        - primary shaping from the gaseous or vapor state
        - primary shaping from the granular or powdered state
        - primary shaping from the ionized state
        - primary shaping from the liquid state
        - primary shaping from the plastic state
        - primary shaping from the pulpy or pasty state
        - removing
        - separating
        - sintering
        - smelting
        - textile joining
        - thermomechanical treatment
      description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 68 non-deprecated classes of the ''manufacturing process'' branch (pmd:PMD_0000833, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both ''steel'' and ''structural material'').'
      x-ngsi:
        type: Property
    hasSpecifiedInput:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''has specified input'': The inverse property of is specified input of Points to the Material or Object entities that enter the process (primary inputs).'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000293
    hasSpecifiedOutput:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''has specified output'': The inverse property of is specified output of Points to the Material or Object entities that the process produces (primary outputs).'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000299
    hasParticipant:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''has participant'': a relation between a process and a continuant, in which the continuant is somehow involved in the process Points to Device entities (and agents such as Organization entities) that take part in the process.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/RO_0000057
    hasProcessAttribute:
      type: array
      items:
        type: object
        properties:
          processAttribute:
            type: string
            enum:
            - activation energy
            - aging temperature
            - cooling rate
            - deformation speed
            - diffusion flux
            - driving force
            - electric current
            - entropy generation rate
            - flow rate
            - flux
            - force rate
            - frequency
            - growth rate
            - half-life
            - heating rate
            - luminous intensity
            - mass flow rate
            - mechanical impulse
            - phase velocity
            - physical rate quality
            - process attribute
            - radiant energy flux
            - rate
            - speed
            - temperature profile
            - wavelength
            description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type: the English rdfs:label of the PMDco process attribute class, one of the 26 classes under ''process attribute'' (pmd:PMD_0000008).'
            x-ngsi:
              type: Property
          hasSpecifiedNumericValue:
            type: number
            description: 'PMDco ''has specified numeric value'': A relation between a value specification and a number that quantifies it. The number of the scalar value specification.'
            x-ngsi:
              type: Property
              model: http://purl.obolibrary.org/obo/OBI_0001937
          hasMeasurementUnitLabel:
            type: string
            format: uri
            description: PMDco 'has measurement unit label'. The unit IRI. PMDco does not define units itself; its patterns use QUDT (http://qudt.org/vocab/unit/...) or UO units. QUDT unit IRIs are recommended, e.g. http://qudt.org/vocab/unit/MegaPA.
            x-ngsi:
              type: Property
              model: http://purl.obolibrary.org/obo/IAO_0000039
        required:
        - processAttribute
        - hasSpecifiedNumericValue
      description: 'PMDco ''has process attribute'': A relation between a process and a process attribute that depends on it. Flattened: each item gives the process attribute class (e.g. heating rate, deformation speed), the number and the unit.'
      x-ngsi:
        type: Property
        model: https://w3id.org/pmd/co/PMD_0000009
    hasFirstInstant:
      type: string
      anyOf:
      - format: date-time
      - format: date
      description: 'PMDco/BFO ''has first instant'': the first instant of the temporal interval that the process occupies. Flattened from the PMDco ''temporal region'' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/BFO_0000222
    hasLastInstant:
      type: string
      anyOf:
      - format: date-time
      - format: date
      description: 'PMDco/BFO ''has last instant'': the last instant of the temporal interval that the process occupies. Flattened from the PMDco ''temporal region'' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/BFO_0000224
    precededBy:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''preceded by'': x is preceded by y if and only if the time point at which y ends is before or equivalent to the time point at which x starts. Formally: x preceded by y iff ω(y) <= α(x), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come before this one in a process chain.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/BFO_0000062
    precedes:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''precedes'': x precedes y if and only if the time point at which x ends is before or equivalent to the time point at which y starts. Formally: x precedes y iff ω(x) <= α(y), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come after this one in a process chain.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/BFO_0000063
    isSubjectOf:
      type: array
      items:
        type: string
      description: 'PMDco ''is subject of'': Inverse of ''is about''. Flattened: in PMDco the process is subject of (and realizes a plan that concretizes) a directive information entity such as a test standard or a plan specification; here each item is the title or designation of that document (e.g. DIN EN ISO 6892-1).'
      x-ngsi:
        type: Property
        model: https://w3id.org/pmd/co/PMD_0000004
  type: object
  description: A planned process that is driven by the primary intent to transform objects A manufacturing process is always a transformative process. (PMD Core Ontology 3.1.2 class 'manufacturing process', https://w3id.org/pmd/co/PMD_0000833. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)
  required:
  - id
  - type
  - pmdClass
  x-version: 0.0.1
  x-model-tags: PMDco,Manufacturing,DIN8580,MaterialsProcessing
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/ManufacturingProcess/schema.json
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

#### ManufacturingProcess NGSI-v2 key-values Example

Here is an example of a ManufacturingProcess in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation",
  "type": "ManufacturingProcess",
  "name": "Preparation of S355 tensile test pieces",
  "description": "Machining of flat tensile test pieces (E6x20x60) out of the S355 steel sheet, in rolling direction (Zx), transverse (Zy) and diagonal (Zd). Illustrative: process class and participants are assumed.",
  "pmdClass": [
    "machining geometrically defined"
  ],
  "hasSpecifiedInput": [
    "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1"
  ],
  "hasSpecifiedOutput": [
    "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
  ],
  "precedes": [
    "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
  ],
  "isSubjectOf": [
    "DIN EN ISO 6892-1"
  ],
  "source": "Illustrative example, partly synthetic: the BAM dataset (Zenodo 10.5281/zenodo.6778336, CC-BY-4.0) states only that the test pieces were taken from the S355 sheet in rolling direction; the process class and its participants are assumed. Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
}
```

</details>

#### ManufacturingProcess NGSI-v2 normalized Example

Here is an example of a ManufacturingProcess in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation",
  "type": "ManufacturingProcess",
  "name": {
    "type": "Text",
    "value": "Preparation of S355 tensile test pieces"
  },
  "description": {
    "type": "Text",
    "value": "Machining of flat tensile test pieces (E6x20x60) out of the S355 steel sheet, in rolling direction (Zx), transverse (Zy) and diagonal (Zd). Illustrative: process class and participants are assumed."
  },
  "pmdClass": {
    "type": "StructuredValue",
    "value": [
      "machining geometrically defined"
    ]
  },
  "hasSpecifiedInput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1"
    ]
  },
  "hasSpecifiedOutput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
    ]
  },
  "precedes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
    ]
  },
  "isSubjectOf": {
    "type": "StructuredValue",
    "value": [
      "DIN EN ISO 6892-1"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Illustrative example, partly synthetic: the BAM dataset (Zenodo 10.5281/zenodo.6778336, CC-BY-4.0) states only that the test pieces were taken from the S355 sheet in rolling direction; the process class and its participants are assumed. Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  }
}
```

</details>

#### ManufacturingProcess NGSI-LD key-values Example

Here is an example of a ManufacturingProcess in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation",
  "type": "ManufacturingProcess",
  "name": "Preparation of S355 tensile test pieces",
  "description": "Machining of flat tensile test pieces (E6x20x60) out of the S355 steel sheet, in rolling direction (Zx), transverse (Zy) and diagonal (Zd). Illustrative: process class and participants are assumed.",
  "pmdClass": [
    "machining geometrically defined"
  ],
  "hasSpecifiedInput": [
    "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1"
  ],
  "hasSpecifiedOutput": [
    "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
  ],
  "precedes": [
    "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
  ],
  "isSubjectOf": [
    "DIN EN ISO 6892-1"
  ],
  "source": "Illustrative example, partly synthetic: the BAM dataset (Zenodo 10.5281/zenodo.6778336, CC-BY-4.0) states only that the test pieces were taken from the S355 sheet in rolling direction; the process class and its participants are assumed. Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/ManufacturingProcess/context.jsonld"
  ]
}
```

</details>

#### ManufacturingProcess NGSI-LD normalized Example

Here is an example of a ManufacturingProcess in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation",
  "type": "ManufacturingProcess",
  "name": {
    "type": "Property",
    "value": "Preparation of S355 tensile test pieces"
  },
  "description": {
    "type": "Property",
    "value": "Machining of flat tensile test pieces (E6x20x60) out of the S355 steel sheet, in rolling direction (Zx), transverse (Zy) and diagonal (Zd). Illustrative: process class and participants are assumed."
  },
  "pmdClass": {
    "type": "Property",
    "value": [
      "machining geometrically defined"
    ]
  },
  "hasSpecifiedInput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1"
    ]
  },
  "hasSpecifiedOutput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
    ]
  },
  "precedes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
    ]
  },
  "isSubjectOf": {
    "type": "Property",
    "value": [
      "DIN EN ISO 6892-1"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Illustrative example, partly synthetic: the BAM dataset (Zenodo 10.5281/zenodo.6778336, CC-BY-4.0) states only that the test pieces were taken from the S355 sheet in rolling direction; the process class and its participants are assumed. Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/ManufacturingProcess/context.jsonld"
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
