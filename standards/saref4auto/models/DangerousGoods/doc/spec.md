<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DangerousGoods
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Kind of dangerous goods being carried by a heavy vehicle (s4auto:DangerousGoods). Narrower kinds are defined per the `class`/`division` definitions of part II, chapter 2.1.1.1 of the European Agreement concerning the International Carriage of Dangerous Goods by Road (ADR).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DangerousGoods'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `dangerousGoodsKind[string]`: Kind of dangerous goods carried (s4auto:DangerousGoods_*).
- `dangerousGoodsCompany[string]`: Company that manages the transportation of the dangerous goods (s4auto:hasDangerousGoodsCompany).
- `dangerousGoodsPhone[string]`: Contact phone number of the assistance service in case of incident or accident, as a tel: URI per RFC 3966 (s4auto:hasDangerousGoodsPhone).
- `dangerousGoodsUnNumber[integer]`: UN number identifying the substance, per the UN Recommendations on the Transport of Dangerous Goods - Model Regulations (s4auto:hasDangerousGoodsUnNumber).
- `dangerousGoodsEmergencyActionCode[string]`: Physical signage placard code on the vehicle informing how an emergency service should deal with an incident (s4auto:hasDangerousGoodsEmergencyActionCode).
- `elevatedTemperature[boolean]`: TRUE if the carried dangerous goods are transported at high temperature (s4auto:ElevatedTemperature).
- `tunnelsRestricted[boolean]`: TRUE if the heavy vehicle carrying the dangerous goods is restricted from entering tunnels (s4auto:TunnelsRestricted).
- `limitedQuantity[boolean]`: TRUE if the carried dangerous goods are packed with limited quantity (s4auto:LimitedQuantity).
- `carriedByVehicle[uri]`: The Vehicle carrying these dangerous goods (inverse of s4auto:Vehicle saref:consistsOf DangerousGoods).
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
DangerousGoods:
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
      - DangerousGoods
      description: NGSI-LD Entity type. It must be equal to 'DangerousGoods'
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
    dangerousGoodsKind:
      type: string
      enum:
      - corrosiveSubstances
      - explosives1
      - explosives2
      - explosives3
      - explosives4
      - explosives5
      - explosives6
      - flammableGases
      - flammableLiquids
      - flammableSolids
      - infectiousSubstances
      - miscellaneousDangerousSubstances
      - nonFlammableGases
      - organicPeroxides
      - oxidizingSubstances
      - radioactiveMaterial
      - substancesEmittingFlammableGasesUponContactWithWater
      - substancesLiableToSpontaneousCombustion
      - toxicGases
      - toxicSubstances
      description: Kind of dangerous goods carried (s4auto:DangerousGoods_*).
      x-ngsi:
        type: Property
    dangerousGoodsCompany:
      type: string
      description: Company that manages the transportation of the dangerous goods (s4auto:hasDangerousGoodsCompany).
      x-ngsi:
        type: Property
    dangerousGoodsPhone:
      type: string
      description: 'Contact phone number of the assistance service in case of incident or accident, as a tel: URI per RFC 3966 (s4auto:hasDangerousGoodsPhone).'
      x-ngsi:
        type: Property
    dangerousGoodsUnNumber:
      type: integer
      description: UN number identifying the substance, per the UN Recommendations on the Transport of Dangerous Goods - Model Regulations (s4auto:hasDangerousGoodsUnNumber).
      x-ngsi:
        type: Property
    dangerousGoodsEmergencyActionCode:
      type: string
      description: Physical signage placard code on the vehicle informing how an emergency service should deal with an incident (s4auto:hasDangerousGoodsEmergencyActionCode).
      x-ngsi:
        type: Property
    elevatedTemperature:
      type: boolean
      description: TRUE if the carried dangerous goods are transported at high temperature (s4auto:ElevatedTemperature).
      x-ngsi:
        type: Property
    tunnelsRestricted:
      type: boolean
      description: TRUE if the heavy vehicle carrying the dangerous goods is restricted from entering tunnels (s4auto:TunnelsRestricted).
      x-ngsi:
        type: Property
    limitedQuantity:
      type: boolean
      description: TRUE if the carried dangerous goods are packed with limited quantity (s4auto:LimitedQuantity).
      x-ngsi:
        type: Property
    carriedByVehicle:
      type: string
      format: uri
      description: The Vehicle carrying these dangerous goods (inverse of s4auto:Vehicle saref:consistsOf DangerousGoods).
      x-ngsi:
        type: Relationship
  type: object
  description: Kind of dangerous goods being carried by a heavy vehicle (s4auto:DangerousGoods). Narrower kinds are defined per the `class`/`division` definitions of part II, chapter 2.1.1.1 of the European Agreement concerning the International Carriage of Dangerous Goods by Road (ADR).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AUTO,Transportation,ConnectedAndAutomatedVehicles,ITS
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/DangerousGoods/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4auto
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### DangerousGoods NGSI-v2 key-values Example

Here is an example of a DangerousGoods in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DangerousGoods:example001",
  "type": "DangerousGoods",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "dangerousGoodsKind": "flammableLiquids",
  "dangerousGoodsCompany": "PetroTrans S.A.",
  "dangerousGoodsPhone": "tel:+34900100200",
  "dangerousGoodsUnNumber": 1203,
  "dangerousGoodsEmergencyActionCode": "3YE",
  "elevatedTemperature": false,
  "tunnelsRestricted": true,
  "limitedQuantity": false,
  "carriedByVehicle": "urn:ngsi-ld:Vehicle:barcelona-truck-001"
}
```

</details>

#### DangerousGoods NGSI-v2 normalized Example

Here is an example of a DangerousGoods in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DangerousGoods:example001",
  "type": "DangerousGoods",
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "dangerousGoodsKind": {
    "type": "Text",
    "value": "flammableLiquids"
  },
  "dangerousGoodsCompany": {
    "type": "Text",
    "value": "PetroTrans S.A."
  },
  "dangerousGoodsPhone": {
    "type": "Text",
    "value": "tel:+34900100200"
  },
  "dangerousGoodsUnNumber": {
    "type": "Number",
    "value": 1203
  },
  "dangerousGoodsEmergencyActionCode": {
    "type": "Text",
    "value": "3YE"
  },
  "elevatedTemperature": {
    "type": "Boolean",
    "value": false
  },
  "tunnelsRestricted": {
    "type": "Boolean",
    "value": true
  },
  "limitedQuantity": {
    "type": "Boolean",
    "value": false
  },
  "carriedByVehicle": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:barcelona-truck-001"
  }
}
```

</details>

#### DangerousGoods NGSI-LD key-values Example

Here is an example of a DangerousGoods in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DangerousGoods:example001",
  "type": "DangerousGoods",
  "source": "https://saref.etsi.org/saref4auto/v2.1.1/",
  "dangerousGoodsKind": "flammableLiquids",
  "dangerousGoodsCompany": "PetroTrans S.A.",
  "dangerousGoodsPhone": "tel:+34900100200",
  "dangerousGoodsUnNumber": 1203,
  "dangerousGoodsEmergencyActionCode": "3YE",
  "elevatedTemperature": false,
  "tunnelsRestricted": true,
  "limitedQuantity": false,
  "carriedByVehicle": "urn:ngsi-ld:Vehicle:barcelona-truck-001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/DangerousGoods/context.jsonld"
  ]
}
```

</details>

#### DangerousGoods NGSI-LD normalized Example

Here is an example of a DangerousGoods in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DangerousGoods:example001",
  "type": "DangerousGoods",
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4auto/v2.1.1/"
  },
  "dangerousGoodsKind": {
    "type": "Property",
    "value": "flammableLiquids"
  },
  "dangerousGoodsCompany": {
    "type": "Property",
    "value": "PetroTrans S.A."
  },
  "dangerousGoodsPhone": {
    "type": "Property",
    "value": "tel:+34900100200"
  },
  "dangerousGoodsUnNumber": {
    "type": "Property",
    "value": 1203
  },
  "dangerousGoodsEmergencyActionCode": {
    "type": "Property",
    "value": "3YE"
  },
  "elevatedTemperature": {
    "type": "Property",
    "value": false
  },
  "tunnelsRestricted": {
    "type": "Property",
    "value": true
  },
  "limitedQuantity": {
    "type": "Property",
    "value": false
  },
  "carriedByVehicle": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:barcelona-truck-001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4auto/models/DangerousGoods/context.jsonld"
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
