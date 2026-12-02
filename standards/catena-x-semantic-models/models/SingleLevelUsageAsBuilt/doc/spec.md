<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SingleLevelUsageAsBuilt
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The aspect provides the information in which parent part(s)/product(s)the given item is assembled in. Could be a 1:1 relationship in terms of an e.g. a brake component or 1:n for e.g. coatings. The parent item must refer to an object from as-built lifecycle phase, i.e. a batch or a serialized part. (Catena-X aspect model urn:samm:io.catenax.industry_core.single_level_usage_as_built:4.0.0#SingleLevelUsageAsBuilt, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;UUID of the Catena-X digital twin (globalAssetId without the urn:uuid: prefix)&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SingleLevelUsageAsBuilt'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `parentItems[array]`: Set of parent items, in which the given child object is assembled in (one structural level up). For serialized items the list should contain only one parent item. As different subsets of a batch might be used by a customer in different items this is a list. Model: [urn:samm:io.catenax.industry_core.single_level_usage_as_built:4.0.0#parentItems](urn:samm:io.catenax.industry_core.single_level_usage_as_built:4.0.0#parentItems)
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
SingleLevelUsageAsBuilt:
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
      - SingleLevelUsageAsBuilt
      description: NGSI-LD Entity type. It must be equal to 'SingleLevelUsageAsBuilt'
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
      description: |-
        Set of parent items, in which the given child object is assembled in (one structural level up).

        For serialized items the list should contain only one parent item.
        As different subsets of a batch might be used by a customer in different items this is a list.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.industry_core.single_level_usage_as_built:4.0.0#parentItems
      type: array
      items:
        description: Catena-X ID and meta data of the parent item.
        type: object
        properties:
          quantity:
            description: Quantity of which the child part is assembled into the parent part. In general it is '1' for serialized parts.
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
          isOnlyPotentialParent:
            type: boolean
            description: |
              Expresses the certainty whether the part has been used as component or input material in the produced item. If the value is false, it can be assumed that the part has been used. If the value is true, there are alternatives for that part, and it is unknown if this part item or an alternative part item has been used.
              This is the case when, e.g. the same item is supplied by two suppliers, and the item is only tracked by a customer part ID during assembly. Thus, these items cannot be differentiated from each other.
          businessPartner:
            type: string
            description: The supplier of the given child item.
            pattern: ^BPNL[a-zA-Z0-9]{12}$
          createdOn:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp when the relation between the parent part and the child part was created
          lastModifiedOn:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp when the assembly or usage relationship between parent part and child part was last modified.
          globalAssetId:
            type: string
            description: The fully anonymous ID in the dataspace of the part.
            pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
        required:
        - isOnlyPotentialParent
        - businessPartner
        - createdOn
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
  description: The aspect provides the information in which parent part(s)/product(s)the given item is assembled in. Could be a 1:1 relationship in terms of an e.g. a brake component or 1:n for e.g. coatings. The parent item must refer to an object from as-built lifecycle phase, i.e. a batch or a serialized part. (Catena-X aspect model urn:samm:io.catenax.industry_core.single_level_usage_as_built:4.0.0#SingleLevelUsageAsBuilt, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)
  required:
  - id
  - type
  - parentItems
  - customers
  - globalAssetId
  x-version: 0.0.1
  x-model-tags: Catena-X,Tractus-X,SAMM,IndustryCore,Automotive,Traceability
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelUsageAsBuilt/schema.json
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

#### SingleLevelUsageAsBuilt NGSI-v2 key-values Example

Here is an example of a SingleLevelUsageAsBuilt in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsBuilt:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SingleLevelUsageAsBuilt",
  "globalAssetId": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "parentItems": [
    {
      "isOnlyPotentialParent": false,
      "quantity": {
        "unit": "unit:piece",
        "value": 20
      },
      "businessPartner": "BPNL00000003CSGV",
      "createdOn": "2022-02-03T14:48:54.709Z",
      "lastModifiedOn": "2022-02-03T14:48:54.709Z",
      "globalAssetId": "urn:uuid:4509ea7c-c8d2-41a1-83ca-c214ee34af6c"
    }
  ],
  "customers": [
    "BPNL00000003CSGV"
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SingleLevelUsageAsBuilt 3.0.0 migrated to industry_core.single_level_usage_as_built 4.0.0",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)"
}
```

</details>

#### SingleLevelUsageAsBuilt NGSI-v2 normalized Example

Here is an example of a SingleLevelUsageAsBuilt in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsBuilt:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SingleLevelUsageAsBuilt",
  "globalAssetId": {
    "type": "Text",
    "value": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15"
  },
  "parentItems": {
    "type": "StructuredValue",
    "value": [
      {
        "isOnlyPotentialParent": false,
        "quantity": {
          "unit": "unit:piece",
          "value": 20
        },
        "businessPartner": "BPNL00000003CSGV",
        "createdOn": "2022-02-03T14:48:54.709Z",
        "lastModifiedOn": "2022-02-03T14:48:54.709Z",
        "globalAssetId": "urn:uuid:4509ea7c-c8d2-41a1-83ca-c214ee34af6c"
      }
    ]
  },
  "customers": {
    "type": "StructuredValue",
    "value": [
      "BPNL00000003CSGV"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SingleLevelUsageAsBuilt 3.0.0 migrated to industry_core.single_level_usage_as_built 4.0.0"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  }
}
```

</details>

#### SingleLevelUsageAsBuilt NGSI-LD key-values Example

Here is an example of a SingleLevelUsageAsBuilt in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsBuilt:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SingleLevelUsageAsBuilt",
  "globalAssetId": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "parentItems": [
    {
      "isOnlyPotentialParent": false,
      "quantity": {
        "unit": "unit:piece",
        "value": 20
      },
      "businessPartner": "BPNL00000003CSGV",
      "createdOn": "2022-02-03T14:48:54.709Z",
      "lastModifiedOn": "2022-02-03T14:48:54.709Z",
      "globalAssetId": "urn:uuid:4509ea7c-c8d2-41a1-83ca-c214ee34af6c"
    }
  ],
  "customers": [
    "BPNL00000003CSGV"
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SingleLevelUsageAsBuilt 3.0.0 migrated to industry_core.single_level_usage_as_built 4.0.0",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelUsageAsBuilt/context.jsonld"
  ]
}
```

</details>

#### SingleLevelUsageAsBuilt NGSI-LD normalized Example

Here is an example of a SingleLevelUsageAsBuilt in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SingleLevelUsageAsBuilt:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SingleLevelUsageAsBuilt",
  "globalAssetId": {
    "type": "Property",
    "value": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15"
  },
  "parentItems": {
    "type": "Property",
    "value": [
      {
        "isOnlyPotentialParent": false,
        "quantity": {
          "unit": "unit:piece",
          "value": 20
        },
        "businessPartner": "BPNL00000003CSGV",
        "createdOn": "2022-02-03T14:48:54.709Z",
        "lastModifiedOn": "2022-02-03T14:48:54.709Z",
        "globalAssetId": "urn:uuid:4509ea7c-c8d2-41a1-83ca-c214ee34af6c"
      }
    ]
  },
  "customers": {
    "type": "Property",
    "value": [
      "BPNL00000003CSGV"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SingleLevelUsageAsBuilt 3.0.0 migrated to industry_core.single_level_usage_as_built 4.0.0"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SingleLevelUsageAsBuilt/context.jsonld"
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
