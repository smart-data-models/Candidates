<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: BillPresentationMedia
=============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A mean of communicating a bill, supported by the associated bill format. For example, post mail, email, web page. (TM Forum TMF666 Account Management 5.0.0, OpenAPI component BillPresentationMedia; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:BillPresentationMedia:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'BillPresentationMedia'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'BillPresentationMedia' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillPresentationMedia:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `name[string]`: A short descriptive name. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillPresentationMedia/properties/name](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillPresentationMedia/properties/name)
- `description[string]`: An explanatory text describing this bill presentation media. Model: [https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillPresentationMedia/properties/description](https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillPresentationMedia/properties/description)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfType`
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
BillPresentationMedia:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:BillPresentationMedia:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - BillPresentationMedia
      description: NGSI-LD Entity type. It must be equal to 'BillPresentationMedia'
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
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''BillPresentationMedia'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:BillPresentationMedia:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    name:
      type: string
      description: A short descriptive name
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillPresentationMedia/properties/name
    description:
      type: string
      description: An explanatory text describing this bill presentation media
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF666_AccountManagement/blob/v5.0.0/TMF666-Account_Management-v5.0.0.oas.yaml#/components/schemas/BillPresentationMedia/properties/description
  type: object
  description: A mean of communicating a bill, supported by the associated bill format. For example, post mail, email, web page. (TM Forum TMF666 Account Management 5.0.0, OpenAPI component BillPresentationMedia; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillPresentationMedia/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### BillPresentationMedia NGSI-v2 key-values Example

Here is an example of a BillPresentationMedia in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillPresentationMedia:4506",
  "type": "BillPresentationMedia",
  "tmfType": "BillPresentationMedia",
  "description": "This bill presentation media ...",
  "tmfId": "4506",
  "name": "Electronic",
  "source": "Adapted from the example payload 'BillPresentationMedia_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### BillPresentationMedia NGSI-v2 normalized Example

Here is an example of a BillPresentationMedia in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillPresentationMedia:4506",
  "type": "BillPresentationMedia",
  "tmfType": {
    "type": "Text",
    "value": "BillPresentationMedia"
  },
  "description": {
    "type": "Text",
    "value": "This bill presentation media ..."
  },
  "tmfId": {
    "type": "Text",
    "value": "4506"
  },
  "name": {
    "type": "Text",
    "value": "Electronic"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'BillPresentationMedia_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### BillPresentationMedia NGSI-LD key-values Example

Here is an example of a BillPresentationMedia in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillPresentationMedia:4506",
  "type": "BillPresentationMedia",
  "tmfType": "BillPresentationMedia",
  "description": "This bill presentation media ...",
  "tmfId": "4506",
  "name": "Electronic",
  "source": "Adapted from the example payload 'BillPresentationMedia_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillPresentationMedia/context.jsonld"
  ]
}
```

</details>

#### BillPresentationMedia NGSI-LD normalized Example

Here is an example of a BillPresentationMedia in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:BillPresentationMedia:4506",
  "type": "BillPresentationMedia",
  "tmfType": {
    "type": "Property",
    "value": "BillPresentationMedia"
  },
  "description": {
    "type": "Property",
    "value": "This bill presentation media ..."
  },
  "tmfId": {
    "type": "Property",
    "value": "4506"
  },
  "name": {
    "type": "Property",
    "value": "Electronic"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'BillPresentationMedia_retrieve_example_response' of the TMF666 Account Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/BillPresentationMedia/context.jsonld"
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
