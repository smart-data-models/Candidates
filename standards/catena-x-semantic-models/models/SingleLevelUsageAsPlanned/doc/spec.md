<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SingleLevelUsageAsPlanned
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The aspect provides the information in which parent part(s)/product(s)the given item is to be assembled into or used. This could be a 1:1 relationship in terms of a e.g. a brake component or 1:n for e.g. coatings. The given item as well as the parent item must refer to an object from the as-planned lifecycle phase. If multiple versions of parent parts exist that the child part can be assembled into or used, all versions of the parent part are included in the usage list. (Catena-X aspect model urn:samm:io.catenax.industry_core.single_level_usage_as_planned:3.0.0#SingleLevelUsageAsPlanned, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;UUID of the Catena-X digital twin (globalAssetId without the urn:uuid: prefix)&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SingleLevelUsageAsPlanned'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `parentItems[array]`: Set of parent parts, in which the given child object will be assembled into or used (one structural level up). Model: [urn:samm:io.catenax.industry_core.single_level_usage_as_planned:3.0.0#parentItems](urn:samm:io.catenax.industry_core.single_level_usage_as_planned:3.0.0#parentItems)
- `customers[array]`: A list of all customers of this item. If the parent items in which this item is assembled into are known, they should be listed as well. For serialized items the list should contain only one customer with one parent item. As different subsets of a batch might be sold to different customers this is a list. Model: [urn:samm:io.catenax.shared.industry_core.common:1.0.0#customers](urn:samm:io.catenax.shared.industry_core.common:1.0.0#customers)
- `globalAssetId[string]`: The fully anonymous ID in the dataspace of the part. Model: [urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId](urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `customers`
- `globalAssetId`
- `id`
- `parentItems`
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
SingleLevelUsageAsPlanned:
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
      - SingleLevelUsageAsPlanned
      description: NGSI-LD Entity type. It must be equal to 'SingleLevelUsageAsPlanned'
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
    parentItems:
      description: Set of parent parts, in which the given child object will be assembled into or used (one structural level up).
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.industry_core.single_level_usage_as_planned:3.0.0#parentItems
      type: array
      items:
        description: globalAssetId and meta data of the parent part.
        type: object
        properties:
          quantity:
            description: Quantity of which the child part will be assembled into or used in the parent part.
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
          createdOn:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp when the relation between the parent part and the child part was created
          businessPartner:
            type: string
            description: The supplier of the given child item.
            pattern: ^BPNL[a-zA-Z0-9]{12}$
          globalAssetId:
            type: string
            description: The fully anonymous ID in the dataspace of the part.
            pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
          lastModifiedOn:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp when the assembly or usage relationship between parent part and child part was last modified.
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
        required:
        - quantity
        - createdOn
        - businessPartner
        - globalAssetId
      uniqueItems: true
    customers:
      description: |-
        A list of all customers of this item. If the parent items in which this item is assembled into are known, they should be listed as well.

        For serialized items the list should contain only one customer with one parent item.
        As different subsets of a batch might be sold to different customers this is a list.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.common:1.0.0#customers
      type: array
      items:
        type: string
        description: The provided regular expression ensures that the BPNL is composed of prefix 'BPNL', 10 digits and two alphanumeric letters.
        pattern: ^BPNL[a-zA-Z0-9]{12}$
    globalAssetId:
      type: string
      description: The fully anonymous ID in the dataspace of the part.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId
      pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
  type: object
  description: |-
    The aspect provides the information in which parent part(s)/product(s)the given item is to be assembled into or used. This could be a 1:1 relationship in terms of a e.g. a brake component or 1:n for e.g. coatings. The given item as well as the parent item must refer to an object from the as-planned lifecycle phase.
    If multiple versions of parent parts exist that the child part can be assembled into or used, all versions of the parent part are included in the usage list. (Catena-X aspect model urn:samm:io.catenax.industry_core.single_level_usage_as_planned:3.0.0#SingleLevelUsageAsPlanned, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)
  required:
  - id
  - type
  - parentItems
  - customers
  - globalAssetId
  x-version: 0.0.1
  x-model-tags: Catena-X,Tractus-X,SAMM,IndustryCore,Automotive,Traceability
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelUsageAsPlanned/schema.json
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

#### SingleLevelUsageAsPlanned NGSI-v2 key-values Example

Here is an example of a SingleLevelUsageAsPlanned in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelUsageAsPlanned",
  "globalAssetId": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "parentItems": [
    {
      "globalAssetId": "urn:uuid:0733946c-59c6-41ae-9570-cb43a6e4c79e",
      "quantity": {
        "value": 2.5,
        "unit": "unit:litre"
      },
      "businessPartner": "BPNL00000003AYRE",
      "createdOn": "2022-02-03T14:48:54.709Z",
      "lastModifiedOn": "2022-02-03T14:48:54.709Z",
      "validityPeriod": {
        "validFrom": "2023-03-21T08:47:14.438+01:00",
        "validTo": "2024-08-02T09:00:00.000+01:00"
      }
    }
  ],
  "customers": [
    "BPNL00000003AYRE"
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelUsageAsPlanned 1.1.0 migrated to industry_core.single_level_usage_as_planned 3.0.0; businessPartner and customers (required since 2.0.0) taken from the parent twin's BPNL and its SingleLevelBomAsPlanned entry in the same data set",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)"
}
```

</details>

#### SingleLevelUsageAsPlanned NGSI-v2 normalized Example

Here is an example of a SingleLevelUsageAsPlanned in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelUsageAsPlanned",
  "globalAssetId": {
    "type": "Text",
    "value": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c"
  },
  "parentItems": {
    "type": "StructuredValue",
    "value": [
      {
        "globalAssetId": "urn:uuid:0733946c-59c6-41ae-9570-cb43a6e4c79e",
        "quantity": {
          "value": 2.5,
          "unit": "unit:litre"
        },
        "businessPartner": "BPNL00000003AYRE",
        "createdOn": "2022-02-03T14:48:54.709Z",
        "lastModifiedOn": "2022-02-03T14:48:54.709Z",
        "validityPeriod": {
          "validFrom": "2023-03-21T08:47:14.438+01:00",
          "validTo": "2024-08-02T09:00:00.000+01:00"
        }
      }
    ]
  },
  "customers": {
    "type": "StructuredValue",
    "value": [
      "BPNL00000003AYRE"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelUsageAsPlanned 1.1.0 migrated to industry_core.single_level_usage_as_planned 3.0.0; businessPartner and customers (required since 2.0.0) taken from the parent twin's BPNL and its SingleLevelBomAsPlanned entry in the same data set"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  }
}
```

</details>

#### SingleLevelUsageAsPlanned NGSI-LD key-values Example

Here is an example of a SingleLevelUsageAsPlanned in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelUsageAsPlanned",
  "globalAssetId": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "parentItems": [
    {
      "globalAssetId": "urn:uuid:0733946c-59c6-41ae-9570-cb43a6e4c79e",
      "quantity": {
        "value": 2.5,
        "unit": "unit:litre"
      },
      "businessPartner": "BPNL00000003AYRE",
      "createdOn": "2022-02-03T14:48:54.709Z",
      "lastModifiedOn": "2022-02-03T14:48:54.709Z",
      "validityPeriod": {
        "validFrom": "2023-03-21T08:47:14.438+01:00",
        "validTo": "2024-08-02T09:00:00.000+01:00"
      }
    }
  ],
  "customers": [
    "BPNL00000003AYRE"
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelUsageAsPlanned 1.1.0 migrated to industry_core.single_level_usage_as_planned 3.0.0; businessPartner and customers (required since 2.0.0) taken from the parent twin's BPNL and its SingleLevelBomAsPlanned entry in the same data set",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelUsageAsPlanned/context.jsonld"
  ]
}
```

</details>

#### SingleLevelUsageAsPlanned NGSI-LD normalized Example

Here is an example of a SingleLevelUsageAsPlanned in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsPlanned:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "SingleLevelUsageAsPlanned",
  "globalAssetId": {
    "type": "Property",
    "value": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c"
  },
  "parentItems": {
    "type": "Property",
    "value": [
      {
        "globalAssetId": "urn:uuid:0733946c-59c6-41ae-9570-cb43a6e4c79e",
        "quantity": {
          "value": 2.5,
          "unit": "unit:litre"
        },
        "businessPartner": "BPNL00000003AYRE",
        "createdOn": "2022-02-03T14:48:54.709Z",
        "lastModifiedOn": "2022-02-03T14:48:54.709Z",
        "validityPeriod": {
          "validFrom": "2023-03-21T08:47:14.438+01:00",
          "validTo": "2024-08-02T09:00:00.000+01:00"
        }
      }
    ]
  },
  "customers": {
    "type": "Property",
    "value": [
      "BPNL00000003AYRE"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect SingleLevelUsageAsPlanned 1.1.0 migrated to industry_core.single_level_usage_as_planned 3.0.0; businessPartner and customers (required since 2.0.0) taken from the parent twin's BPNL and its SingleLevelBomAsPlanned entry in the same data set"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelUsageAsPlanned/context.jsonld"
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
