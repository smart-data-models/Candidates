<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CarbonFootprintForBatteries
===================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The battery passport must contain carbon footprint per functional unit of the battery as declared in the battery carbon footprint declaration in accordance with the entry into force of the implementing acts on the format of declaration. Reference: REGULATION (EU) 2023/1542 aka EU Battery Regulation (Battery Pass Data Model aspect urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#CarbonFootprintForBatteries. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CarbonFootprintForBatteries'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refGeneralProductInformation[uri]`: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
- `batteryCarbonFootprint[number]`: The carbon footprint of the battery, calculated as kg of carbon dioxide equivalent per one kWh of the total energy provided by the battery over its expected service life, as declared in the Carbon Footprint Declaration. DIN DKE Spec 99100 chapter reference: 6.3.2 Units: 'kilogramperkilowatthour' (SAMM unit, as declared in the source). Model: [urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#batteryCarbonFootprint](urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#batteryCarbonFootprint)
- `carbonFootprintPerLifecycleStage[array]`: The carbon footprint of the battery as share of total Battery Carbon Footprint, differentiated per life cycle stages raw material extraction, battery production, distribution and recycling. DIN DKE Spec 99100 chapter reference: 6.3.3: Raw material extraction 6.3.4: Main production 6.3.5: Distrinution 6.3.6: EoL/Recycling. Model: [urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintPerLifecycleStage](urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintPerLifecycleStage)
- `carbonFootprintPerformanceClass[string]`: The carbon footprint performance class that the relevant battery model per manufacturing plant corresponds to. DIN DKE Spec 99100 chapter reference: 6.3.7. Model: [urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintPerformanceClass](urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintPerformanceClass)
- `carbonFootprintStudy[uri]`: A web link to get access to a public version of the study supporting the carbon footprint values. DIN DKE Spec 99100 chapter reference: 6.3.8. Model: [urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintStudy](urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintStudy)
- `absoluteCarbonFootprint[number]`: As a non-mandatory data attribute, the battery passport should include the battery carbon footprint in absolute terms. The absolute battery carbon footprint should be calculated as kilograms of carbon dioxide equivalent, without reference to the functional unit as prescribed by the battery regulation. DIN DKE Spec 99100 chapter reference: 6.3.10 Units: 'kilogramm' (SAMM unit, as declared in the source). Model: [urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#absoluteCarbonFootprint](urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#absoluteCarbonFootprint)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `batteryCarbonFootprint`
- `carbonFootprintPerLifecycleStage`
- `carbonFootprintPerformanceClass`
- `carbonFootprintStudy`
- `id`
- `refGeneralProductInformation`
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
CarbonFootprintForBatteries:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity. Built as urn:ngsi-ld:<type>:<battery passport id>, the same suffix for every aspect of one passport.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CarbonFootprintForBatteries
      description: NGSI-LD Entity type. It must be equal to 'CarbonFootprintForBatteries'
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
    refGeneralProductInformation:
      type: string
      format: uri
      description: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
      x-ngsi:
        type: Relationship
    batteryCarbonFootprint:
      type: number
      description: |-
        The carbon footprint of the battery, calculated as kg of carbon dioxide equivalent per one kWh of the total energy provided by the battery over its expected service life, as declared in the Carbon Footprint Declaration.
        DIN DKE Spec 99100 chapter reference: 6.3.2 Units: 'kilogramperkilowatthour' (SAMM unit, as declared in the source).
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#batteryCarbonFootprint
    carbonFootprintPerLifecycleStage:
      description: "The carbon footprint of the battery as share of total Battery Carbon Footprint, differentiated per life cycle stages raw material extraction, battery production, distribution and recycling.\n\nDIN DKE Spec 99100 chapter reference: \n6.3.3: Raw material extraction\n6.3.4: Main production\n6.3.5: Distrinution\n6.3.6: EoL/Recycling"
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintPerLifecycleStage
      type: array
      items:
        description: The carbon footprint of the battery as share of total Battery Carbon Footprint, differentiated per life cycle stage raw material extraction, main production, distribution and end of ´┐¢ife and recycling.
        type: object
        properties:
          lifecycleStage:
            type: string
            enum:
            - RawMaterialExtraction
            - MainProduction
            - Distribution
            - Recycling
            description: The description of the life cycle stage
          carbonFootprint:
            type: number
            description: 'Carbon footprint of the individual lifecycle stage Units: ''kilogramperkilowatthour'' (SAMM unit, as declared in the source).'
        required:
        - lifecycleStage
        - carbonFootprint
    carbonFootprintPerformanceClass:
      type: string
      description: |-
        The carbon footprint performance class that the relevant battery model per manufacturing plant corresponds to.

        DIN DKE Spec 99100 chapter reference:  6.3.7
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintPerformanceClass
    carbonFootprintStudy:
      type: string
      format: uri
      description: |-
        A web link to get access to a public version of the study supporting the carbon footprint values.

        DIN DKE Spec 99100 chapter reference:  6.3.8
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#carbonFootprintStudy
    absoluteCarbonFootprint:
      type: number
      description: |-
        As a non-mandatory data attribute, the battery passport should include the battery carbon footprint in absolute terms.

        The absolute battery carbon footprint should be calculated as kilograms of carbon dioxide equivalent, without reference to the functional unit as prescribed by the battery regulation.

        DIN DKE Spec 99100 chapter reference: 6.3.10 Units: 'kilogramm' (SAMM unit, as declared in the source).
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#absoluteCarbonFootprint
  type: object
  description: 'The battery passport must contain carbon footprint per functional unit of the battery as declared in the battery carbon footprint declaration in accordance with the entry into force of the implementing acts on the format of declaration. Reference: REGULATION (EU) 2023/1542 aka EU Battery Regulation (Battery Pass Data Model aspect urn:samm:io.BatteryPass.CarbonFootprint:1.2.0#CarbonFootprintForBatteries. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)'
  required:
  - id
  - type
  - batteryCarbonFootprint
  - carbonFootprintPerLifecycleStage
  - carbonFootprintPerformanceClass
  - carbonFootprintStudy
  - refGeneralProductInformation
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/CarbonFootprintForBatteries/schema.json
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

#### CarbonFootprintForBatteries NGSI-v2 key-values Example

Here is an example of a CarbonFootprintForBatteries in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CarbonFootprintForBatteries:bmwk-123456687678",
  "type": "CarbonFootprintForBatteries",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "batteryCarbonFootprint": 68.5,
  "carbonFootprintPerLifecycleStage": [
    {
      "lifecycleStage": "RawMaterialExtraction",
      "carbonFootprint": 41.2
    },
    {
      "lifecycleStage": "MainProduction",
      "carbonFootprint": 22.1
    },
    {
      "lifecycleStage": "Distribution",
      "carbonFootprint": 1.4
    },
    {
      "lifecycleStage": "Recycling",
      "carbonFootprint": 3.8
    }
  ],
  "carbonFootprintPerformanceClass": "B",
  "carbonFootprintStudy": "https://www.example.com/battery-passport/123456687678/carbon-footprint-study.pdf",
  "absoluteCarbonFootprint": 6507.5,
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (none in this aspect); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### CarbonFootprintForBatteries NGSI-v2 normalized Example

Here is an example of a CarbonFootprintForBatteries in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CarbonFootprintForBatteries:bmwk-123456687678",
  "type": "CarbonFootprintForBatteries",
  "refGeneralProductInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "batteryCarbonFootprint": {
    "type": "Number",
    "value": 68.5
  },
  "carbonFootprintPerLifecycleStage": {
    "type": "StructuredValue",
    "value": [
      {
        "lifecycleStage": "RawMaterialExtraction",
        "carbonFootprint": 41.2
      },
      {
        "lifecycleStage": "MainProduction",
        "carbonFootprint": 22.1
      },
      {
        "lifecycleStage": "Distribution",
        "carbonFootprint": 1.4
      },
      {
        "lifecycleStage": "Recycling",
        "carbonFootprint": 3.8
      }
    ]
  },
  "carbonFootprintPerformanceClass": {
    "type": "Text",
    "value": "B"
  },
  "carbonFootprintStudy": {
    "type": "URL",
    "value": "https://www.example.com/battery-passport/123456687678/carbon-footprint-study.pdf"
  },
  "absoluteCarbonFootprint": {
    "type": "Number",
    "value": 6507.5
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (none in this aspect); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  }
}
```

</details>

#### CarbonFootprintForBatteries NGSI-LD key-values Example

Here is an example of a CarbonFootprintForBatteries in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CarbonFootprintForBatteries:bmwk-123456687678",
  "type": "CarbonFootprintForBatteries",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "batteryCarbonFootprint": 68.5,
  "carbonFootprintPerLifecycleStage": [
    {
      "lifecycleStage": "RawMaterialExtraction",
      "carbonFootprint": 41.2
    },
    {
      "lifecycleStage": "MainProduction",
      "carbonFootprint": 22.1
    },
    {
      "lifecycleStage": "Distribution",
      "carbonFootprint": 1.4
    },
    {
      "lifecycleStage": "Recycling",
      "carbonFootprint": 3.8
    }
  ],
  "carbonFootprintPerformanceClass": "B",
  "carbonFootprintStudy": "https://www.example.com/battery-passport/123456687678/carbon-footprint-study.pdf",
  "absoluteCarbonFootprint": 6507.5,
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (none in this aspect); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/CarbonFootprintForBatteries/context.jsonld"
  ]
}
```

</details>

#### CarbonFootprintForBatteries NGSI-LD normalized Example

Here is an example of a CarbonFootprintForBatteries in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CarbonFootprintForBatteries:bmwk-123456687678",
  "type": "CarbonFootprintForBatteries",
  "refGeneralProductInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "batteryCarbonFootprint": {
    "type": "Property",
    "value": 68.5
  },
  "carbonFootprintPerLifecycleStage": {
    "type": "Property",
    "value": [
      {
        "lifecycleStage": "RawMaterialExtraction",
        "carbonFootprint": 41.2
      },
      {
        "lifecycleStage": "MainProduction",
        "carbonFootprint": 22.1
      },
      {
        "lifecycleStage": "Distribution",
        "carbonFootprint": 1.4
      },
      {
        "lifecycleStage": "Recycling",
        "carbonFootprint": 3.8
      }
    ]
  },
  "carbonFootprintPerformanceClass": {
    "type": "Property",
    "value": "B"
  },
  "carbonFootprintStudy": {
    "type": "Relationship",
    "object": "https://www.example.com/battery-passport/123456687678/carbon-footprint-study.pdf"
  },
  "absoluteCarbonFootprint": {
    "type": "Property",
    "value": 6507.5
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (none in this aspect); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/CarbonFootprintForBatteries/context.jsonld"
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
