<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PartType
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A Part Type represents an item in the Catena-X Bill of Material (BOM) on a type level in a specific version. (Catena-X aspect model urn:samm:io.catenax.industry_core.part_type:2.0.0#PartType, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;UUID of the Catena-X digital twin (globalAssetId without the urn:uuid: prefix)&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PartType'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `partTypeInformation[object]`: The part type from which the serialized part has been instantiated. Model: [urn:samm:io.catenax.industry_core.part_type:2.0.0#partTypeInformation](urn:samm:io.catenax.industry_core.part_type:2.0.0#partTypeInformation)
  - `partClassification[array]`: Property describing the classification of a part.
  - `nameAtManufacturer[string]`: Name of the part as assigned by the manufacturer
  - `manufacturerPartId[string]`: Part ID as assigned by the manufacturer of the part. The Part ID identifies the part (as designed) in the manufacturer`s dataspace. The Part ID does not reference a specific instance of a part and thus should not be confused with the serial number or batch number.
- `partSitesInformationAsPlanned[array]`: A site is a delimited geographical area where a legal entity does business (geographical address with geo coordinates). A site always has a primary physical address. It is possible that further physical addresses are specified for the site. P.O. box details are only possible in addition to the physical address. A site has a 1:n relation to addresses, means at least one address is necessary and multiple addresses are possible. Model: [urn:samm:io.catenax.industry_core.part_type:2.0.0#partSitesInformationAsPlanned](urn:samm:io.catenax.industry_core.part_type:2.0.0#partSitesInformationAsPlanned)
- `globalAssetId[string]`: The fully anonymous ID in the dataspace of the part. Model: [urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId](urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `globalAssetId`
- `id`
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
PartType:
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
      - PartType
      description: NGSI-LD Entity type. It must be equal to 'PartType'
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
      description: The part type from which the serialized part has been instantiated.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.industry_core.part_type:2.0.0#partTypeInformation
      type: object
      properties:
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
        nameAtManufacturer:
          type: string
          description: Name of the part as assigned by the manufacturer
        manufacturerPartId:
          type: string
          description: Part ID as assigned by the manufacturer of the part. The Part ID identifies the part (as designed) in the manufacturer`s dataspace. The Part ID does not reference a specific instance of a part and thus should not be confused with the serial number or batch number.
      required:
      - nameAtManufacturer
      - manufacturerPartId
    partSitesInformationAsPlanned:
      description: A site is a delimited geographical area where a legal entity does business (geographical address with geo coordinates). A site always has a primary physical address. It is possible that further physical addresses are specified for the site. P.O. box details are only possible in addition to the physical address. A site has a 1:n relation to addresses, means at least one address is necessary and multiple addresses are possible.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.industry_core.part_type:2.0.0#partSitesInformationAsPlanned
      type: array
      items:
        description: Describes the ID, function and validity date of a site for the associated part in the AsPlanned context.
        type: object
        properties:
          siteId:
            type: string
            description: The identifier of the site according to BPDM. The siteId must be a valid BPN. The BPN is a unique, unchangeable identifier for business partners / company locations from foundation to closure, regardless of the different business relationships / structures between or within the business partners or company locations.
            pattern: ^BPNS[a-zA-Z0-9]{12}$
          function:
            type: string
            description: The function of the site in relation to the part (i.e. the activity within the value chain of the part that is performed at the site).
            enum:
            - production
            - warehouse
            - spare part warehouse
          functionValidFrom:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp, from when the site has the specified function for the given part.
          functionValidUntil:
            type: string
            pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
            description: Timestamp, until when the site has the specified function for the given part.
        required:
        - siteId
        - function
      uniqueItems: true
    globalAssetId:
      type: string
      description: The fully anonymous ID in the dataspace of the part.
      x-ngsi:
        type: Property
        model: urn:samm:io.catenax.shared.industry_core.common:1.0.0#globalAssetId
      pattern: (^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)|(^urn:uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$)
  type: object
  description: A Part Type represents an item in the Catena-X Bill of Material (BOM) on a type level in a specific version. (Catena-X aspect model urn:samm:io.catenax.industry_core.part_type:2.0.0#PartType, translated from the SAMM-generated JSON Schema; aspect property names and nested structures are kept verbatim.)
  required:
  - id
  - type
  - partTypeInformation
  - globalAssetId
  x-version: 0.0.1
  x-model-tags: Catena-X,Tractus-X,SAMM,IndustryCore,Automotive,Traceability
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/PartType/schema.json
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

#### PartType NGSI-v2 key-values Example

Here is an example of a PartType in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartType:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "PartType",
  "globalAssetId": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "partTypeInformation": {
    "manufacturerPartId": "38049661-08",
    "nameAtManufacturer": "OEM A High Voltage Battery"
  },
  "partSitesInformationAsPlanned": [
    {
      "siteId": "BPNS1234567890ZZ",
      "function": "production",
      "functionValidFrom": "2023-12-11T06:14:55.181Z",
      "functionValidUntil": "2023-12-11T06:14:55.183Z"
    }
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect PartAsPlanned 2.0.0 migrated to industry_core.part_type 2.0.0; the removed 'classification' value 'product' was dropped",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)"
}
```

</details>

#### PartType NGSI-v2 normalized Example

Here is an example of a PartType in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartType:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "PartType",
  "globalAssetId": {
    "type": "Text",
    "value": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c"
  },
  "partTypeInformation": {
    "type": "StructuredValue",
    "value": {
      "manufacturerPartId": "38049661-08",
      "nameAtManufacturer": "OEM A High Voltage Battery"
    }
  },
  "partSitesInformationAsPlanned": {
    "type": "StructuredValue",
    "value": [
      {
        "siteId": "BPNS1234567890ZZ",
        "function": "production",
        "functionValidFrom": "2023-12-11T06:14:55.181Z",
        "functionValidUntil": "2023-12-11T06:14:55.183Z"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect PartAsPlanned 2.0.0 migrated to industry_core.part_type 2.0.0; the removed 'classification' value 'product' was dropped"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  }
}
```

</details>

#### PartType NGSI-LD key-values Example

Here is an example of a PartType in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartType:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "PartType",
  "globalAssetId": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "partTypeInformation": {
    "manufacturerPartId": "38049661-08",
    "nameAtManufacturer": "OEM A High Voltage Battery"
  },
  "partSitesInformationAsPlanned": [
    {
      "siteId": "BPNS1234567890ZZ",
      "function": "production",
      "functionValidFrom": "2023-12-11T06:14:55.181Z",
      "functionValidUntil": "2023-12-11T06:14:55.183Z"
    }
  ],
  "source": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect PartAsPlanned 2.0.0 migrated to industry_core.part_type 2.0.0; the removed 'classification' value 'product' was dropped",
  "dataProvider": "Eclipse Tractus-X (Catena-X reference test data)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/PartType/context.jsonld"
  ]
}
```

</details>

#### PartType NGSI-LD normalized Example

Here is an example of a PartType in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PartType:aad27ddb-43aa-4e42-98c2-01e529ef127c",
  "type": "PartType",
  "globalAssetId": {
    "type": "Property",
    "value": "urn:uuid:aad27ddb-43aa-4e42-98c2-01e529ef127c"
  },
  "partTypeInformation": {
    "type": "Property",
    "value": {
      "manufacturerPartId": "38049661-08",
      "nameAtManufacturer": "OEM A High Voltage Battery"
    }
  },
  "partSitesInformationAsPlanned": {
    "type": "Property",
    "value": [
      {
        "siteId": "BPNS1234567890ZZ",
        "function": "production",
        "functionValidFrom": "2023-12-11T06:14:55.181Z",
        "functionValidUntil": "2023-12-11T06:14:55.183Z"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Eclipse Tractus-X test data set (item-relationship-service local/testing/testdata/CX_Testdata_v.1.7.0_PartType.json, Apache-2.0), aspect PartAsPlanned 2.0.0 migrated to industry_core.part_type 2.0.0; the removed 'classification' value 'product' was dropped"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Eclipse Tractus-X (Catena-X reference test data)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/catena-x-semantic-models/models/PartType/context.jsonld"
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
