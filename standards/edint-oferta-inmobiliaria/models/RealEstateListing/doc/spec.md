<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: RealEstateListing
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A real estate listing representing an offer for a property -- sale, rent, or transfer (edintinm:RealEstateListing). NOTE: the source ontology's own generated ontology.ttl declares this class as subClassOf a class named 'Error1' in an 'org.semanticweb.owlapi/error#' namespace -- an OWL-API tooling artifact from a malformed-axiom placeholder, not a real superclass. Ignored here; not modeled as any kind of inheritance.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'RealEstateListing'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item, derived from the listing's own title (dct:title). Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A human-readable code identifying the listing in the source data (dct:identifier), e.g. 'LIST-003'.
- `propertyType[string]`: The type of real estate property in the listing, from this ontology's own Uso controlled vocabulary (edintinm:propertyType). NOTE: the property's own comment claims it 'reuses the Spanish Cadastre use vocabulary', but the source ontology actually ships its own separate KOS file (kos/inmobiliaria-uso.ttl) with different, Spanish, lowercase-hyphenated values (vivienda, local-comercial, oficina, nave-industrial, solar) -- not the same value set as edint-catastro's own published Uso vocabulary (Residential, Industrial, Offices, ...). Modeled here using this ontology's own actually-published KOS values, not the ones its comment claims to reuse; see standard-metadata.yaml.
- `transactionType[string]`: Type of real estate transaction -- sale, rent, or transfer -- from the TransactionType controlled vocabulary (edintinm:transactionType). Values kept in the source's own Spanish notation (Venta/Alquiler/Traspaso) rather than translated, since that's the actual published vocabulary.
- `isActive[boolean]`: Whether the listing is currently active (edintinm:isActive).
- `refersToCadastralEntity[uri]`: The cadastral entity (edint-catastro's CadastralParcel for land-only sales, or CadastralProperty for built properties) this listing corresponds to (edintinm:refersToCadastralEntity). NOTE: the source ontology's own real example data models the target cadastral entity with an entirely different, informal property shape (a fictional 'catastro:' vocabulary with properties like referenceCatastral/hasAddress/roadName) that does not match edint-catastro's own real, already-translated schema (hasPropertyReference/hasAddress-&gt;callejero:Portal/etc.) -- the example's cadastral-entity shape is not reused here; this Relationship is expected to point at the real edint-catastro CadastralParcel/CadastralProperty entities instead.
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
RealEstateListing:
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
      - RealEstateListing
      description: NGSI-LD Entity type. It must be equal to 'RealEstateListing'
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
      description: Name of this item, derived from the listing's own title (dct:title).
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
      description: A human-readable code identifying the listing in the source data (dct:identifier), e.g. 'LIST-003'.
      x-ngsi:
        type: Property
    propertyType:
      type: string
      enum:
      - vivienda
      - local-comercial
      - oficina
      - nave-industrial
      - solar
      description: 'The type of real estate property in the listing, from this ontology''s own Uso controlled vocabulary (edintinm:propertyType). NOTE: the property''s own comment claims it ''reuses the Spanish Cadastre use vocabulary'', but the source ontology actually ships its own separate KOS file (kos/inmobiliaria-uso.ttl) with different, Spanish, lowercase-hyphenated values (vivienda, local-comercial, oficina, nave-industrial, solar) -- not the same value set as edint-catastro''s own published Uso vocabulary (Residential, Industrial, Offices, ...). Modeled here using this ontology''s own actually-published KOS values, not the ones its comment claims to reuse; see standard-metadata.yaml.'
      x-ngsi:
        type: Property
    transactionType:
      type: string
      enum:
      - Venta
      - Alquiler
      - Traspaso
      description: Type of real estate transaction -- sale, rent, or transfer -- from the TransactionType controlled vocabulary (edintinm:transactionType). Values kept in the source's own Spanish notation (Venta/Alquiler/Traspaso) rather than translated, since that's the actual published vocabulary.
      x-ngsi:
        type: Property
    isActive:
      type: boolean
      description: Whether the listing is currently active (edintinm:isActive).
      x-ngsi:
        type: Property
    refersToCadastralEntity:
      type: string
      format: uri
      description: 'The cadastral entity (edint-catastro''s CadastralParcel for land-only sales, or CadastralProperty for built properties) this listing corresponds to (edintinm:refersToCadastralEntity). NOTE: the source ontology''s own real example data models the target cadastral entity with an entirely different, informal property shape (a fictional ''catastro:'' vocabulary with properties like referenceCatastral/hasAddress/roadName) that does not match edint-catastro''s own real, already-translated schema (hasPropertyReference/hasAddress->callejero:Portal/etc.) -- the example''s cadastral-entity shape is not reused here; this Relationship is expected to point at the real edint-catastro CadastralParcel/CadastralProperty entities instead.'
      x-ngsi:
        type: Relationship
  type: object
  description: 'A real estate listing representing an offer for a property -- sale, rent, or transfer (edintinm:RealEstateListing). NOTE: the source ontology''s own generated ontology.ttl declares this class as subClassOf a class named ''Error1'' in an ''org.semanticweb.owlapi/error#'' namespace -- an OWL-API tooling artifact from a malformed-axiom placeholder, not a real superclass. Ignored here; not modeled as any kind of inheritance.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-oferta-inmobiliaria/models/RealEstateListing/schema.json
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

#### RealEstateListing NGSI-v2 key-values Example

Here is an example of a RealEstateListing in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RealEstateListing:LIST-003",
  "type": "RealEstateListing",
  "name": "Family dwelling for sale in Valencia",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-oferta-inmobiliaria",
  "identifier": "LIST-003",
  "propertyType": "vivienda",
  "transactionType": "Venta",
  "isActive": true
}
```

</details>

#### RealEstateListing NGSI-v2 normalized Example

Here is an example of a RealEstateListing in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RealEstateListing:LIST-003",
  "type": "RealEstateListing",
  "name": {
    "type": "Text",
    "value": "Family dwelling for sale in Valencia"
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-oferta-inmobiliaria"
  },
  "identifier": {
    "type": "Text",
    "value": "LIST-003"
  },
  "propertyType": {
    "type": "Text",
    "value": "vivienda"
  },
  "transactionType": {
    "type": "Text",
    "value": "Venta"
  },
  "isActive": {
    "type": "Boolean",
    "value": true
  }
}
```

</details>

#### RealEstateListing NGSI-LD key-values Example

Here is an example of a RealEstateListing in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RealEstateListing:LIST-003",
  "type": "RealEstateListing",
  "name": "Family dwelling for sale in Valencia",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-oferta-inmobiliaria",
  "identifier": "LIST-003",
  "propertyType": "vivienda",
  "transactionType": "Venta",
  "isActive": true,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-oferta-inmobiliaria/models/RealEstateListing/context.jsonld"
  ]
}
```

</details>

#### RealEstateListing NGSI-LD normalized Example

Here is an example of a RealEstateListing in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:RealEstateListing:LIST-003",
  "type": "RealEstateListing",
  "name": {
    "type": "Property",
    "value": "Family dwelling for sale in Valencia"
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-oferta-inmobiliaria"
  },
  "identifier": {
    "type": "Property",
    "value": "LIST-003"
  },
  "propertyType": {
    "type": "Property",
    "value": "vivienda"
  },
  "transactionType": {
    "type": "Property",
    "value": "Venta"
  },
  "isActive": {
    "type": "Property",
    "value": true
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-oferta-inmobiliaria/models/RealEstateListing/context.jsonld"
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
