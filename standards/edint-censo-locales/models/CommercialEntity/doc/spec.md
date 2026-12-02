<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CommercialEntity
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A person and/or organization that carries out an economic activity and is assigned the permit of a commercial space (edintcom:CommercialEntity).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CommercialEntity'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the entity in the source data (dct:identifier), e.g. 'ENT-0001'.
- `legalName[string]`: The entity's legal (company) name. Model: [https://schema.org/legalName](https://schema.org/legalName)
- `url[uri]`: The entity's own website, if any. Model: [https://schema.org/url](https://schema.org/url)
- `hasCNAECode[uri]`: Reference to a concept of Spain's official CNAE-2025 economic activity classification (edintcom:hasCNAECode).
- `hasIAECode[uri]`: Reference to a concept of Spain's official IAE (Impuesto de Actividades Económicas) tax classification (edintcom:hasIAECode).
- `usesSpace[uri]`: The CommercialSpace this entity uses (edintcom:usesSpace).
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
CommercialEntity:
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
      - CommercialEntity
      description: NGSI-LD Entity type. It must be equal to 'CommercialEntity'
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
      description: A human-readable code identifying the entity in the source data (dct:identifier), e.g. 'ENT-0001'.
      x-ngsi:
        type: Property
    legalName:
      type: string
      description: The entity's legal (company) name.
      x-ngsi:
        type: Property
        model: https://schema.org/legalName
    url:
      type: string
      format: uri
      description: The entity's own website, if any.
      x-ngsi:
        type: Property
        model: https://schema.org/url
    hasCNAECode:
      type: string
      format: uri
      description: Reference to a concept of Spain's official CNAE-2025 economic activity classification (edintcom:hasCNAECode).
      x-ngsi:
        type: Relationship
    hasIAECode:
      type: string
      format: uri
      description: Reference to a concept of Spain's official IAE (Impuesto de Actividades Económicas) tax classification (edintcom:hasIAECode).
      x-ngsi:
        type: Relationship
    usesSpace:
      type: string
      format: uri
      description: The CommercialSpace this entity uses (edintcom:usesSpace).
      x-ngsi:
        type: Relationship
  type: object
  description: A person and/or organization that carries out an economic activity and is assigned the permit of a commercial space (edintcom:CommercialEntity).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/CommercialEntity/schema.json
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

#### CommercialEntity NGSI-v2 key-values Example

Here is an example of a CommercialEntity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEntity:ENT-0001",
  "type": "CommercialEntity",
  "name": "Cafetería Chamberí S.L.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "ENT-0001",
  "legalName": "Cafetería Chamberí S.L.",
  "url": "https://mercadodechamberi.es",
  "hasCNAECode": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000",
  "hasIAECode": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1",
  "usesSpace": "urn:ngsi-ld:CommercialSpace:COM-0001"
}
```

</details>

#### CommercialEntity NGSI-v2 normalized Example

Here is an example of a CommercialEntity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEntity:ENT-0001",
  "type": "CommercialEntity",
  "name": {
    "type": "Text",
    "value": "Cafetería Chamberí S.L."
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Text",
    "value": "ENT-0001"
  },
  "legalName": {
    "type": "Text",
    "value": "Cafetería Chamberí S.L."
  },
  "url": {
    "type": "URL",
    "value": "https://mercadodechamberi.es"
  },
  "hasCNAECode": {
    "type": "URL",
    "value": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000"
  },
  "hasIAECode": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1"
  },
  "usesSpace": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommercialSpace:COM-0001"
  }
}
```

</details>

#### CommercialEntity NGSI-LD key-values Example

Here is an example of a CommercialEntity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEntity:ENT-0001",
  "type": "CommercialEntity",
  "name": "Cafetería Chamberí S.L.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales",
  "identifier": "ENT-0001",
  "legalName": "Cafetería Chamberí S.L.",
  "url": "https://mercadodechamberi.es",
  "hasCNAECode": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000",
  "hasIAECode": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1",
  "usesSpace": "urn:ngsi-ld:CommercialSpace:COM-0001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/CommercialEntity/context.jsonld"
  ]
}
```

</details>

#### CommercialEntity NGSI-LD normalized Example

Here is an example of a CommercialEntity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CommercialEntity:ENT-0001",
  "type": "CommercialEntity",
  "name": {
    "type": "Property",
    "value": "Cafetería Chamberí S.L."
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-censo-locales"
  },
  "identifier": {
    "type": "Property",
    "value": "ENT-0001"
  },
  "legalName": {
    "type": "Property",
    "value": "Cafetería Chamberí S.L."
  },
  "url": {
    "type": "Relationship",
    "object": "https://mercadodechamberi.es"
  },
  "hasCNAECode": {
    "type": "Relationship",
    "object": "http://lod.ine.es/kos/cnae/CNAE-2025/6/563000"
  },
  "hasIAECode": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/iae/3/673.1"
  },
  "usesSpace": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommercialSpace:COM-0001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-censo-locales/models/CommercialEntity/context.jsonld"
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
