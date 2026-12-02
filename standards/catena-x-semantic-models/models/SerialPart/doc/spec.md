<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SerialPart
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A serialized part is an instantiation of a (design-)part, where the particular instantiation can be uniquely identified by means of a serial number or a similar identifier (e.g. VAN)or a combination of multiple identifiers (e.g. combination of manufacturer, date and number) (Catena-X aspect model urn:samm:io.catenax.industry_core.serial_part:4.0.0#SerialPart, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;UUID of the Catena-X digital twin (globalAssetId without the urn:uuid: prefix)&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SerialPart'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `partTypeInformation[object]`: The part type from which the serialized part has been instantiated. Model: [urn:samm:io.catenax.industry_core.serial_part:4.0.0#partTypeInformation](urn:samm:io.catenax.industry_core.serial_part:4.0.0#partTypeInformation)
  - `nameAtCustomer[string]`: Name of the part as assigned by the customer
  - `nameAtManufacturer[string]`: Name of the part as assigned by the manufacturer
  - `customerPartId[string]`: Part ID as assigned by the customer of the part. The customer Part ID identifies the part (as designed)in the customer`s dataspace. The Part ID does not reference a specific instance of a part and thus should not be confused with the serial number or any other instance IDs. If no specific part ID exists a part family ID may be substituted for it.
  - `manufacturerPartId[string]`: Part ID as assigned by the manufacturer of the part. The Part ID identifies the part (as designed) in the manufacturer`s dataspace. The Part ID does not reference a specific instance of a part and thus should not be confused with the serial number or batch number.
  - `partClassification[array]`: Property describing the classification of a part.
- `globalAssetId[string]`: The fully anonymous ID in the dataspace of the part. Model: [urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId](urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId)
- `localIdentifiers[array]`: A local identifier enables identification of a part in a specific dataspace, but is not unique in the Catena-X dataspace. Multiple local identifiers may exist. Model: [urn:samm:io.catenax.shared.industry_core.common:1.0.0#localIdentifiers](urn:samm:io.catenax.shared.industry_core.common:1.0.0#localIdentifiers)
- `manufacturingInformation[object]`: Information from manufacturing process, such as manufacturing date and manufacturing country. Model: [urn:samm:io.catenax.shared.industry_core.manufacturing_information:1.0.0#manufacturingInformation](urn:samm:io.catenax.shared.industry_core.manufacturing_information:1.0.0#manufacturingInformation)
  - `productionDate[date]`: Timestamp of the manufacturing date as the final step in production process (e.g. final quality check, ready-for-shipment event)
  - `country[string]`: Alphabetic three-character (alpha-3) code representing a country name.
  - `sites[array]`: A site is a delimited geographical area where a legal entity does business(geographical address with geo coordinates).A site always has a primary physical address. It is possible that further physical addresses are specified for the site. P.O. box details are only possible in addition to the physical address. A site has a 1:n relation to addresses, means at least 1 address is necessary and multiple addresses are possible.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `globalAssetId`
- `id`
- `localIdentifiers`
- `manufacturingInformation`
- `partTypeInformation`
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
SerialPart:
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
      - SerialPart
      description: NGSI-LD Entity type. It must be equal to 'SerialPart'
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
    partTypeInformation:
      description: The part type from which the serialized part has been instantiated
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.industry_core.serial_part:4.0.0#partTypeInformation
      type: object
      properties:
        nameAtCustomer:
          type: string
          description: Name of the part as assigned by the customer
        nameAtManufacturer:
          type: string
          description: Name of the part as assigned by the manufacturer
        customerPartId:
          type: string
          description: "Part ID as assigned by the customer of the part. The customer Part ID identifies the part (as designed)in the customer`s dataspace. The Part ID does not reference a specific instance of a part and thus should not be confused with the serial number or any other instance IDs. \nIf no specific part ID exists a part family ID may be substituted for it."
        manufacturerPartId:
          type: string
          description: Part ID as assigned by the manufacturer of the part. The Part ID identifies the part (as designed) in the manufacturer`s dataspace. The Part ID does not reference a specific instance of a part and thus should not be confused with the serial number or batch number.
        partClassification:
          description: Property describing the classification of a part.
          type: array
          items:
            description: Encapsulates data related to the classification of the part.
            type: object
            properties:
              standard:
                type: string
                description: Identified classification standards
              id:
                type: string
                description: The classification ID of the part type according to the corresponding standard definition mentioned in the key value pair.
              description:
                type: string
                description: Optional property describing the classification standard.
            required:
            - standard
            - id
          uniqueItems: true
      required:
      - nameAtCustomer
      - customerPartId
      - partClassification
    globalAssetId:
      type: string
      description: The fully anonymous ID in the dataspace of the part.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId
      pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
    localIdentifiers:
      description: A local identifier enables identification of a part in a specific dataspace, but is not unique in the Catena-X dataspace. Multiple local identifiers may exist.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.common:1.0.0#localIdentifiers
      type: array
      items:
        description: A list of key value pairs for local identifiers, which are composed of a key and a corresponding value.
        type: object
        properties:
          key:
            type: string
            description: The key of a local identifier.
            enum:
            - manufacturerId
            - batchId
            - customKey
            - jisNumber
            - jisCallDate
            - parentOrderNumber
            - partInstanceId
            - van
          value:
            type: string
            description: The value of an identifier.
        required:
        - key
        - value
      uniqueItems: true
    manufacturingInformation:
      description: Information from manufacturing process, such as manufacturing date and manufacturing country
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.manufacturing_information:1.0.0#manufacturingInformation
      type: object
      properties:
        productionDate:
          type: string
          format: date
          description: Timestamp of the manufacturing date as the final step in production process (e.g. final quality check, ready-for-shipment event)
        country:
          type: string
          description: Alphabetic three-character (alpha-3) code representing a country name.
          pattern: ^[A-Z]{3}$
        sites:
          description: A site is a delimited geographical area where a legal entity does business(geographical address with geo coordinates).A site always has a primary physical address. It is possible that further physical addresses are specified for the site. P.O. box details are only possible in addition to the physical address. A site has a 1:n relation to addresses, means at least 1 address is necessary and multiple addresses are possible.
          type: array
          items:
            description: Describes the ID and function of a site for the associated part in the AsBuilt context(e.g. SerialPart, Batch, jIS).
            type: object
            properties:
              siteId:
                type: string
                description: The identifier of the site according to BPDM. The siteId must be a valid BPN. The BPN is a unique, unchangeable identifier for Business Partners / company locations from foundation to closure, regardless of the different business relationships / structures between or within the Business Partners or company locations.
                pattern: ^BPNS[a-zA-Z0-9]{12}$
              function:
                type: string
                description: The function of the site in relation to the part(i.e. the activity within the value chain of the part that is performed at the site)
                enum:
                - production
                - warehouse
                - spare part warehouse
            required:
            - siteId
            - function
          uniqueItems: true
      required:
      - productionDate
  type: object
  description: A serialized part is an instantiation of a (design-)part, where the particular instantiation can be uniquely identified by means of a serial number or a similar identifier (e.g. VAN)or a combination of multiple identifiers (e.g. combination of manufacturer, date and number) (Catena-X aspect model urn:samm:io.catenax.industry_core.serial_part:4.0.0#SerialPart, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)
  required:
  - id
  - type
  - partTypeInformation
  - globalAssetId
  - localIdentifiers
  - manufacturingInformation
  x-version: 0.0.1
  x-model-tags: Catena-X,Tractus-X,SAMM,IndustryCore,Automotive,Traceability
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SerialPart/schema.json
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

#### SerialPart NGSI-v2 key-values Example

Here is an example of a SerialPart in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SerialPart:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SerialPart",
  "globalAssetId": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "localIdentifiers": [
    {
      "value": "BPNL00000003CSGV",
      "key": "manufacturerId"
    },
    {
      "value": "NO-327025290928952735328513",
      "key": "partInstanceId"
    }
  ],
  "manufacturingInformation": {
    "productionDate": "2022-02-04",
    "country": "DEU",
    "sites": [
      {
        "siteId": "BPNS00000003CSGV",
        "function": "production"
      }
    ]
  },
  "partTypeInformation": {
    "manufacturerPartId": "22782277-50",
    "customerPartId": "22782277-50",
    "partClassification": [
      {
        "standard": "IEC",
        "id": "61360- 2:2012 ",
        "description": "Standard data element types with associated classification scheme for electric components."
      }
    ],
    "nameAtManufacturer": "Door f-l",
    "nameAtCustomer": "Door front-left"
  },
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SerialPart 3.0.0 migrated to industry_core.serial_part 4.0.0; itemVersion and the customKey:company / customKey:brand local identifiers dropped (not allowed in 4.0.0)",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)"
}
```

</details>

#### SerialPart NGSI-v2 normalized Example

Here is an example of a SerialPart in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SerialPart:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SerialPart",
  "globalAssetId": {
    "type": "Text",
    "value": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15"
  },
  "localIdentifiers": {
    "type": "StructuredValue",
    "value": [
      {
        "value": "BPNL00000003CSGV",
        "key": "manufacturerId"
      },
      {
        "value": "NO-327025290928952735328513",
        "key": "partInstanceId"
      }
    ]
  },
  "manufacturingInformation": {
    "type": "StructuredValue",
    "value": {
      "productionDate": "2022-02-04",
      "country": "DEU",
      "sites": [
        {
          "siteId": "BPNS00000003CSGV",
          "function": "production"
        }
      ]
    }
  },
  "partTypeInformation": {
    "type": "StructuredValue",
    "value": {
      "manufacturerPartId": "22782277-50",
      "customerPartId": "22782277-50",
      "partClassification": [
        {
          "standard": "IEC",
          "id": "61360- 2:2012 ",
          "description": "Standard data element types with associated classification scheme for electric components."
        }
      ],
      "nameAtManufacturer": "Door f-l",
      "nameAtCustomer": "Door front-left"
    }
  },
  "source": {
    "type": "Text",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SerialPart 3.0.0 migrated to industry_core.serial_part 4.0.0; itemVersion and the customKey:company / customKey:brand local identifiers dropped (not allowed in 4.0.0)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  }
}
```

</details>

#### SerialPart NGSI-LD key-values Example

Here is an example of a SerialPart in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SerialPart:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SerialPart",
  "globalAssetId": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "localIdentifiers": [
    {
      "value": "BPNL00000003CSGV",
      "key": "manufacturerId"
    },
    {
      "value": "NO-327025290928952735328513",
      "key": "partInstanceId"
    }
  ],
  "manufacturingInformation": {
    "productionDate": "2022-02-04",
    "country": "DEU",
    "sites": [
      {
        "siteId": "BPNS00000003CSGV",
        "function": "production"
      }
    ]
  },
  "partTypeInformation": {
    "manufacturerPartId": "22782277-50",
    "customerPartId": "22782277-50",
    "partClassification": [
      {
        "standard": "IEC",
        "id": "61360- 2:2012 ",
        "description": "Standard data element types with associated classification scheme for electric components."
      }
    ],
    "nameAtManufacturer": "Door f-l",
    "nameAtCustomer": "Door front-left"
  },
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SerialPart 3.0.0 migrated to industry_core.serial_part 4.0.0; itemVersion and the customKey:company / customKey:brand local identifiers dropped (not allowed in 4.0.0)",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SerialPart/context.jsonld"
  ]
}
```

</details>

#### SerialPart NGSI-LD normalized Example

Here is an example of a SerialPart in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SerialPart:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15",
  "type": "SerialPart",
  "globalAssetId": {
    "type": "Property",
    "value": "urn:uuid:49a3aa86-f33d-42ae-bcc0-4a0aaaffef15"
  },
  "localIdentifiers": {
    "type": "Property",
    "value": [
      {
        "value": "BPNL00000003CSGV",
        "key": "manufacturerId"
      },
      {
        "value": "NO-327025290928952735328513",
        "key": "partInstanceId"
      }
    ]
  },
  "manufacturingInformation": {
    "type": "Property",
    "value": {
      "productionDate": "2022-02-04",
      "country": "DEU",
      "sites": [
        {
          "siteId": "BPNS00000003CSGV",
          "function": "production"
        }
      ]
    }
  },
  "partTypeInformation": {
    "type": "Property",
    "value": {
      "manufacturerPartId": "22782277-50",
      "customerPartId": "22782277-50",
      "partClassification": [
        {
          "standard": "IEC",
          "id": "61360- 2:2012 ",
          "description": "Standard data element types with associated classification scheme for electric components."
        }
      ],
      "nameAtManufacturer": "Door f-l",
      "nameAtCustomer": "Door front-left"
    }
  },
  "source": {
    "type": "Property",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v1.7.0_PartInstance-reduced.json, Apache-2.0), aspect SerialPart 3.0.0 migrated to industry_core.serial_part 4.0.0; itemVersion and the customKey:company / customKey:brand local identifiers dropped (not allowed in 4.0.0)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/SerialPart/context.jsonld"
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
