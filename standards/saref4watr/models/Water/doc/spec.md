<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Water
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4watr/Water. This class is used to define a particular quantity or body of water. Subclass of saref:FeatureOfInterest per the SAREF4WATR ontology (imported class, not separately modeled here), restricted to saref:hasProperty allValuesFrom s4watr:WaterProperty. Own properties: hasProperty. The OWL class definition does not restrict Water to geo:Feature, but an optional location is added here as a practical addition beyond the strict OWL class definition, since a quantity of water is usually tied to a sampling point or body location.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Water'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Geoproperty. Geojson reference to the item (optional, practical addition beyond the strict OWL class definition of Water). Maps to geo:hasGeometry in the SAREF4WATR/GeoSPARQL ontology.
  - `type[string]`
  - `coordinates[array]`
- `hasProperty[array]`: The water-quality/characteristic parameters measured or applicable for this quantity of water, drawn from the SAREF4WATR WaterProperty taxonomy (AcceptabilityProperty / ChemicalProperty / MicrobialProperty-BacterialProperty branches). Maps to saref:hasProperty.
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
Water:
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
      - Water
      description: NGSI-LD Entity type. It must be equal to 'Water'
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
      description: Geoproperty. Geojson reference to the item (optional, practical addition beyond the strict OWL class definition of Water). Maps to geo:hasGeometry in the SAREF4WATR/GeoSPARQL ontology.
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
    hasProperty:
      type: array
      description: The water-quality/characteristic parameters measured or applicable for this quantity of water, drawn from the SAREF4WATR WaterProperty taxonomy (AcceptabilityProperty / ChemicalProperty / MicrobialProperty-BacterialProperty branches). Maps to saref:hasProperty.
      x-ngsi:
        type: Property
      items:
        type: string
        enum:
        - Acrylamide
        - Aluminium
        - Ammonium
        - Antimony
        - Arsenic
        - Benzene
        - Benzoapyrene
        - Boron
        - Bromate
        - Cadmium
        - Chloride
        - Chromium
        - Copper
        - Cyanide
        - Epichlorohydrin
        - Fluoride
        - Iron
        - Lead
        - Manganese
        - Mercury
        - Nickel
        - Nitrate
        - Nitrite
        - Oxygen
        - PolycyclicAromaticHydrocarbons
        - Selenium
        - Sodium
        - Sulphate
        - Tetrachloroethene
        - TotalOrganicCarbon
        - Trichloroethene
        - Trihalomethanes
        - Tritium
        - VinylChloride
        - 12Dichloroethane
        - ClostridiumPerfringens
        - ColiformBacteria
        - ColonyCount22C
        - ColonyCount37C
        - Enterococci
        - EscherichiaColi
        - PseudomonasAeruginosa
        - Colour
        - Conductivity
        - Hardness
        - HydrogenIonConcentration
        - Odour
        - Oxidisability
        - Taste
        - Temperature
        - TotalIndicativeDose
        - TotalDissolvedSolids
        - TotalSuspendedSolids
        - Turbidity
  type: object
  description: 'https://saref.etsi.org/saref4watr/Water. This class is used to define a particular quantity or body of water. Subclass of saref:FeatureOfInterest per the SAREF4WATR ontology (imported class, not separately modeled here), restricted to saref:hasProperty allValuesFrom s4watr:WaterProperty. Own properties: hasProperty. The OWL class definition does not restrict Water to geo:Feature, but an optional location is added here as a practical addition beyond the strict OWL class definition, since a quantity of water is usually tied to a sampling point or body location.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WATR,Water,WaterQuality
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/Water/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4watr
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Water NGSI-v2 key-values Example

Here is an example of a Water in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Water:001",
  "type": "Water",
  "dateCreated": "2026-02-05T09:15:00Z",
  "dateModified": "2026-02-05T09:15:00Z",
  "source": "https://saref.etsi.org/saref4watr/Water",
  "dataProvider": "Canal de Isabel II",
  "location": {
    "type": "Point",
    "coordinates": [-3.7038, 40.4168]
  },
  "hasProperty": ["Turbidity", "HydrogenIonConcentration", "Chloride"]
}
```

</details>

#### Water NGSI-v2 normalized Example

Here is an example of a Water in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Water:001",
  "type": "Water",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-02-05T09:15:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-02-05T09:15:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4watr/Water"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Canal de Isabel II"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4168
      ]
    }
  },
  "hasProperty": {
    "type": "StructuredValue",
    "value": [
      "Turbidity",
      "HydrogenIonConcentration",
      "Chloride"
    ]
  }
}
```

</details>

#### Water NGSI-LD key-values Example

Here is an example of a Water in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Water:001",
  "type": "Water",
  "dateCreated": "2026-02-05T09:15:00Z",
  "dateModified": "2026-02-05T09:15:00Z",
  "source": "https://saref.etsi.org/saref4watr/Water",
  "dataProvider": "Canal de Isabel II",
  "location": {
    "type": "Point",
    "coordinates": [
      -3.7038,
      40.4168
    ]
  },
  "hasProperty": [
    "Turbidity",
    "HydrogenIonConcentration",
    "Chloride"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/Water/context.jsonld"
  ]
}
```

</details>

#### Water NGSI-LD normalized Example

Here is an example of a Water in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Water:001",
  "type": "Water",
  "dateCreated": {
    "type": "Property",
    "value": "2026-02-05T09:15:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-02-05T09:15:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4watr/Water"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Canal de Isabel II"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -3.7038,
        40.4168
      ]
    }
  },
  "hasProperty": {
    "type": "Property",
    "value": [
      "Turbidity",
      "HydrogenIonConcentration",
      "Chloride"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4watr/models/Water/context.jsonld"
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
