<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Organization
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An organization of any sort (e.g., a business, association, project, consortium, tribe, etc.) (rec:Organization, RealEstateCore 4.1, definition verbatim). Company and Department are carried in recClass.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Organization'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source). Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Not a REC term. Model: [https://schema.org/description](https://schema.org/description)
- `identifiers[object]`: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map&lt;string,string&gt;).
- `customTags[object]`: Map of free-form boolean tags (REC 'customTags', DTDL Map&lt;string,boolean&gt;).
- `customProperties[object]`: Namespaced extension properties: a map from namespace to a map of property name to string value (REC 'customProperties', DTDL Map&lt;string,Map&lt;string,string&gt;&gt;).
- `recClass[uri]`: The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 3 non-deprecated classes in the rec:Organization hierarchy (this class and all its subclasses), all allowed here: Company; Department; Organization.
- `logo[uri]`: URL of an image/logo that represents the organization (rec:logo).
- `hasMember[array]`: Agents (Persons or Organizations) that are members of this organization. Membership, not componency.
- `hasPart[array]`: Organizational parts, e.g. departments of a corporation.
- `isPartOf[array]`: Organizations this organization is a part of (componency, e.g. a department of a company).
- `memberOf[array]`: Organizations this organization is a member of (rec:memberOf, new in REC 4.1; replaces the deprecated isMemberOf, which is not included here).
- `owns[array]`: Things owned by this organization, e.g. Buildings, Assets, other Organizations (rec:owns).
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
Organization:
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
      - Organization
      description: NGSI-LD Entity type. It must be equal to 'Organization'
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
      - https://w3id.org/rec#Company
      - https://w3id.org/rec#Department
      - https://w3id.org/rec#Organization
      description: 'The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 3 non-deprecated classes in the rec:Organization hierarchy (this class and all its subclasses), all allowed here: Company; Department; Organization.'
      x-ngsi:
        type: Relationship
    logo:
      type: string
      format: uri
      description: URL of an image/logo that represents the organization (rec:logo).
      x-ngsi:
        type: Property
    hasMember:
      type: array
      items:
        type: string
        format: uri
      description: Agents (Persons or Organizations) that are members of this organization. Membership, not componency.
      x-ngsi:
        type: Relationship
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: Organizational parts, e.g. departments of a corporation.
      x-ngsi:
        type: Relationship
    isPartOf:
      type: array
      items:
        type: string
        format: uri
      description: Organizations this organization is a part of (componency, e.g. a department of a company).
      x-ngsi:
        type: Relationship
    memberOf:
      type: array
      items:
        type: string
        format: uri
      description: Organizations this organization is a member of (rec:memberOf, new in REC 4.1; replaces the deprecated isMemberOf, which is not included here).
      x-ngsi:
        type: Relationship
    owns:
      type: array
      items:
        type: string
        format: uri
      description: Things owned by this organization, e.g. Buildings, Assets, other Organizations (rec:owns).
      x-ngsi:
        type: Relationship
  type: object
  description: An organization of any sort (e.g., a business, association, project, consortium, tribe, etc.) (rec:Organization, RealEstateCore 4.1, definition verbatim). Company and Department are carried in recClass.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: RealEstateCore,REC,Organization
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Organization/schema.json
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

#### Organization NGSI-v2 key-values Example

Here is an example of a Organization in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:example-company-001",
  "type": "Organization",
  "name": "Example Property Management Ltd.",
  "description": "Synthetic example: no RealEstateCore or Brick example data instantiates an Organization. Values are illustrative.",
  "source": "Synthetic example",
  "dataProvider": "Smart Data Models",
  "recClass": "https://w3id.org/rec#Company",
  "identifiers": {
    "vatNumber": "XX000000000"
  },
  "hasPart": ["urn:ngsi-ld:Organization:example-department-001"],
  "owns": ["urn:ngsi-ld:Building:example-building-001"]
}
```

</details>

#### Organization NGSI-v2 normalized Example

Here is an example of a Organization in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:example-company-001",
  "type": "Organization",
  "name": {
    "type": "Text",
    "value": "Example Property Management Ltd."
  },
  "description": {
    "type": "Text",
    "value": "Synthetic example: no RealEstateCore or Brick example data instantiates an Organization. Values are illustrative."
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models"
  },
  "recClass": {
    "type": "URL",
    "value": "https://w3id.org/rec#Company"
  },
  "identifiers": {
    "type": "StructuredValue",
    "value": {
      "vatNumber": "XX000000000"
    }
  },
  "hasPart": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Organization:example-department-001"
    ]
  },
  "owns": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Building:example-building-001"
    ]
  }
}
```

</details>

#### Organization NGSI-LD key-values Example

Here is an example of a Organization in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:example-company-001",
  "type": "Organization",
  "name": "Example Property Management Ltd.",
  "description": "Synthetic example: no RealEstateCore or Brick example data instantiates an Organization. Values are illustrative.",
  "source": "Synthetic example",
  "dataProvider": "Smart Data Models",
  "recClass": "https://w3id.org/rec#Company",
  "identifiers": {
    "vatNumber": "XX000000000"
  },
  "hasPart": [
    "urn:ngsi-ld:Organization:example-department-001"
  ],
  "owns": [
    "urn:ngsi-ld:Building:example-building-001"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Organization/context.jsonld"
  ]
}
```

</details>

#### Organization NGSI-LD normalized Example

Here is an example of a Organization in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:example-company-001",
  "type": "Organization",
  "name": {
    "type": "Property",
    "value": "Example Property Management Ltd."
  },
  "description": {
    "type": "Property",
    "value": "Synthetic example: no RealEstateCore or Brick example data instantiates an Organization. Values are illustrative."
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models"
  },
  "recClass": {
    "type": "Relationship",
    "object": "https://w3id.org/rec#Company"
  },
  "identifiers": {
    "type": "Property",
    "value": {
      "vatNumber": "XX000000000"
    }
  },
  "hasPart": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Organization:example-department-001"
    ]
  },
  "owns": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Building:example-building-001"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Organization/context.jsonld"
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
