<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ShieldedLamppost
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/ShieldedLamppost. A lampost with a shield. Device kind in the Lighting Domain (ETSI TS 103 410-2 clause 6.1.4.2), broader device kind: s4envi:Lamppost (skos:broader -- NOT a formal OWL rdfs:subClassOf relationship in the ttl, so its full Lamppost-like attribute set is repeated here rather than inherited from the Lamppost model).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ShieldedLamppost'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the shielded lamppost, expressed as a GeoJSON Point.
  - `type[string]`
  - `coordinates[array]`
- `hasLightPoint[array]`: A relation between a lamppost and its light points (sub-property of saref:consistsOf). Links to LightPoint entities. Model: [https://saref.etsi.org/saref4envi/hasLightPoint](https://saref.etsi.org/saref4envi/hasLightPoint)
- `projectsLight[array]`: A relation between a lamppost or a light point and the light (or lights) they might project. Links to Light entities. Model: [https://saref.etsi.org/saref4envi/projectsLight](https://saref.etsi.org/saref4envi/projectsLight)
- `usesCommunicationInterface[uri]`: A relation between a device and the communication interface it uses. Links to a CommunicationInterface entity. Model: [https://saref.etsi.org/saref4envi/usesCommunicationInterface](https://saref.etsi.org/saref4envi/usesCommunicationInterface)
- `usesCommunicationProtocol[uri]`: A relation between a device and the communication protocol it uses. Links to a CommunicationProtocol entity. Model: [https://saref.etsi.org/saref4envi/usesCommunicationProtocol](https://saref.etsi.org/saref4envi/usesCommunicationProtocol)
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
ShieldedLamppost:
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
      - ShieldedLamppost
      description: NGSI-LD Entity type. It must be equal to 'ShieldedLamppost'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    location:
      type: object
      description: Geolocation of the shielded lamppost, expressed as a GeoJSON Point.
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items: {}
    hasLightPoint:
      type: array
      items:
        type: string
        format: uri
      description: A relation between a lamppost and its light points (sub-property of saref:consistsOf). Links to LightPoint entities.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/hasLightPoint
    projectsLight:
      type: array
      items:
        type: string
        format: uri
      description: A relation between a lamppost or a light point and the light (or lights) they might project. Links to Light entities.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/projectsLight
    usesCommunicationInterface:
      type: string
      format: uri
      description: A relation between a device and the communication interface it uses. Links to a CommunicationInterface entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/usesCommunicationInterface
    usesCommunicationProtocol:
      type: string
      format: uri
      description: A relation between a device and the communication protocol it uses. Links to a CommunicationProtocol entity.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/usesCommunicationProtocol
  type: object
  description: 'https://saref.etsi.org/saref4envi/ShieldedLamppost. A lampost with a shield. Device kind in the Lighting Domain (ETSI TS 103 410-2 clause 6.1.4.2), broader device kind: s4envi:Lamppost (skos:broader -- NOT a formal OWL rdfs:subClassOf relationship in the ttl, so its full Lamppost-like attribute set is repeated here rather than inherited from the Lamppost model).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,Lighting
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/ShieldedLamppost/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ShieldedLamppost NGSI-v2 key-values Example

Here is an example of a ShieldedLamppost in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShieldedLamppost:barcelona-eixample-shieldedlamppost004",
  "type": "ShieldedLamppost",
  "dateCreated": "2025-06-01T08:00:00Z",
  "dateModified": "2026-09-05T12:00:00Z",
  "source": "https://example.org/lighting/shielded-lampposts/004",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [2.1605, 41.3892]
  },
  "hasLightPoint": [
    "urn:ngsi-ld:LightPoint:barcelona-eixample-lp018"
  ],
  "projectsLight": [
    "urn:ngsi-ld:Light:barcelona-eixample-lp018-light1"
  ],
  "usesCommunicationInterface": "urn:ngsi-ld:CommunicationInterface:lamppost-nic-02",
  "usesCommunicationProtocol": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5"
}
```

</details>

#### ShieldedLamppost NGSI-v2 normalized Example

Here is an example of a ShieldedLamppost in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShieldedLamppost:barcelona-eixample-shieldedlamppost004",
  "type": "ShieldedLamppost",
  "dateCreated": {
    "type": "DateTime",
    "value": "2025-06-01T08:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-09-05T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/lighting/shielded-lampposts/004"
  },
  "dataProvider": {
    "type": "Text",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1605,
        41.3892
      ]
    }
  },
  "hasLightPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LightPoint:barcelona-eixample-lp018"
    ]
  },
  "projectsLight": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Light:barcelona-eixample-lp018-light1"
    ]
  },
  "usesCommunicationInterface": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommunicationInterface:lamppost-nic-02"
  },
  "usesCommunicationProtocol": {
    "type": "URL",
    "value": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5"
  }
}
```

</details>

#### ShieldedLamppost NGSI-LD key-values Example

Here is an example of a ShieldedLamppost in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShieldedLamppost:barcelona-eixample-shieldedlamppost004",
  "type": "ShieldedLamppost",
  "dateCreated": "2025-06-01T08:00:00Z",
  "dateModified": "2026-09-05T12:00:00Z",
  "source": "https://example.org/lighting/shielded-lampposts/004",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1605,
      41.3892
    ]
  },
  "hasLightPoint": [
    "urn:ngsi-ld:LightPoint:barcelona-eixample-lp018"
  ],
  "projectsLight": [
    "urn:ngsi-ld:Light:barcelona-eixample-lp018-light1"
  ],
  "usesCommunicationInterface": "urn:ngsi-ld:CommunicationInterface:lamppost-nic-02",
  "usesCommunicationProtocol": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/ShieldedLamppost/context.jsonld"
  ]
}
```

</details>

#### ShieldedLamppost NGSI-LD normalized Example

Here is an example of a ShieldedLamppost in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShieldedLamppost:barcelona-eixample-shieldedlamppost004",
  "type": "ShieldedLamppost",
  "dateCreated": {
    "type": "Property",
    "value": "2025-06-01T08:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-09-05T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/lighting/shielded-lampposts/004"
  },
  "dataProvider": {
    "type": "Property",
    "value": "AjuntamentDeBarcelona"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        2.1605,
        41.3892
      ]
    }
  },
  "hasLightPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LightPoint:barcelona-eixample-lp018"
    ]
  },
  "projectsLight": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Light:barcelona-eixample-lp018-light1"
    ]
  },
  "usesCommunicationInterface": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommunicationInterface:lamppost-nic-02"
  },
  "usesCommunicationProtocol": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:CommunicationProtocol:mqtt-v5"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/ShieldedLamppost/context.jsonld"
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
