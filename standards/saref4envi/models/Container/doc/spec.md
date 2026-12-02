<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Container
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4envi)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4envi/v2.1.1/Container. Vessel or receptacle used for the temporary holding of waste (source: ISO 24161:2022, clause 3.2.3.5). Subclass of geo:Feature and saref:FeatureOfInterest per the SAREF4ENVI ontology (ETSI TS 103 410-2, clause 6.2.1.1.1); geo:Feature/saref:FeatureOfInterest carry no properties of their own to inherit. A container is restricted to accept at least one waste kind, serve exactly one perimeter, and have at least one collection point.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Container'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geolocation of the container, expressed as a GeoJSON Point. Enrichment: Container formally subclasses geo:Feature in the ontology but the ontology itself does not fix a geometry type; Point was chosen as the practical representation for a single physical container.
  - `type[string]`
  - `coordinates[array]`
- `serves[uri]`: A container is intended to serve exactly one perimeter. Links to a Perimeter entity (or one of its subclasses: Building, City, Neighbourhood, CollectionOfBuildings). Model: [https://saref.etsi.org/saref4envi/serves](https://saref.etsi.org/saref4envi/serves)
- `hasCollectionPoint[array]`: A container can be assigned one or more collection points (ontology restriction: minimum 1). Links to CollectionPoint entities. Model: [https://saref.etsi.org/saref4envi/hasCollectionPoint](https://saref.etsi.org/saref4envi/hasCollectionPoint)
- `acceptedWasteKinds[array]`: Open/enumerated vocabulary, flattened from the object property 'https://saref.etsi.org/saref4envi/accepts' (ontology restriction: minimum 1), whose range is the controlled vocabulary s4envi:WasteKind -- not modelled as its own entity since its members are a fixed set of named individuals rather than independently instantiable things. One or more of the waste kinds this container is intended to accept. Known individuals from the ontology (non-exhaustive, open vocabulary): 'BiodegradableWaste', 'FoodWaste', 'GardenParkWaste', 'ConstructionWaste', 'ConcreteConstructionWaste', 'WoodConstructionWaste', 'WoodWaste', 'GlassWaste', 'HouseholdWaste', 'PaperCardboardWaste', 'PlasticWaste', 'TextileWaste'.
- `containerKind[string]`: Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is the controlled vocabulary s4envi:ContainerKind -- not modelled as its own entity since its members are a fixed set of named individuals. The category of this container. Known individuals from the ontology (non-exhaustive, open vocabulary): 'IndividualHouseContainer', 'NonResidentialBuildingContainer', 'SharedResidentialBuildingContainer', 'VoluntaryDropOffContainer'.
- `massCapacity[number]`: Maximal capacity of the container in terms of mass. Unit of measure: kilogram (kg); the ontology does not fix a unit. Model: [https://saref.etsi.org/saref4envi/MassCapacity](https://saref.etsi.org/saref4envi/MassCapacity)
- `volumeCapacity[number]`: Maximal capacity of the container in terms of volume. Unit of measure: litre (L); the ontology does not fix a unit. Model: [https://saref.etsi.org/saref4envi/VolumeCapacity](https://saref.etsi.org/saref4envi/VolumeCapacity)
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
Container:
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
      - Container
      description: NGSI-LD Entity type. It must be equal to 'Container'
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
      description: 'Geolocation of the container, expressed as a GeoJSON Point. Enrichment: Container formally subclasses geo:Feature in the ontology but the ontology itself does not fix a geometry type; Point was chosen as the practical representation for a single physical container.'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
    serves:
      type: string
      format: uri
      description: 'A container is intended to serve exactly one perimeter. Links to a Perimeter entity (or one of its subclasses: Building, City, Neighbourhood, CollectionOfBuildings).'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/serves
    hasCollectionPoint:
      type: array
      items:
        type: string
        format: uri
      description: 'A container can be assigned one or more collection points (ontology restriction: minimum 1). Links to CollectionPoint entities.'
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4envi/hasCollectionPoint
    acceptedWasteKinds:
      type: array
      items:
        type: string
      description: 'Open/enumerated vocabulary, flattened from the object property ''https://saref.etsi.org/saref4envi/accepts'' (ontology restriction: minimum 1), whose range is the controlled vocabulary s4envi:WasteKind -- not modelled as its own entity since its members are a fixed set of named individuals rather than independently instantiable things. One or more of the waste kinds this container is intended to accept. Known individuals from the ontology (non-exhaustive, open vocabulary): ''BiodegradableWaste'', ''FoodWaste'', ''GardenParkWaste'', ''ConstructionWaste'', ''ConcreteConstructionWaste'', ''WoodConstructionWaste'', ''WoodWaste'', ''GlassWaste'', ''HouseholdWaste'', ''PaperCardboardWaste'', ''PlasticWaste'', ''TextileWaste''.'
      x-ngsi:
        type: Property
    containerKind:
      type: string
      description: 'Open/enumerated vocabulary, flattened from saref:hasFeatureKind whose range is the controlled vocabulary s4envi:ContainerKind -- not modelled as its own entity since its members are a fixed set of named individuals. The category of this container. Known individuals from the ontology (non-exhaustive, open vocabulary): ''IndividualHouseContainer'', ''NonResidentialBuildingContainer'', ''SharedResidentialBuildingContainer'', ''VoluntaryDropOffContainer''.'
      x-ngsi:
        type: Property
    massCapacity:
      type: number
      description: 'Maximal capacity of the container in terms of mass. Unit of measure: kilogram (kg); the ontology does not fix a unit.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/MassCapacity
    volumeCapacity:
      type: number
      description: 'Maximal capacity of the container in terms of volume. Unit of measure: litre (L); the ontology does not fix a unit.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4envi/VolumeCapacity
  type: object
  description: 'https://saref.etsi.org/saref4envi/v2.1.1/Container. Vessel or receptacle used for the temporary holding of waste (source: ISO 24161:2022, clause 3.2.3.5). Subclass of geo:Feature and saref:FeatureOfInterest per the SAREF4ENVI ontology (ETSI TS 103 410-2, clause 6.2.1.1.1); geo:Feature/saref:FeatureOfInterest carry no properties of their own to inherit. A container is restricted to accept at least one waste kind, serve exactly one perimeter, and have at least one collection point.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4ENVI,WasteManagement,Waste
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Container/schema.json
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

#### Container NGSI-v2 key-values Example

Here is an example of a Container in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "type": "Container",
  "dateCreated": "2026-01-15T09:00:00Z",
  "dateModified": "2026-10-01T11:30:00Z",
  "source": "https://example.org/waste-management/containers/0042",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [2.1589, 41.3879]
  },
  "serves": "urn:ngsi-ld:Neighbourhood:eixample",
  "hasCollectionPoint": [
    "urn:ngsi-ld:CollectionPoint:eixample-cp-017"
  ],
  "acceptedWasteKinds": [
    "PaperCardboardWaste"
  ],
  "containerKind": "VoluntaryDropOffContainer",
  "massCapacity": 350,
  "volumeCapacity": 3000
}
```

</details>

#### Container NGSI-v2 normalized Example

Here is an example of a Container in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "type": "Container",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-15T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-01T11:30:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://example.org/waste-management/containers/0042"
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
        2.1589,
        41.3879
      ]
    }
  },
  "serves": {
    "type": "URL",
    "value": "urn:ngsi-ld:Neighbourhood:eixample"
  },
  "hasCollectionPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CollectionPoint:eixample-cp-017"
    ]
  },
  "acceptedWasteKinds": {
    "type": "StructuredValue",
    "value": [
      "PaperCardboardWaste"
    ]
  },
  "containerKind": {
    "type": "Text",
    "value": "VoluntaryDropOffContainer"
  },
  "massCapacity": {
    "type": "Number",
    "value": 350
  },
  "volumeCapacity": {
    "type": "Number",
    "value": 3000
  }
}
```

</details>

#### Container NGSI-LD key-values Example

Here is an example of a Container in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "type": "Container",
  "dateCreated": "2026-01-15T09:00:00Z",
  "dateModified": "2026-10-01T11:30:00Z",
  "source": "https://example.org/waste-management/containers/0042",
  "dataProvider": "AjuntamentDeBarcelona",
  "location": {
    "type": "Point",
    "coordinates": [
      2.1589,
      41.3879
    ]
  },
  "serves": "urn:ngsi-ld:Neighbourhood:eixample",
  "hasCollectionPoint": [
    "urn:ngsi-ld:CollectionPoint:eixample-cp-017"
  ],
  "acceptedWasteKinds": [
    "PaperCardboardWaste"
  ],
  "containerKind": "VoluntaryDropOffContainer",
  "massCapacity": 350,
  "volumeCapacity": 3000,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Container/context.jsonld"
  ]
}
```

</details>

#### Container NGSI-LD normalized Example

Here is an example of a Container in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Container:barcelona-eixample-0042",
  "type": "Container",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-15T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-01T11:30:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://example.org/waste-management/containers/0042"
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
        2.1589,
        41.3879
      ]
    }
  },
  "serves": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Neighbourhood:eixample"
  },
  "hasCollectionPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CollectionPoint:eixample-cp-017"
    ]
  },
  "acceptedWasteKinds": {
    "type": "Property",
    "value": [
      "PaperCardboardWaste"
    ]
  },
  "containerKind": {
    "type": "Property",
    "value": "VoluntaryDropOffContainer"
  },
  "massCapacity": {
    "type": "Property",
    "value": 350
  },
  "volumeCapacity": {
    "type": "Property",
    "value": 3000
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4envi/models/Container/context.jsonld"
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
