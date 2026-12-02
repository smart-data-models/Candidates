<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AnalyticalMethod
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An analysis method is a plan specification that specifies an analysis. [Allotrope] (AFO REC/2026/09 class 'analytical method', http://purl.allotrope.org/ontologies/result#AFR_0000895. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AnalyticalMethod'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `analyticalMethodIdentifier[string]`: AFO class 'analytical method identifier': An analytical method identifier is an identifier that identifies the analytical method used in a measurement. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001978](http://purl.allotrope.org/ontologies/result#AFR_0001978)
- `methodName[string]`: AFO class 'method name': A method name is a name that denotes a plan specification (method). [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001606](http://purl.allotrope.org/ontologies/result#AFR_0001606)
- `methodVersion[string]`: AFO class 'method version': A method version is a version number that identifies a method. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0002837](http://purl.allotrope.org/ontologies/result#AFR_0002837)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `analyticalMethodIdentifier`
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
AnalyticalMethod:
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
      - AnalyticalMethod
      description: NGSI-LD Entity type. It must be equal to 'AnalyticalMethod'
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
    analyticalMethodIdentifier:
      type: string
      description: 'AFO class ''analytical method identifier'': An analytical method identifier is an identifier that identifies the analytical method used in a measurement. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001978
    methodName:
      type: string
      description: 'AFO class ''method name'': A method name is a name that denotes a plan specification (method). [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001606
    methodVersion:
      type: string
      description: 'AFO class ''method version'': A method version is a version number that identifies a method. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0002837
  type: object
  description: An analysis method is a plan specification that specifies an analysis. [Allotrope] (AFO REC/2026/09 class 'analytical method', http://purl.allotrope.org/ontologies/result#AFR_0000895. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)
  required:
  - id
  - type
  - analyticalMethodIdentifier
  x-version: 0.0.1
  x-model-tags: AFO,Allotrope,Laboratory,Method,AnalyticalMethod
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/AnalyticalMethod/schema.json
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

#### AnalyticalMethod NGSI-v2 key-values Example

Here is an example of a AnalyticalMethod in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003",
  "type": "AnalyticalMethod",
  "name": "Acetaminophen assay by reversed-phase HPLC with UV detection",
  "description": "C18 column, water/methanol mobile phase, isocratic, 1.0 mL/min, 30 degC, UV detection at 243 nm, external standard.",
  "analyticalMethodIdentifier": "AM-HPLC-APAP-003",
  "methodName": "Acetaminophen assay, RP-HPLC-UV",
  "methodVersion": "3.0",
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
}
```

</details>

#### AnalyticalMethod NGSI-v2 normalized Example

Here is an example of a AnalyticalMethod in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003",
  "type": "AnalyticalMethod",
  "name": {
    "type": "Text",
    "value": "Acetaminophen assay by reversed-phase HPLC with UV detection"
  },
  "description": {
    "type": "Text",
    "value": "C18 column, water/methanol mobile phase, isocratic, 1.0 mL/min, 30 degC, UV detection at 243 nm, external standard."
  },
  "analyticalMethodIdentifier": {
    "type": "Text",
    "value": "AM-HPLC-APAP-003"
  },
  "methodName": {
    "type": "Text",
    "value": "Acetaminophen assay, RP-HPLC-UV"
  },
  "methodVersion": {
    "type": "Text",
    "value": "3.0"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  }
}
```

</details>

#### AnalyticalMethod NGSI-LD key-values Example

Here is an example of a AnalyticalMethod in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003",
  "type": "AnalyticalMethod",
  "name": "Acetaminophen assay by reversed-phase HPLC with UV detection",
  "description": "C18 column, water/methanol mobile phase, isocratic, 1.0 mL/min, 30 degC, UV detection at 243 nm, external standard.",
  "analyticalMethodIdentifier": "AM-HPLC-APAP-003",
  "methodName": "Acetaminophen assay, RP-HPLC-UV",
  "methodVersion": "3.0",
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/AnalyticalMethod/context.jsonld"
  ]
}
```

</details>

#### AnalyticalMethod NGSI-LD normalized Example

Here is an example of a AnalyticalMethod in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003",
  "type": "AnalyticalMethod",
  "name": {
    "type": "Property",
    "value": "Acetaminophen assay by reversed-phase HPLC with UV detection"
  },
  "description": {
    "type": "Property",
    "value": "C18 column, water/methanol mobile phase, isocratic, 1.0 mL/min, 30 degC, UV detection at 243 nm, external standard."
  },
  "analyticalMethodIdentifier": {
    "type": "Property",
    "value": "AM-HPLC-APAP-003"
  },
  "methodName": {
    "type": "Property",
    "value": "Acetaminophen assay, RP-HPLC-UV"
  },
  "methodVersion": {
    "type": "Property",
    "value": "3.0"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/AnalyticalMethod/context.jsonld"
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
