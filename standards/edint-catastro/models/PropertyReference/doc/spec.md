<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PropertyReference
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Reference identifying a cadastral property: the parcel reference plus the property reference with check digit, e.g. TF8006N0001HZ (edintcat:PropertyReference, subclass of the abstract edintcat:CadastralReference).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PropertyReference'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `parcelReference[string]`: The parcel reference part (edintcat:parcelReference). NOTE: the source ontology declares this property's rdfs:domain as ParcelReference only, but its own real example data uses it on PropertyReference too (both parts together identify a property); included here per that real usage.
- `propertyReference[string]`: The property reference part including check digit, e.g. '0001UO' (edintcat:propertyReference).
- `propertyReferenceFor[uri]`: The CadastralProperty this reference identifies (edintcat:propertyReferenceFor).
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
PropertyReference:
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
      - PropertyReference
      description: NGSI-LD Entity type. It must be equal to 'PropertyReference'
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
    parcelReference:
      type: string
      description: 'The parcel reference part (edintcat:parcelReference). NOTE: the source ontology declares this property''s rdfs:domain as ParcelReference only, but its own real example data uses it on PropertyReference too (both parts together identify a property); included here per that real usage.'
      x-ngsi:
        type: Property
    propertyReference:
      type: string
      description: The property reference part including check digit, e.g. '0001UO' (edintcat:propertyReference).
      x-ngsi:
        type: Property
    propertyReferenceFor:
      type: string
      format: uri
      description: The CadastralProperty this reference identifies (edintcat:propertyReferenceFor).
      x-ngsi:
        type: Relationship
  type: object
  description: 'Reference identifying a cadastral property: the parcel reference plus the property reference with check digit, e.g. TF8006N0001HZ (edintcat:PropertyReference, subclass of the abstract edintcat:CadastralReference).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/PropertyReference/schema.json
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

#### PropertyReference NGSI-v2 key-values Example

Here is an example of a PropertyReference in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO",
  "type": "PropertyReference",
  "source": "https://www.sedecatastro.gob.es",
  "parcelReference": "8942103VK2793",
  "propertyReference": "0001UO",
  "propertyReferenceFor": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
}
```

</details>

#### PropertyReference NGSI-v2 normalized Example

Here is an example of a PropertyReference in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO",
  "type": "PropertyReference",
  "source": {
    "type": "URL",
    "value": "https://www.sedecatastro.gob.es"
  },
  "parcelReference": {
    "type": "Text",
    "value": "8942103VK2793"
  },
  "propertyReference": {
    "type": "Text",
    "value": "0001UO"
  },
  "propertyReferenceFor": {
    "type": "URL",
    "value": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
  }
}
```

</details>

#### PropertyReference NGSI-LD key-values Example

Here is an example of a PropertyReference in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO",
  "type": "PropertyReference",
  "source": "https://www.sedecatastro.gob.es",
  "parcelReference": "8942103VK2793",
  "propertyReference": "0001UO",
  "propertyReferenceFor": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/PropertyReference/context.jsonld"
  ]
}
```

</details>

#### PropertyReference NGSI-LD normalized Example

Here is an example of a PropertyReference in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PropertyReference:8942103VK2793S0001UO",
  "type": "PropertyReference",
  "source": {
    "type": "Relationship",
    "object": "https://www.sedecatastro.gob.es"
  },
  "parcelReference": {
    "type": "Property",
    "value": "8942103VK2793"
  },
  "propertyReference": {
    "type": "Property",
    "value": "0001UO"
  },
  "propertyReferenceFor": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CadastralProperty:8942103VK2793S0001UO"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-catastro/models/PropertyReference/context.jsonld"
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
