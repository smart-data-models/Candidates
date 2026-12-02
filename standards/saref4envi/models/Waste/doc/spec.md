<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Waste
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/Waste. Substances or objects which are discarded, are intended to be discarded or are required to be discarded in accordance with national laws. Waste is a potential resource or commodity that could be turned into a useful product, recycled or recovered (source: ISO 24161:2022). See also envo:00002264. Subclass of s4envi:Resource (ETSI TS 103 410-2 clause 6.2.1.1.12); location is inherited from the Resource model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Waste'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isProducedBy[array]`: Waste is produced by a waste producer. (ontology restriction: minimum 1). Links to WasteProducer entities. Model: [https://saref.etsi.org/saref4envi/isProducedBy](https://saref.etsi.org/saref4envi/isProducedBy)
- `isDepositedIn[uri]`: Waste is deposited in one container. (ontology restriction: exactly 1). Links to a Container entity. Model: [https://saref.etsi.org/saref4envi/isDepositedIn](https://saref.etsi.org/saref4envi/isDepositedIn)
- `isDepositedAt[uri]`: Waste is deposited at a waste processing site. (ontology restriction: exactly 1). Links to a WasteProcessingSite entity. Model: [https://saref.etsi.org/saref4envi/isDepositedAt](https://saref.etsi.org/saref4envi/isDepositedAt)
- `becomes[uri]`: Waste becomes either a secondary raw resource, or final waste. Links to a SecondaryRawResource or FinalWaste entity. Model: [https://saref.etsi.org/saref4envi/becomes](https://saref.etsi.org/saref4envi/becomes)
- `isProcessedBy[array]`: Waste is processed by at least one waste processing device. (ontology restriction: minimum 1). Links to WasteProcessingDevice entities. Model: [https://saref.etsi.org/saref4envi/isProcessedBy](https://saref.etsi.org/saref4envi/isProcessedBy)
- `isCollectedDuring[uri]`: Waste is collected during a journey. (ontology restriction: maximum 1). Links to a Journey entity. Model: [https://saref.etsi.org/saref4envi/isCollectedDuring](https://saref.etsi.org/saref4envi/isCollectedDuring)
- `processingBeginsOn[date]`: Waste begins being processed on a given date. Model: [https://saref.etsi.org/saref4envi/processingBeginsOn](https://saref.etsi.org/saref4envi/processingBeginsOn)
- `processingEndsOn[date]`: Waste ends being processed on a given date. Model: [https://saref.etsi.org/saref4envi/processingEndsOn](https://saref.etsi.org/saref4envi/processingEndsOn)
- `hasCollectionDate[date]`: Waste has one collection date, the date on which it was initially collected. (ontology restriction: maximum 1). Model: [https://saref.etsi.org/saref4envi/hasCollectionDate](https://saref.etsi.org/saref4envi/hasCollectionDate)
- `wasteKind[string]`: Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is s4envi:WasteKind -- not modelled as its own entity. Known individuals (non-exhaustive): 'BiodegradableWaste', 'FoodWaste', 'GardenParkWaste', 'ConstructionWaste', 'ConcreteConstructionWaste', 'WoodConstructionWaste', 'WoodWaste', 'GlassWaste', 'HouseholdWaste', 'PaperCardboardWaste', 'PlasticWaste', 'TextileWaste'.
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
Waste:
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
      - Waste
      description: NGSI-LD Entity type. It must be equal to 'Waste'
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
    isProducedBy:
      type: array
      items:
        type: string
        format: uri
      description: 'Waste is produced by a waste producer. (ontology restriction: minimum 1). Links to WasteProducer entities.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isProducedBy
    isDepositedIn:
      type: string
      format: uri
      description: 'Waste is deposited in one container. (ontology restriction: exactly 1). Links to a Container entity.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isDepositedIn
    isDepositedAt:
      type: string
      format: uri
      description: 'Waste is deposited at a waste processing site. (ontology restriction: exactly 1). Links to a WasteProcessingSite entity.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isDepositedAt
    becomes:
      type: string
      format: uri
      description: Waste becomes either a secondary raw resource, or final waste. Links to a SecondaryRawResource or FinalWaste entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/becomes
    isProcessedBy:
      type: array
      items:
        type: string
        format: uri
      description: 'Waste is processed by at least one waste processing device. (ontology restriction: minimum 1). Links to WasteProcessingDevice entities.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isProcessedBy
    isCollectedDuring:
      type: string
      format: uri
      description: 'Waste is collected during a journey. (ontology restriction: maximum 1). Links to a Journey entity.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/isCollectedDuring
    processingBeginsOn:
      type: string
      format: date
      description: Waste begins being processed on a given date.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/processingBeginsOn
    processingEndsOn:
      type: string
      format: date
      description: Waste ends being processed on a given date.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/processingEndsOn
    hasCollectionDate:
      type: string
      format: date
      description: 'Waste has one collection date, the date on which it was initially collected. (ontology restriction: maximum 1).'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/hasCollectionDate
    wasteKind:
      type: string
      description: 'Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is s4envi:WasteKind -- not modelled as its own entity. Known individuals (non-exhaustive): ''BiodegradableWaste'', ''FoodWaste'', ''GardenParkWaste'', ''ConstructionWaste'', ''ConcreteConstructionWaste'', ''WoodConstructionWaste'', ''WoodWaste'', ''GlassWaste'', ''HouseholdWaste'', ''PaperCardboardWaste'', ''PlasticWaste'', ''TextileWaste''.'
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4envi/Waste. Substances or objects which are discarded, are intended to be discarded or are required to be discarded in accordance with national laws. Waste is a potential resource or commodity that could be turned into a useful product, recycled or recovered (source: ISO 24161:2022). See also envo:00002264. Subclass of s4envi:Resource (ETSI TS 103 410-2 clause 6.2.1.1.12); location is inherited from the Resource model and not repeated here.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Waste/schema.json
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

#### Waste NGSI-v2 key-values Example

Here is an example of a Waste in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Waste:barcelona-eixample-waste-20260920-0042",
  "type": "Waste",
  "dateCreated": "2026-09-20T06:30:00Z",
  "dateModified": "2026-09-22T14:00:00Z",
  "source": "https://example.org/waste-management/waste/20260920-0042",
  "dataProvider": "AjuntamentDeBarcelona",
  "isProducedBy": [
    "urn:ngsi-ld:WasteProducer:bcn-eixample-household-00042"
  ],
  "isDepositedIn": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "isDepositedAt": "urn:ngsi-ld:WasteProcessingSite:bcn-south-plant-01",
  "becomes": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920",
  "isProcessedBy": [
    "urn:ngsi-ld:WasteProcessingDevice:composter-bcn-south-03"
  ],
  "isCollectedDuring": "urn:ngsi-ld:Journey:eixample-round-20260920-am",
  "processingBeginsOn": "2026-09-21",
  "processingEndsOn": "2026-09-25",
  "hasCollectionDate": "2026-09-20",
  "wasteKind": "PaperCardboardWaste"
}
```

</details>

#### Waste NGSI-v2 normalized Example

Here is an example of a Waste in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Waste:barcelona-eixample-waste-20260920-0042",
  "type": "Waste",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-20T06:30:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-22T14:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/waste/20260920-0042"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "isProducedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:WasteProducer:bcn-eixample-household-00042"
    ]
  },
  "isDepositedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Container:barcelona-eixample-0042"
  },
  "isDepositedAt": {
    "type": "URL",
    "value": "urn:ngsi-ld:WasteProcessingSite:bcn-south-plant-01"
  },
  "becomes": {
    "type": "URL",
    "value": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920"
  },
  "isProcessedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:WasteProcessingDevice:composter-bcn-south-03"
    ]
  },
  "isCollectedDuring": {
    "type": "URL",
    "value": "urn:ngsi-ld:Journey:eixample-round-20260920-am"
  },
  "processingBeginsOn": {
    "type": "DateTime",
    "value": "2026-09-21"
  },
  "processingEndsOn": {
    "type": "DateTime",
    "value": "2026-09-25"
  },
  "hasCollectionDate": {
    "type": "DateTime",
    "value": "2026-09-20"
  },
  "wasteKind": {
    "type": "Text",
    "value": "PaperCardboardWaste"
  }
}
```

</details>

#### Waste NGSI-LD key-values Example

Here is an example of a Waste in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Waste:barcelona-eixample-waste-20260920-0042",
  "type": "Waste",
  "dateCreated": "2026-09-20T06:30:00Z",
  "dateModified": "2026-09-22T14:00:00Z",
  "source": "https://example.org/waste-management/waste/20260920-0042",
  "dataProvider": "AjuntamentDeBarcelona",
  "isProducedBy": [
    "urn:ngsi-ld:WasteProducer:bcn-eixample-household-00042"
  ],
  "isDepositedIn": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "isDepositedAt": "urn:ngsi-ld:WasteProcessingSite:bcn-south-plant-01",
  "becomes": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920",
  "isProcessedBy": [
    "urn:ngsi-ld:WasteProcessingDevice:composter-bcn-south-03"
  ],
  "isCollectedDuring": "urn:ngsi-ld:Journey:eixample-round-20260920-am",
  "processingBeginsOn": "2026-09-21",
  "processingEndsOn": "2026-09-25",
  "hasCollectionDate": "2026-09-20",
  "wasteKind": "PaperCardboardWaste",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Waste/context.jsonld"
  ]
}
```

</details>

#### Waste NGSI-LD normalized Example

Here is an example of a Waste in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Waste:barcelona-eixample-waste-20260920-0042",
  "type": "Waste",
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-20T06:30:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-22T14:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/waste/20260920-0042"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "isProducedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:WasteProducer:bcn-eixample-household-00042"
    ]
  },
  "isDepositedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Container:barcelona-eixample-0042"
  },
  "isDepositedAt": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:WasteProcessingSite:bcn-south-plant-01"
  },
  "becomes": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-0920"
  },
  "isProcessedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:WasteProcessingDevice:composter-bcn-south-03"
    ]
  },
  "isCollectedDuring": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Journey:eixample-round-20260920-am"
  },
  "processingBeginsOn": {
    "type": "Property",
    "value": "2026-09-21"
  },
  "processingEndsOn": {
    "type": "Property",
    "value": "2026-09-25"
  },
  "hasCollectionDate": {
    "type": "Property",
    "value": "2026-09-20"
  },
  "wasteKind": {
    "type": "Property",
    "value": "PaperCardboardWaste"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Waste/context.jsonld"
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
