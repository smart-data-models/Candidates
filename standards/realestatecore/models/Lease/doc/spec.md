<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Lease
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A lease of some leasable object such as a property or a piece of equipment (rec:Lease, an rec:Event, RealEstateCore 4.1; REC gives no definition of its own). Temporal extent comes from start/end.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Lease'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source). Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Not a REC term. Model: [https://schema.org/description](https://schema.org/description)
- `identifiers[object]`: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map&lt;string,string&gt;).
- `customTags[object]`: Map of free-form boolean tags (REC 'customTags', DTDL Map&lt;string,boolean&gt;).
- `customProperties[object]`: Namespaced extension properties: a map from namespace to a map of property name to string value (REC 'customProperties', DTDL Map&lt;string,Map&lt;string,string&gt;&gt;).
- `start[date-time]`: Lease start timestamp (rec:start).
- `end[date-time]`: Lease end timestamp (rec:end).
- `timestamp[date-time]`: Timestamp of the event, for instantaneous events (rec:timestamp).
- `leaseOf[array]`: The object(s) being leased, e.g. a Building, Room, Premises or Asset (SHACL minCount 1).
- `leasee[array]`: The agent(s) leasing the object, i.e. the user/tenant (SHACL minCount 1).
- `leasor[array]`: The agent(s) leasing out the object, i.e. the owner/landlord (SHACL minCount 1).
- `regulatedBy[array]`: Lease contract documents (rec:LeaseContract) regulating the terms of this lease.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `leaseOf`
- `leasee`
- `leasor`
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
Lease:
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
      - Lease
      description: NGSI-LD Entity type. It must be equal to 'Lease'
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
    start:
      type: string
      format: date-time
      description: Lease start timestamp (rec:start).
      x-ngsi:
        type: Property
    end:
      type: string
      format: date-time
      description: Lease end timestamp (rec:end).
      x-ngsi:
        type: Property
    timestamp:
      type: string
      format: date-time
      description: Timestamp of the event, for instantaneous events (rec:timestamp).
      x-ngsi:
        type: Property
    leaseOf:
      type: array
      items:
        type: string
        format: uri
      description: The object(s) being leased, e.g. a Building, Room, Premises or Asset (SHACL minCount 1).
      x-ngsi:
        type: Relationship
    leasee:
      type: array
      items:
        type: string
        format: uri
      description: The agent(s) leasing the object, i.e. the user/tenant (SHACL minCount 1).
      x-ngsi:
        type: Relationship
    leasor:
      type: array
      items:
        type: string
        format: uri
      description: The agent(s) leasing out the object, i.e. the owner/landlord (SHACL minCount 1).
      x-ngsi:
        type: Relationship
    regulatedBy:
      type: array
      items:
        type: string
        format: uri
      description: Lease contract documents (rec:LeaseContract) regulating the terms of this lease.
      x-ngsi:
        type: Relationship
  type: object
  description: A lease of some leasable object such as a property or a piece of equipment (rec:Lease, an rec:Event, RealEstateCore 4.1; REC gives no definition of its own). Temporal extent comes from start/end.
  required:
  - id
  - type
  - leaseOf
  - leasee
  - leasor
  x-version: 0.0.1
  x-model-tags: RealEstateCore,REC,RealEstate,Lease
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Lease/schema.json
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

#### Lease NGSI-v2 key-values Example

Here is an example of a Lease in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lease:example-lease-001",
  "type": "Lease",
  "name": "Office lease, levels 2-3",
  "description": "Synthetic example: no RealEstateCore or Brick example data instantiates a Lease. Values are illustrative.",
  "source": "Synthetic example",
  "dataProvider": "Smart Data Models",
  "start": "2026-01-01T00:00:00Z",
  "end": "2030-12-31T23:59:59Z",
  "leaseOf": ["urn:ngsi-ld:Collection:example-premises-001"],
  "leasee": ["urn:ngsi-ld:Organization:example-tenant-001"],
  "leasor": ["urn:ngsi-ld:Organization:example-company-001"],
  "regulatedBy": ["urn:ngsi-ld:LeaseContract:example-contract-001"]
}
```

</details>

#### Lease NGSI-v2 normalized Example

Here is an example of a Lease in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lease:example-lease-001",
  "type": "Lease",
  "name": {
    "type": "Text",
    "value": "Office lease, levels 2-3"
  },
  "description": {
    "type": "Text",
    "value": "Synthetic example: no RealEstateCore or Brick example data instantiates a Lease. Values are illustrative."
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models"
  },
  "start": {
    "type": "DateTime",
    "value": "2026-01-01T00:00:00Z"
  },
  "end": {
    "type": "DateTime",
    "value": "2030-12-31T23:59:59Z"
  },
  "leaseOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Collection:example-premises-001"
    ]
  },
  "leasee": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Organization:example-tenant-001"
    ]
  },
  "leasor": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Organization:example-company-001"
    ]
  },
  "regulatedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LeaseContract:example-contract-001"
    ]
  }
}
```

</details>

#### Lease NGSI-LD key-values Example

Here is an example of a Lease in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lease:example-lease-001",
  "type": "Lease",
  "name": "Office lease, levels 2-3",
  "description": "Synthetic example: no RealEstateCore or Brick example data instantiates a Lease. Values are illustrative.",
  "source": "Synthetic example",
  "dataProvider": "Smart Data Models",
  "start": "2026-01-01T00:00:00Z",
  "end": "2030-12-31T23:59:59Z",
  "leaseOf": [
    "urn:ngsi-ld:Collection:example-premises-001"
  ],
  "leasee": [
    "urn:ngsi-ld:Organization:example-tenant-001"
  ],
  "leasor": [
    "urn:ngsi-ld:Organization:example-company-001"
  ],
  "regulatedBy": [
    "urn:ngsi-ld:LeaseContract:example-contract-001"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Lease/context.jsonld"
  ]
}
```

</details>

#### Lease NGSI-LD normalized Example

Here is an example of a Lease in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Lease:example-lease-001",
  "type": "Lease",
  "name": {
    "type": "Property",
    "value": "Office lease, levels 2-3"
  },
  "description": {
    "type": "Property",
    "value": "Synthetic example: no RealEstateCore or Brick example data instantiates a Lease. Values are illustrative."
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models"
  },
  "start": {
    "type": "Property",
    "value": "2026-01-01T00:00:00Z"
  },
  "end": {
    "type": "Property",
    "value": "2030-12-31T23:59:59Z"
  },
  "leaseOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Collection:example-premises-001"
    ]
  },
  "leasee": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Organization:example-tenant-001"
    ]
  },
  "leasor": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Organization:example-company-001"
    ]
  },
  "regulatedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LeaseContract:example-contract-001"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Lease/context.jsonld"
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
