<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WasteProcessingDevice
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/WasteProcessingDevice. Device that processes waste. Subclass of saref:Device (ETSI TS 103 410-2 clause 6.2.3.4); top of the pre-treatment/treatment/disposal device hierarchy (WastePreTreatmentDevice, WasteTreatmentDevice, WasteDisposalDevice and their own subclasses), whose own models document only their own additional attributes (most have none) and inherit this model's attributes, including location.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WasteProcessingDevice'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the waste processing device, expressed as a GeoJSON Point.
  - `type[string]`
  - `coordinates[array]`
- `directlyConsumes[array]`: A waste processing device directly consumes one or more primary or secondary raw resources. Links to PrimaryRawResource or SecondaryRawResource entities (open target type). Model: [https://saref.etsi.org/saref4envi/directlyConsumes](https://saref.etsi.org/saref4envi/directlyConsumes)
- `indirectlyConsumes[array]`: A waste processing device indirectly consumes one or more primary or secondary raw resources. Links to PrimaryRawResource or SecondaryRawResource entities. Model: [https://saref.etsi.org/saref4envi/indirectlyConsumes](https://saref.etsi.org/saref4envi/indirectlyConsumes)
- `directlyEmits[array]`: A waste processing device directly emits one or more emissions. Links to Emission entities. Model: [https://saref.etsi.org/saref4envi/directlyEmits](https://saref.etsi.org/saref4envi/directlyEmits)
- `indirectlyEmits[array]`: A waste processing device indirectly emits one or more emissions. Links to Emission entities. Model: [https://saref.etsi.org/saref4envi/indirectlyEmits](https://saref.etsi.org/saref4envi/indirectlyEmits)
- `produces[array]`: A waste processing device produces one or more secondary raw resources and/or final waste. Links to SecondaryRawResource or FinalWaste entities (open target type). Model: [https://saref.etsi.org/saref4envi/produces](https://saref.etsi.org/saref4envi/produces)
- `acceptedWasteKinds[array]`: Open/enumerated vocabulary, flattened from 'https://saref.etsi.org/saref4envi/accepts' (ontology restriction: minimum 1), range s4envi:WasteKind. Known individuals: same non-exhaustive list as Container's acceptedWasteKinds.
- `yield[number]`: Ratio of input waste to output resource. Unitless ratio. Model: [https://saref.etsi.org/saref4envi/Yield](https://saref.etsi.org/saref4envi/Yield)
- `usesCommunicationInterface[uri]`: A relation between a device and the communication interface it uses. Links to a CommunicationInterface entity. Model: [https://saref.etsi.org/saref4envi/usesCommunicationInterface](https://saref.etsi.org/saref4envi/usesCommunicationInterface)
- `usesCommunicationProtocol[uri]`: A relation between a device and the communication protocol it uses. Links to a CommunicationProtocol entity. Model: [https://saref.etsi.org/saref4envi/usesCommunicationProtocol](https://saref.etsi.org/saref4envi/usesCommunicationProtocol)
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
WasteProcessingDevice:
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
      - WasteProcessingDevice
      description: NGSI-LD Entity type. It must be equal to 'WasteProcessingDevice'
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
    location:
      type: object
      description: Geolocation of the waste processing device, expressed as a GeoJSON Point.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
    directlyConsumes:
      type: array
      items:
        type: string
        format: uri
      description: A waste processing device directly consumes one or more primary or secondary raw resources. Links to PrimaryRawResource or SecondaryRawResource entities (open target type).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/directlyConsumes
    indirectlyConsumes:
      type: array
      items:
        type: string
        format: uri
      description: A waste processing device indirectly consumes one or more primary or secondary raw resources. Links to PrimaryRawResource or SecondaryRawResource entities.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/indirectlyConsumes
    directlyEmits:
      type: array
      items:
        type: string
        format: uri
      description: A waste processing device directly emits one or more emissions. Links to Emission entities.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/directlyEmits
    indirectlyEmits:
      type: array
      items:
        type: string
        format: uri
      description: A waste processing device indirectly emits one or more emissions. Links to Emission entities.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/indirectlyEmits
    produces:
      type: array
      items:
        type: string
        format: uri
      description: A waste processing device produces one or more secondary raw resources and/or final waste. Links to SecondaryRawResource or FinalWaste entities (open target type).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/produces
    acceptedWasteKinds:
      type: array
      items:
        type: string
      description: 'Open/enumerated vocabulary, flattened from ''https://saref.etsi.org/saref4envi/accepts'' (ontology restriction: minimum 1), range s4envi:WasteKind. Known individuals: same non-exhaustive list as Container''s acceptedWasteKinds.'
      x-ngsi:
        type: Property
    yield:
      type: number
      description: Ratio of input waste to output resource. Unitless ratio.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/Yield
    usesCommunicationInterface:
      type: string
      format: uri
      description: A relation between a device and the communication interface it uses. Links to a CommunicationInterface entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/usesCommunicationInterface
    usesCommunicationProtocol:
      type: string
      format: uri
      description: A relation between a device and the communication protocol it uses. Links to a CommunicationProtocol entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/usesCommunicationProtocol
  type: object
  description: https://saref.etsi.org/saref4envi/WasteProcessingDevice. Device that processes waste. Subclass of saref:Device (ETSI TS 103 410-2 clause 6.2.3.4); top of the pre-treatment/treatment/disposal device hierarchy (WastePreTreatmentDevice, WasteTreatmentDevice, WasteDisposalDevice and their own subclasses), whose own models document only their own additional attributes (most have none) and inherit this model's attributes, including location.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteProcessingDevice/schema.json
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

#### WasteProcessingDevice NGSI-v2 key-values Example

Here is an example of a WasteProcessingDevice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingDevice:composter-01",
  "type": "WasteProcessingDevice",
  "dateCreated": "2023-06-12T09:00:00Z",
  "dateModified": "2026-09-30T16:20:00Z",
  "source": "https://example.org/waste-management/devices/composter-01",
  "dataProvider": "AreaMetropolitanaDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [2.2185, 41.4106]
  },
  "directlyConsumes": [
    "urn:ngsi-ld:SecondaryRawResource:compost-feedstock-01"
  ],
  "indirectlyConsumes": [
    "urn:ngsi-ld:PrimaryRawResource:electricity-grid-01"
  ],
  "directlyEmits": [
    "urn:ngsi-ld:Emission:co2-composter-01"
  ],
  "indirectlyEmits": [
    "urn:ngsi-ld:Emission:heavymetal-composter-01"
  ],
  "produces": [
    "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-10"
  ],
  "acceptedWasteKinds": ["BiodegradableWaste", "GardenParkWaste", "FoodWaste"],
  "yield": 0.35,
  "usesCommunicationInterface": "urn:ngsi-ld:CommunicationInterface:mqtt-if-01",
  "usesCommunicationProtocol": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5"
}
```

</details>

#### WasteProcessingDevice NGSI-v2 normalized Example

Here is an example of a WasteProcessingDevice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingDevice:composter-01",
  "type": "WasteProcessingDevice",
  "dateCreated": {
    "type": "DateTime",
    "value": "2023-06-12T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-30T16:20:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/devices/composter-01"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AreaMetropolitanaDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.2185,
        41.4106
      ]
    }
  },
  "directlyConsumes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:SecondaryRawResource:compost-feedstock-01"
    ]
  },
  "indirectlyConsumes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PrimaryRawResource:electricity-grid-01"
    ]
  },
  "directlyEmits": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Emission:co2-composter-01"
    ]
  },
  "indirectlyEmits": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Emission:heavymetal-composter-01"
    ]
  },
  "produces": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-10"
    ]
  },
  "acceptedWasteKinds": {
    "type": "StructuredValue",
    "value": [
      "BiodegradableWaste",
      "GardenParkWaste",
      "FoodWaste"
    ]
  },
  "yield": {
    "type": "Number",
    "value": 0.35
  },
  "usesCommunicationInterface": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommunicationInterface:mqtt-if-01"
  },
  "usesCommunicationProtocol": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5"
  }
}
```

</details>

#### WasteProcessingDevice NGSI-LD key-values Example

Here is an example of a WasteProcessingDevice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingDevice:composter-01",
  "type": "WasteProcessingDevice",
  "dateCreated": "2023-06-12T09:00:00Z",
  "dateModified": "2026-09-30T16:20:00Z",
  "source": "https://example.org/waste-management/devices/composter-01",
  "dataProvider": "AreaMetropolitanaDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [
      2.2185,
      41.4106
    ]
  },
  "directlyConsumes": [
    "urn:ngsi-ld:SecondaryRawResource:compost-feedstock-01"
  ],
  "indirectlyConsumes": [
    "urn:ngsi-ld:PrimaryRawResource:electricity-grid-01"
  ],
  "directlyEmits": [
    "urn:ngsi-ld:Emission:co2-composter-01"
  ],
  "indirectlyEmits": [
    "urn:ngsi-ld:Emission:heavymetal-composter-01"
  ],
  "produces": [
    "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-10"
  ],
  "acceptedWasteKinds": [
    "BiodegradableWaste",
    "GardenParkWaste",
    "FoodWaste"
  ],
  "yield": 0.35,
  "usesCommunicationInterface": "urn:ngsi-ld:CommunicationInterface:mqtt-if-01",
  "usesCommunicationProtocol": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteProcessingDevice/context.jsonld"
  ]
}
```

</details>

#### WasteProcessingDevice NGSI-LD normalized Example

Here is an example of a WasteProcessingDevice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteProcessingDevice:composter-01",
  "type": "WasteProcessingDevice",
  "dateCreated": {
    "type": "Property",
    "value": "2023-06-12T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-30T16:20:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/devices/composter-01"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AreaMetropolitanaDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.2185,
        41.4106
      ]
    }
  },
  "directlyConsumes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:SecondaryRawResource:compost-feedstock-01"
    ]
  },
  "indirectlyConsumes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PrimaryRawResource:electricity-grid-01"
    ]
  },
  "directlyEmits": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Emission:co2-composter-01"
    ]
  },
  "indirectlyEmits": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Emission:heavymetal-composter-01"
    ]
  },
  "produces": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:SecondaryRawResource:compost-batch-2026-10"
    ]
  },
  "acceptedWasteKinds": {
    "type": "Property",
    "value": [
      "BiodegradableWaste",
      "GardenParkWaste",
      "FoodWaste"
    ]
  },
  "yield": {
    "type": "Property",
    "value": 0.35
  },
  "usesCommunicationInterface": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommunicationInterface:mqtt-if-01"
  },
  "usesCommunicationProtocol": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/WasteProcessingDevice/context.jsonld"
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
