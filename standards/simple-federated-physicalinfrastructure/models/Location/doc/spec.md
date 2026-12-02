<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Location
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-physicalinfrastructure)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A location with additional contact attributes as requested in the context of the Plataforma SIMPLE (simple-pi:Location, SIMPLE extension to the FEDeRATED Physical Infrastructure ontology). NOTE: the SIMPLE ontology declares this class as rdfs:subClassOf the base ontology's pi:Location, but no class of that name exists anywhere in the base FEDeRATED PhysicalInfrastructure ontology (checked directly, including its last version before removal from the source repository) -- a dangling reference in the source document, not resolved by guesswork here. A handful of schema:Place-domain properties from the base ontology are still included below as optional, clearly-flagged additions, since SIMPLE's own Location is explicitly location-typed and the base ontology's own location-role/identifier properties target schema:Place -- but this is this candidate's own inference, not something the source document itself asserts.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Location'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Human-readable label. Model: [https://schema.org/name](https://schema.org/name)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `address[string]`: schema:address. Physical address of this location. Required: the SIMPLE ontology asserts a minimum-cardinality-1 restriction on this property for Location.
- `email[email]`: schema:email. Contact email address for this location. Required: the SIMPLE ontology asserts a minimum-cardinality-1 restriction on this property for Location.
- `telephone[string]`: schema:telephone. Contact telephone number for this location. Required: the SIMPLE ontology asserts a minimum-cardinality-1 restriction on this property for Location.
- `locode[string]`: pi:locode (base ontology, domain schema:Place, subPropertyOf schema:identifier -- see the class-level note on the unconfirmed schema:Place lineage). The UN/LOCODE of this location, when it corresponds to a schema:City or schema:Country.
- `hasLocationRole[array]`: pi:hasLocationRole (base ontology, domain schema:Place -- see the class-level note). The role(s) this location plays in the context of a logistics event. Range: LogisticRoles:LocationRoles, modeled in this repository's separate simple-federated-logisticroles candidate.
- `geonamesReference[uri]`: pi:geonamesReference (base ontology, domain schema:Place -- see the class-level note). Reference to a GeoNames feature corresponding to this location. Range: geonames:Feature (out of scope of this candidate).
- `containedInPlace[uri]`: schema:containedInPlace (base ontology, domain schema:Place -- see the class-level note). The basic containment relation between this location and another place that contains it.
- `containsPlace[array]`: schema:containsPlace (base ontology, domain schema:Place -- see the class-level note; inverse of containedInPlace). The basic containment relation between this location and other places it contains.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `address`
- `email`
- `id`
- `telephone`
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
Location:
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
      - Location
      description: NGSI-LD Entity type. It must be equal to 'Location'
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
    name:
      type: string
      description: Human-readable label.
      x-ngsi:
        type: Property
        model: https://schema.org/name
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
    address:
      type: string
      description: 'schema:address. Physical address of this location. Required: the SIMPLE ontology asserts a minimum-cardinality-1 restriction on this property for Location.'
      x-ngsi:
        type: Property
    email:
      type: string
      format: email
      description: 'schema:email. Contact email address for this location. Required: the SIMPLE ontology asserts a minimum-cardinality-1 restriction on this property for Location.'
      x-ngsi:
        type: Property
    telephone:
      type: string
      description: 'schema:telephone. Contact telephone number for this location. Required: the SIMPLE ontology asserts a minimum-cardinality-1 restriction on this property for Location.'
      x-ngsi:
        type: Property
    locode:
      type: string
      description: pi:locode (base ontology, domain schema:Place, subPropertyOf schema:identifier -- see the class-level note on the unconfirmed schema:Place lineage). The UN/LOCODE of this location, when it corresponds to a schema:City or schema:Country.
      x-ngsi:
        type: Property
    hasLocationRole:
      type: array
      items:
        type: string
        format: uri
      description: 'pi:hasLocationRole (base ontology, domain schema:Place -- see the class-level note). The role(s) this location plays in the context of a logistics event. Range: LogisticRoles:LocationRoles, modeled in this repository''s separate simple-federated-logisticroles candidate.'
      x-ngsi:
        type: Relationship
    geonamesReference:
      type: string
      format: uri
      description: 'pi:geonamesReference (base ontology, domain schema:Place -- see the class-level note). Reference to a GeoNames feature corresponding to this location. Range: geonames:Feature (out of scope of this candidate).'
      x-ngsi:
        type: Relationship
    containedInPlace:
      type: string
      format: uri
      description: schema:containedInPlace (base ontology, domain schema:Place -- see the class-level note). The basic containment relation between this location and another place that contains it.
      x-ngsi:
        type: Relationship
    containsPlace:
      type: array
      items:
        type: string
        format: uri
      description: schema:containsPlace (base ontology, domain schema:Place -- see the class-level note; inverse of containedInPlace). The basic containment relation between this location and other places it contains.
      x-ngsi:
        type: Relationship
  type: object
  description: 'A location with additional contact attributes as requested in the context of the Plataforma SIMPLE (simple-pi:Location, SIMPLE extension to the FEDeRATED Physical Infrastructure ontology). NOTE: the SIMPLE ontology declares this class as rdfs:subClassOf the base ontology''s pi:Location, but no class of that name exists anywhere in the base FEDeRATED PhysicalInfrastructure ontology (checked directly, including its last version before removal from the source repository) -- a dangling reference in the source document, not resolved by guesswork here. A handful of schema:Place-domain properties from the base ontology are still included below as optional, clearly-flagged additions, since SIMPLE''s own Location is explicitly location-typed and the base ontology''s own location-role/identifier properties target schema:Place -- but this is this candidate''s own inference, not something the source document itself asserts.'
  required:
  - id
  - type
  - address
  - email
  - telephone
  x-version: 0.0.1
  x-model-tags: FEDeRATED,SIMPLE,Logistics,PhysicalInfrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-physicalinfrastructure/models/Location/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/simple-federated-physicalinfrastructure
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Location NGSI-v2 key-values Example

Here is an example of a Location in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:terminal-madrid-office",
  "type": "Location",
  "name": "Madrid Rail Terminal - Front Office",
  "dateCreated": "2026-09-01T08:00:00Z",
  "address": "Calle de la Logistica 12, 28022 Madrid, Spain",
  "email": "info@terminal-madrid.example",
  "telephone": "+34910000000",
  "locode": "ESMAD",
  "hasLocationRole": [
    "urn:ngsi-ld:LocationRole:inlandTerminal"
  ],
  "containedInPlace": "urn:ngsi-ld:Location:terminal-madrid-site"
}
```

</details>

#### Location NGSI-v2 normalized Example

Here is an example of a Location in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:terminal-madrid-office",
  "type": "Location",
  "name": {
    "type": "Text",
    "value": "Madrid Rail Terminal - Front Office"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-09-01T08:00:00Z"
  },
  "address": {
    "type": "Text",
    "value": "Calle de la Logistica 12, 28022 Madrid, Spain"
  },
  "email": {
    "type": "Text",
    "value": "info@terminal-madrid.example"
  },
  "telephone": {
    "type": "Text",
    "value": "+34910000000"
  },
  "locode": {
    "type": "Text",
    "value": "ESMAD"
  },
  "hasLocationRole": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LocationRole:inlandTerminal"
    ]
  },
  "containedInPlace": {
    "type": "URL",
    "value": "urn:ngsi-ld:Location:terminal-madrid-site"
  }
}
```

</details>

#### Location NGSI-LD key-values Example

Here is an example of a Location in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:terminal-madrid-office",
  "type": "Location",
  "name": "Madrid Rail Terminal - Front Office",
  "dateCreated": "2026-09-01T08:00:00Z",
  "address": "Calle de la Logistica 12, 28022 Madrid, Spain",
  "email": "info@terminal-madrid.example",
  "telephone": "+34910000000",
  "locode": "ESMAD",
  "hasLocationRole": [
    "urn:ngsi-ld:LocationRole:inlandTerminal"
  ],
  "containedInPlace": "urn:ngsi-ld:Location:terminal-madrid-site",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-physicalinfrastructure/models/Location/context.jsonld"
  ]
}
```

</details>

#### Location NGSI-LD normalized Example

Here is an example of a Location in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:terminal-madrid-office",
  "type": "Location",
  "name": {
    "type": "Property",
    "value": "Madrid Rail Terminal - Front Office"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-09-01T08:00:00Z"
  },
  "address": {
    "type": "Property",
    "value": "Calle de la Logistica 12, 28022 Madrid, Spain"
  },
  "email": {
    "type": "Property",
    "value": "info@terminal-madrid.example"
  },
  "telephone": {
    "type": "Property",
    "value": "+34910000000"
  },
  "locode": {
    "type": "Property",
    "value": "ESMAD"
  },
  "hasLocationRole": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LocationRole:inlandTerminal"
    ]
  },
  "containedInPlace": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Location:terminal-madrid-site"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/simple-federated-physicalinfrastructure/models/Location/context.jsonld"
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
