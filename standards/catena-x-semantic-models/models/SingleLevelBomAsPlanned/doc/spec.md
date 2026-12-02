<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SingleLevelBomAsPlanned
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The single-level bill of material (BoM) represents one sub-level of an assembly and does not include any lower-level subassemblies. In the As-Planned lifecycle state all variants are covered (120% BoM). If multiple versions of child parts exist that can be assembled into the same parent part, all versions of the child part are included in the BoM. If there are multiple suppliers for the same child part, each supplier has an entry for their child part in the BoM. (Catena-X aspect model urn:samm:io.catenax.industry_core.single_level_bom_as_planned:4.0.0#SingleLevelBomAsPlanned, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;UUID of the Catena-X digital twin (globalAssetId without the urn:uuid: prefix)&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SingleLevelBomAsPlanned'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `childItems[array]`: Set of child items in As-Planned lifecycle phase, of which the given parent object is assembled by (one structural level down). Model: [urn:samm:io.catenax.industry_core.single_level_bom_as_planned:4.0.0#childItems](urn:samm:io.catenax.industry_core.single_level_bom_as_planned:4.0.0#childItems)
- `globalAssetId[string]`: The fully anonymous ID in the dataspace of the part. Model: [urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId](urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `childItems`
- `globalAssetId`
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
SingleLevelBomAsPlanned:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity. Built as urn:ngsi-ld:<type>:<UUID of the Catena-X digital twin (globalAssetId without the urn:uuid: prefix)>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - SingleLevelBomAsPlanned
      description: NGSI-LD Entity type. It must be equal to 'SingleLevelBomAsPlanned'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    childItems:
      description: Set of child items in As-Planned lifecycle phase, of which the given parent object is assembled by (one structural level down).
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.industry_core.single_level_bom_as_planned:4.0.0#childItems
      type: array
      items:
        description: globalAssetId and meta data of the assembled child item.
        type: object
        properties:
          quantity:
            description: Quantity of which the child part will be assembled into the parent part.
            type: object
            properties:
              value:
                type: number
                description: The quantity value associated with the unit.
              unit:
                type: string
                pattern: '[a-zA-Z]*:[a-zA-Z]+'
                description: The unit of an item. Common units may be related to mass, count, linear, area, volume or misc.
                enum:
                - unit:piece
                - unit:set
                - unit:pair
                - unit:page
                - unit:cycle
                - unit:kilowattHour
                - unit:gram
                - unit:kilogram
                - unit:tonneMetricTon
                - unit:tonUsOrShortTonUkorus
                - unit:ounceAvoirdupois
                - unit:pound
                - unit:metre
                - unit:centimetre
                - unit:kilometre
                - unit:inch
                - unit:foot
                - unit:yard
                - unit:squareCentimetre
                - unit:squareMetre
                - unit:squareInch
                - unit:squareFoot
                - unit:squareYard
                - unit:cubicCentimetre
                - unit:cubicMetre
                - unit:cubicInch
                - unit:cubicFoot
                - unit:cubicYard
                - unit:litre
                - unit:millilitre
                - unit:hectolitre
                - unit:secondUnitOfTime
                - unit:minuteUnitOfTime
                - unit:hourUnitOfTime
                - unit:day
            required:
            - value
            - unit
          globalAssetId:
            type: string
            description: The fully anonymous ID in the dataspace of the part.
            pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
          lastModifiedOn:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp when the assembly or usage relationship between parent part and child part was last modified.
          createdOn:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp when the relation between the parent part and the child part was created
          validityPeriod:
            description: |-
              The period of time during which the parent-child relation is valid. This relates to whether a child part can be built into or used in the production of the parent part at a given time.
              If no validity period is given the relation is considered valid at any point in time.
            type: object
            properties:
              validTo:
                type: string
                pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
                description: End date of validity period.
              validFrom:
                type: string
                pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
                description: Start date and time of validity period.
          businessPartner:
            type: string
            description: The supplier of the given child item.
            pattern: ^BPNL[a-zA-Z0-9]{12}$
        required:
        - quantity
        - globalAssetId
        - createdOn
        - businessPartner
      uniqueItems: true
    globalAssetId:
      type: string
      description: The fully anonymous ID in the dataspace of the part.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId
      pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
  type: object
  description: |-
    The single-level bill of material (BoM) represents one sub-level of an assembly and does not include any lower-level subassemblies. In the As-Planned lifecycle state all variants are covered (120% BoM).
    If multiple versions of child parts exist that can be assembled into the same parent part, all versions of the child part are included in the BoM.
    If there are multiple suppliers for the same child part, each supplier has an entry for their child part in the BoM. (Catena-X aspect model urn:samm:io.catenax.industry_core.single_level_bom_as_planned:4.0.0#SingleLevelBomAsPlanned, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)
  required:
  - id
  - type
  - childItems
  - globalAssetId
  x-version: 0.0.1
  x-model-tags: Catena-X,Tractus-X,SAMM,IndustryCore,Automotive,Traceability
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelBomAsPlanned/schema.json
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

#### SingleLevelBomAsPlanned NGSI-v2 key-values Example

Here is an example of a SingleLevelBomAsPlanned in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelBomAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelBomAsPlanned",
  "globalAssetId": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "childItems": [
    {
      "validityPeriod": {
        "validFrom": "2023-03-21T08:17:29.187+01:00",
        "validTo": "2024-07-01T16:10:00.000+01:00"
      },
      "quantity": {
        "unit": "unit:piece",
        "value": 6
      },
      "businessPartner": "BPNL00000003AYRE",
      "createdOn": "2022-02-03T14:48:54.709Z",
      "lastModifiedOn": "2022-02-03T14:48:54.709Z",
      "globalAssetId": "urn:uuid:e5c96ab5-896a-482c-8761-efd74777ca97"
    }
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelBomAsPlanned 3.0.0 migrated to industry_core.single_level_bom_as_planned 4.0.0",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)"
}
```

</details>

#### SingleLevelBomAsPlanned NGSI-v2 normalized Example

Here is an example of a SingleLevelBomAsPlanned in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelBomAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelBomAsPlanned",
  "globalAssetId": {
    "type": "Text",
    "value": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c"
  },
  "childItems": {
    "type": "StructuredValue",
    "value": [
      {
        "validityPeriod": {
          "validFrom": "2023-03-21T08:17:29.187+01:00",
          "validTo": "2024-07-01T16:10:00.000+01:00"
        },
        "quantity": {
          "unit": "unit:piece",
          "value": 6
        },
        "businessPartner": "BPNL00000003AYRE",
        "createdOn": "2022-02-03T14:48:54.709Z",
        "lastModifiedOn": "2022-02-03T14:48:54.709Z",
        "globalAssetId": "urn:uuid:e5c96ab5-896a-482c-8761-efd74777ca97"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelBomAsPlanned 3.0.0 migrated to industry_core.single_level_bom_as_planned 4.0.0"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  }
}
```

</details>

#### SingleLevelBomAsPlanned NGSI-LD key-values Example

Here is an example of a SingleLevelBomAsPlanned in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelBomAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelBomAsPlanned",
  "globalAssetId": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "childItems": [
    {
      "validityPeriod": {
        "validFrom": "2023-03-21T08:17:29.187+01:00",
        "validTo": "2024-07-01T16:10:00.000+01:00"
      },
      "quantity": {
        "unit": "unit:piece",
        "value": 6
      },
      "businessPartner": "BPNL00000003AYRE",
      "createdOn": "2022-02-03T14:48:54.709Z",
      "lastModifiedOn": "2022-02-03T14:48:54.709Z",
      "globalAssetId": "urn:uuid:e5c96ab5-896a-482c-8761-efd74777ca97"
    }
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelBomAsPlanned 3.0.0 migrated to industry_core.single_level_bom_as_planned 4.0.0",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelBomAsPlanned/context.jsonld"
  ]
}
```

</details>

#### SingleLevelBomAsPlanned NGSI-LD normalized Example

Here is an example of a SingleLevelBomAsPlanned in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelBomAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelBomAsPlanned",
  "globalAssetId": {
    "type": "Property",
    "value": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c"
  },
  "childItems": {
    "type": "Property",
    "value": [
      {
        "validityPeriod": {
          "validFrom": "2023-03-21T08:17:29.187+01:00",
          "validTo": "2024-07-01T16:10:00.000+01:00"
        },
        "quantity": {
          "unit": "unit:piece",
          "value": 6
        },
        "businessPartner": "BPNL00000003AYRE",
        "createdOn": "2022-02-03T14:48:54.709Z",
        "lastModifiedOn": "2022-02-03T14:48:54.709Z",
        "globalAssetId": "urn:uuid:e5c96ab5-896a-482c-8761-efd74777ca97"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelBomAsPlanned 3.0.0 migrated to industry_core.single_level_bom_as_planned 4.0.0"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelBomAsPlanned/context.jsonld"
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
