<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Collection
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An administrative grouping of entities that are addressed and treated as a unit for some purpose (rec:Collection, RealEstateCore 4.1). The specific collection (Apartment, Campus, Portfolio, Premises, RealEstate, EquipmentCollection, FurnitureCollection) is carried in recClass. Brick collection classes that REC places under Collection are covered by the brick-schema candidate's Collection model.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Collection'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source). Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Not a REC term. Model: [https://schema.org/description](https://schema.org/description)
- `identifiers[object]`: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map&lt;string,string&gt;).
- `customTags[object]`: Map of free-form boolean tags (REC 'customTags', DTDL Map&lt;string,boolean&gt;).
- `customProperties[object]`: Namespaced extension properties: a map from namespace to a map of property name to string value (REC 'customProperties', DTDL Map&lt;string,Map&lt;string,string&gt;&gt;).
- `recClass[uri]`: The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 8 non-deprecated classes in the rec:Collection hierarchy (this class and all its subclasses), all allowed here: Apartment; Campus; Collection; EquipmentCollection; FurnitureCollection; Portfolio; Premises; RealEstate.
- `includes[array]`: Members of this collection (rec:includes). REC constrains the target per subclass: Apartment includes Rooms; Campus, Premises and RealEstate include Architecture (Site/Building/Level/Room/Zone); EquipmentCollection includes Equipment; FurnitureCollection includes Furniture; Portfolio includes anything.
- `documentation[array]`: Documents describing this entity (rec:Document, e.g. manuals, drawings, contracts), as URIs.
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
Collection:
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
      - Collection
      description: NGSI-LD Entity type. It must be equal to 'Collection'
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
    name:
      type: string
      description: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source).
      x-ngsi:
        type: Property
        model: https://schema.org/name
    description:
      type: string
      description: A description of this item. Not a REC term.
      x-ngsi:
        type: Property
        model: https://schema.org/description
    identifiers:
      type: object
      additionalProperties:
        type: string
      description: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map<string,string>).
      x-ngsi:
        type: Property
    customTags:
      type: object
      additionalProperties:
        type: boolean
      description: Map of free-form boolean tags (REC 'customTags', DTDL Map<string,boolean>).
      x-ngsi:
        type: Property
    customProperties:
      type: object
      additionalProperties:
        type: object
        additionalProperties:
          type: string
      description: 'Namespaced extension properties: a map from namespace to a map of property name to string value (REC ''customProperties'', DTDL Map<string,Map<string,string>>).'
      x-ngsi:
        type: Property
    recClass:
      type: string
      format: uri
      enum:
      - https://w3id.org/rec#Apartment
      - https://w3id.org/rec#Campus
      - https://w3id.org/rec#Collection
      - https://w3id.org/rec#EquipmentCollection
      - https://w3id.org/rec#FurnitureCollection
      - https://w3id.org/rec#Portfolio
      - https://w3id.org/rec#Premises
      - https://w3id.org/rec#RealEstate
      description: 'The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 8 non-deprecated classes in the rec:Collection hierarchy (this class and all its subclasses), all allowed here: Apartment; Campus; Collection; EquipmentCollection; FurnitureCollection; Portfolio; Premises; RealEstate.'
      x-ngsi:
        type: Relationship
    includes:
      type: array
      items:
        type: string
        format: uri
      description: 'Members of this collection (rec:includes). REC constrains the target per subclass: Apartment includes Rooms; Campus, Premises and RealEstate include Architecture (Site/Building/Level/Room/Zone); EquipmentCollection includes Equipment; FurnitureCollection includes Furniture; Portfolio includes anything.'
      x-ngsi:
        type: Relationship
    documentation:
      type: array
      items:
        type: string
        format: uri
      description: Documents describing this entity (rec:Document, e.g. manuals, drawings, contracts), as URIs.
      x-ngsi:
        type: Relationship
  type: object
  description: An administrative grouping of entities that are addressed and treated as a unit for some purpose (rec:Collection, RealEstateCore 4.1). The specific collection (Apartment, Campus, Portfolio, Premises, RealEstate, EquipmentCollection, FurnitureCollection) is carried in recClass. Brick collection classes that REC places under Collection are covered by the brick-schema candidate's Collection model.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: RealEstateCore,REC,SmartBuildings,RealEstate
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Collection/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Collection NGSI-v2 key-values Example

Here is an example of a Collection in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:my_apartment",
  "type": "Collection",
  "name": "My apartment",
  "source": "Brick Schema example examples/simple_apartment/apartment.ttl (Brick + RealEstateCore, BSD-3-Clause)",
  "dataProvider": "Brick Schema / RealEstateCore example data",
  "recClass": "https://w3id.org/rec#Apartment",
  "includes": ["urn:ngsi-ld:Room:apartment_bedroom", "urn:ngsi-ld:Room:apartment_kitchen", "urn:ngsi-ld:Room:apartment_living_room"]
}
```

</details>

#### Collection NGSI-v2 normalized Example

Here is an example of a Collection in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:my_apartment",
  "type": "Collection",
  "name": {
    "type": "Text",
    "value": "My apartment"
  },
  "source": {
    "type": "Text",
    "value": "Brick Schema example examples/simple_apartment/apartment.ttl (Brick + RealEstateCore, BSD-3-Clause)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Brick Schema / RealEstateCore example data"
  },
  "recClass": {
    "type": "URL",
    "value": "https://w3id.org/rec#Apartment"
  },
  "includes": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Room:apartment_bedroom",
      "urn:ngsi-ld:Room:apartment_kitchen",
      "urn:ngsi-ld:Room:apartment_living_room"
    ]
  }
}
```

</details>

#### Collection NGSI-LD key-values Example

Here is an example of a Collection in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:my_apartment",
  "type": "Collection",
  "name": "My apartment",
  "source": "Brick Schema example examples/simple_apartment/apartment.ttl (Brick + RealEstateCore, BSD-3-Clause)",
  "dataProvider": "Brick Schema / RealEstateCore example data",
  "recClass": "https://w3id.org/rec#Apartment",
  "includes": [
    "urn:ngsi-ld:Room:apartment_bedroom",
    "urn:ngsi-ld:Room:apartment_kitchen",
    "urn:ngsi-ld:Room:apartment_living_room"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Collection/context.jsonld"
  ]
}
```

</details>

#### Collection NGSI-LD normalized Example

Here is an example of a Collection in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Collection:my_apartment",
  "type": "Collection",
  "name": {
    "type": "Property",
    "value": "My apartment"
  },
  "source": {
    "type": "Property",
    "value": "Brick Schema example examples/simple_apartment/apartment.ttl (Brick + RealEstateCore, BSD-3-Clause)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Brick Schema / RealEstateCore example data"
  },
  "recClass": {
    "type": "Relationship",
    "object": "https://w3id.org/rec#Apartment"
  },
  "includes": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Room:apartment_bedroom",
      "urn:ngsi-ld:Room:apartment_kitchen",
      "urn:ngsi-ld:Room:apartment_living_room"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Collection/context.jsonld"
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
