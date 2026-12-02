<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Permit
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The license/authorization of a commercial space, terrace or economic activity (edintcom:Permit). NOTE: unrelated to, and a distinct concept from, edint-censo-vehiculos's own 'Permit' entity (vehicle circulation/parking permits) -- same entity type NAME, entirely different meaning; a genuine type collision, not resolved here. See standard-metadata.yaml.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Permit'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the permit in the source data (dct:identifier), e.g. 'LIC-CAF-0001'.
- `fileCode[string]`: The administrative file/case code of the permit, e.g. '2021/EXP/45872' (edintcom:fileCode).
- `issuedTo[uri]`: The CommercialEntity this permit is issued to (edintcom:issuedTo).
- `appliedTo[uri]`: The CommercialSpace or Terrace this permit applies to (edintcom:appliedTo).
- `hasCommercialPermitType[string]`: The type of commercial permit, from the CommercialPermitType controlled vocabulary (edintcom:hasCommercialPermitType), e.g. APAL (opening/activity license).
- `hasCommercialPermitStatus[string]`: The permit's current status, from the CommercialPermitStatus controlled vocabulary (edintcom:hasCommercialPermitStatus).
- `hasCNAECode[uri]`: Reference to a concept of Spain's official CNAE-2025 economic activity classification (edintcom:hasCNAECode).
- `hasIAECode[uri]`: Reference to a concept of Spain's official IAE tax classification (edintcom:hasIAECode).
- `startDate[date-time]`: The date the permit becomes effective (schema:startDate). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `endDate[date-time]`: The date the permit expires, if applicable (schema:endDate). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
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
Permit:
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
      - Permit
      description: NGSI-LD Entity type. It must be equal to 'Permit'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    identifier:
      type: string
      description: A human-readable code identifying the permit in the source data (dct:identifier), e.g. 'LIC-CAF-0001'.
      x-ngsi:
        type: Property
    fileCode:
      type: string
      description: The administrative file/case code of the permit, e.g. '2021/EXP/45872' (edintcom:fileCode).
      x-ngsi:
        type: Property
    issuedTo:
      type: string
      format: uri
      description: The CommercialEntity this permit is issued to (edintcom:issuedTo).
      x-ngsi:
        type: Relationship
    appliedTo:
      type: string
      format: uri
      description: The CommercialSpace or Terrace this permit applies to (edintcom:appliedTo).
      x-ngsi:
        type: Relationship
    hasCommercialPermitType:
      type: string
      enum:
      - APAL
      - DRAACT
      - DRAESP
      - CAMTI
      - CAMTC
      - DRVUT
      description: The type of commercial permit, from the CommercialPermitType controlled vocabulary (edintcom:hasCommercialPermitType), e.g. APAL (opening/activity license).
      x-ngsi:
        type: Property
    hasCommercialPermitStatus:
      type: string
      enum:
      - Granted
      - Denied
      - InProcess
      - Expired
      description: The permit's current status, from the CommercialPermitStatus controlled vocabulary (edintcom:hasCommercialPermitStatus).
      x-ngsi:
        type: Property
    hasCNAECode:
      type: string
      format: uri
      description: Reference to a concept of Spain's official CNAE-2025 economic activity classification (edintcom:hasCNAECode).
      x-ngsi:
        type: Relationship
    hasIAECode:
      type: string
      format: uri
      description: Reference to a concept of Spain's official IAE tax classification (edintcom:hasIAECode).
      x-ngsi:
        type: Relationship
    startDate:
      type: string
      format: date-time
      description: The date the permit becomes effective (schema:startDate).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    endDate:
      type: string
      format: date-time
      description: The date the permit expires, if applicable (schema:endDate).
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
  type: object
  description: 'The license/authorization of a commercial space, terrace or economic activity (edintcom:Permit). NOTE: unrelated to, and a distinct concept from, edint-censo-vehiculos''s own ''Permit'' entity (vehicle circulation/parking permits) -- same entity type NAME, entirely different meaning; a genuine type collision, not resolved here. See standard-metadata.yaml.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/Permit/schema.json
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

#### Permit NGSI-v2 key-values Example

Here is an example of a Permit in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:LIC-CAF-0001",
  "type": "Permit",
  "name": "Licencia de actividad Cafetería Chamberí",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "LIC-CAF-0001",
  "fileCode": "2021/EXP/45872",
  "issuedTo": "urn:ngsi-ld:CommercialEntity:ENT-0001",
  "appliedTo": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "hasCommercialPermitType": "APAL",
  "hasCommercialPermitStatus": "Granted",
  "hasCNAECode": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000",
  "hasIAECode": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1",
  "startDate": "2021-05-14T00:00:00Z"
}
```

</details>

#### Permit NGSI-v2 normalized Example

Here is an example of a Permit in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:LIC-CAF-0001",
  "type": "Permit",
  "name": {
    "type": "Text",
    "value": "Licencia de actividad Cafetería Chamberí"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Text",
    "value": "LIC-CAF-0001"
  },
  "fileCode": {
    "type": "Text",
    "value": "2021/EXP/45872"
  },
  "issuedTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommercialEntity:ENT-0001"
  },
  "appliedTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommercialSpace:COM-0001"
  },
  "hasCommercialPermitType": {
    "type": "Text",
    "value": "APAL"
  },
  "hasCommercialPermitStatus": {
    "type": "Text",
    "value": "Granted"
  },
  "hasCNAECode": {
    "type": "URL",
    "value": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000"
  },
  "hasIAECode": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2021-05-14T00:00:00Z"
  }
}
```

</details>

#### Permit NGSI-LD key-values Example

Here is an example of a Permit in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:LIC-CAF-0001",
  "type": "Permit",
  "name": "Licencia de actividad Cafetería Chamberí",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "LIC-CAF-0001",
  "fileCode": "2021/EXP/45872",
  "issuedTo": "urn:ngsi-ld:CommercialEntity:ENT-0001",
  "appliedTo": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "hasCommercialPermitType": "APAL",
  "hasCommercialPermitStatus": "Granted",
  "hasCNAECode": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000",
  "hasIAECode": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1",
  "startDate": "2021-05-14T00:00:00Z",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/Permit/context.jsonld"
  ]
}
```

</details>

#### Permit NGSI-LD normalized Example

Here is an example of a Permit in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Permit:LIC-CAF-0001",
  "type": "Permit",
  "name": {
    "type": "Property",
    "value": "Licencia de actividad Cafetería Chamberí"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Property",
    "value": "LIC-CAF-0001"
  },
  "fileCode": {
    "type": "Property",
    "value": "2021/EXP/45872"
  },
  "issuedTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommercialEntity:ENT-0001"
  },
  "appliedTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommercialSpace:COM-0001"
  },
  "hasCommercialPermitType": {
    "type": "Property",
    "value": "APAL"
  },
  "hasCommercialPermitStatus": {
    "type": "Property",
    "value": "Granted"
  },
  "hasCNAECode": {
    "type": "Relationship",
    "object": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000"
  },
  "hasIAECode": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1"
  },
  "startDate": {
    "type": "Property",
    "value": "2021-05-14T00:00:00Z"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/Permit/context.jsonld"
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
