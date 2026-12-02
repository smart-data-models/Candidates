<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: MaterialComposition
===========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Mandatory data: Battery chemistry; critical raw materials; materials used in the cathode, anode, and electrolyte; hazardous substances; impact of substances on the environment and on human health or safety Copyright ? 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.MaterialComposition:1.2.0#MaterialComposition. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'MaterialComposition'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refGeneralProductInformation[uri]`: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
- `batteryChemistry[object]`: Composition of a product in general terms by specifying the cathode and anode active material as well as electrolyte. DIN DKE Spec 99100 chapter reference: 6.5.2. Model: [urn:samm:io.BatteryPass.MaterialComposition:1.2.0#batteryChemistry](urn:samm:io.BatteryPass.MaterialComposition:1.2.0#batteryChemistry)
  - `shortName[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
  - `clearName[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
- `batteryMaterials[array]`: Component materials used (No. 17.a-c): Naming the materials (as a composition of substances) in cathode, anode, electrolyte according to public standards, including specification of the corresponding component (i.e., cathode, anode, or electrolyte). We suggest a reporting threshold of 0.1 % weight by weight. DIN DKE Spec 99100 chapter reference: 6.5.3-6.5.4. Model: [urn:samm:io.BatteryPass.MaterialComposition:1.2.0#batteryMaterials](urn:samm:io.BatteryPass.MaterialComposition:1.2.0#batteryMaterials)
- `hazardousSubstances[array]`: Hazardous substances (No 20.a-e): Name (agreed substance nomenclature, e.g. IUPAC or chemical name) all hazardous substance (as ?any substance that poses a threat to human health and the environment?). Suggested above 0.1 % weight by weight within each (sub-)component. DIN DKE Spec 99100 chapter reference: 6.5.4 - 6.5.6. Model: [urn:samm:io.BatteryPass.MaterialComposition:1.2.0#hazardousSubstances](urn:samm:io.BatteryPass.MaterialComposition:1.2.0#hazardousSubstances)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `batteryChemistry`
- `batteryMaterials`
- `hazardousSubstances`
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
MaterialComposition:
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
      - MaterialComposition
      description: NGSI-LD Entity type. It must be equal to 'MaterialComposition'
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
    batteryChemistry:
      description: |-
        Composition of a product in general terms by specifying the cathode and anode active material as well as electrolyte.

        DIN DKE Spec 99100 chapter reference: 6.5.2
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.MaterialComposition:1.2.0#batteryChemistry
      type: object
      properties:
        shortName:
          type: string
          description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
        clearName:
          type: string
          description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
      required:
      - shortName
      - clearName
    batteryMaterials:
      description: |-
        Component materials used (No. 17.a-c): Naming the materials (as a composition of substances) in cathode, anode, electrolyte according to public standards, including specification of the corresponding component (i.e., cathode, anode, or electrolyte). We suggest a reporting threshold of 0.1 % weight by weight.

        DIN DKE Spec 99100 chapter reference: 6.5.3-6.5.4
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.MaterialComposition:1.2.0#batteryMaterials
      type: array
      items:
        type: object
        properties:
          batteryMaterialLocation:
            type: object
            description: Battery component that relates to the material
            properties:
              componentName:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
              componentId:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
            required:
            - componentName
          batteryMaterialIdentifier:
            type: string
            description: CAS Number
            pattern: ^\d{2,7}-\d{2}-\d{1}$
          batteryMaterialName:
            type: string
            description: Clear name of Material
          batteryMaterialMass:
            type: number
            description: 'Weight of component material Units: ''gram'' (SAMM unit, as declared in the source).'
          isCriticalRawMaterial:
            type: boolean
            description: |-
              The battery passport must contain information on the critical raw materials present in the battery.

              The information on the critical raw materials must also be provided on the battery label.
              Per Annex VI, Part A(10), critical raw materials must be reported if present in the battery in a concentration of more than 0,1 % weight by weight.
        required:
        - batteryMaterialLocation
        - batteryMaterialIdentifier
        - batteryMaterialName
        - batteryMaterialMass
        - isCriticalRawMaterial
    hazardousSubstances:
      description: |-
        Hazardous substances (No 20.a-e): Name (agreed substance nomenclature, e.g. IUPAC or chemical name) all hazardous substance (as ?any substance that poses a threat to human health and the environment?). Suggested above 0.1 % weight by weight within each (sub-)component.

        DIN DKE Spec 99100 chapter reference: 6.5.4 - 6.5.6
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.MaterialComposition:1.2.0#hazardousSubstances
      type: array
      items:
        description: 'Hazardous substances (No. 19-23): Name (agreed substance nomenclature, e.g. IUPAC or chemical name) all hazardous substance (as ?any substance that poses a threat to human health and the environment?). Suggested above 0.1 % weight by weight within each (sub-)component.'
        type: object
        properties:
          hazardousSubstanceClass:
            type: string
            enum:
            - AcuteToxicity
            - SkinCorrosionOrIrritation
            - EyeDamageOrIrritation
            description: Battery Regulation narrows reporting to substances falling under defined hazard classes and categories of the CLP regulation.
          hazardousSubstanceName:
            type: string
            description: Clear name of hazardous substance
          hazardousSubstanceConcentration:
            type: number
            description: 'Concentration of hazardous substance Units: ''percent'' (SAMM unit, as declared in the source).'
          hazardousSubstanceImpact:
            type: array
            items:
              type: string
              description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
            description: Impact statements based on, e.g., REACH or GHS for all hazard classes applicable to substances in the battery.
          hazardousSubstanceLocation:
            description: 'Hazardous substances (No. 19-23): Location on a (sub-)component-level of all hazardous substances (as ?any substance that poses a threat to human health and the environment?). Suggested via a unique identifier or nomenclature.'
            type: object
            properties:
              componentName:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
              componentId:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
            required:
            - componentName
          hazardousSubstanceIdentifier:
            type: string
            description: CAS identifier of hazardous substance
            pattern: ^\d{2,7}-\d{2}-\d{1}$
        required:
        - hazardousSubstanceClass
        - hazardousSubstanceName
        - hazardousSubstanceConcentration
        - hazardousSubstanceImpact
        - hazardousSubstanceLocation
        - hazardousSubstanceIdentifier
  type: object
  description: "Mandatory data: Battery chemistry; critical raw materials; materials used in the cathode, anode, and \nelectrolyte; hazardous substances; impact of substances on the environment and on human health or \nsafety\n\nCopyright ? 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.MaterialComposition:1.2.0#MaterialComposition. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)"
  required:
  - id
  - type
  - batteryChemistry
  - batteryMaterials
  - hazardousSubstances
  - refGeneralProductInformation
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/MaterialComposition/schema.json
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

#### MaterialComposition NGSI-v2 key-values Example

Here is an example of a MaterialComposition in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MaterialComposition:bmwk-123456687678",
  "type": "MaterialComposition",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "batteryChemistry": {
    "shortName": "NMC",
    "clearName": "Lithium nickel manganese cobalt oxides"
  },
  "batteryMaterials": [
    {
      "batteryMaterialName": "Lithium",
      "batteryMaterialIdentifier": "7439-93-2",
      "batteryMaterialMass": 9500.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Nickel",
      "batteryMaterialIdentifier": "7440-02-0",
      "batteryMaterialMass": 57000.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Cobalt",
      "batteryMaterialIdentifier": "7440-48-4",
      "batteryMaterialMass": 7100.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Manganese",
      "batteryMaterialIdentifier": "7439-96-5",
      "batteryMaterialMass": 6700.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Natural graphite",
      "batteryMaterialIdentifier": "7782-42-5",
      "batteryMaterialMass": 88000.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Anode"
      }
    }
  ],
  "hazardousSubstances": [
    {
      "hazardousSubstanceName": "Lithium hexafluorophosphate",
      "hazardousSubstanceIdentifier": "21324-40-3",
      "hazardousSubstanceClass": "AcuteToxicity",
      "hazardousSubstanceConcentration": 1.2,
      "hazardousSubstanceImpact": [
        "H301: Toxic if swallowed",
        "H314: Causes severe skin burns and eye damage",
        "H372: Causes damage to organs through prolonged or repeated exposure"
      ],
      "hazardousSubstanceLocation": {
        "componentName": "Electrolyte"
      }
    },
    {
      "hazardousSubstanceName": "Ethylene carbonate",
      "hazardousSubstanceIdentifier": "96-49-1",
      "hazardousSubstanceClass": "EyeDamageOrIrritation",
      "hazardousSubstanceConcentration": 2.5,
      "hazardousSubstanceImpact": [
        "H319: Causes serious eye irritation"
      ],
      "hazardousSubstanceLocation": {
        "componentName": "Electrolyte"
      }
    }
  ],
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (shortName NMC, clearName 'Lithium nickel manganese cobalt oxides', Lithium with CAS 7439-93-2, isCriticalRawMaterial true); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### MaterialComposition NGSI-v2 normalized Example

Here is an example of a MaterialComposition in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MaterialComposition:bmwk-123456687678",
  "type": "MaterialComposition",
  "refGeneralProductInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "batteryChemistry": {
    "type": "StructuredValue",
    "value": {
      "shortName": "NMC",
      "clearName": "Lithium nickel manganese cobalt oxides"
    }
  },
  "batteryMaterials": {
    "type": "StructuredValue",
    "value": [
      {
        "batteryMaterialName": "Lithium",
        "batteryMaterialIdentifier": "7439-93-2",
        "batteryMaterialMass": 9500.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Nickel",
        "batteryMaterialIdentifier": "7440-02-0",
        "batteryMaterialMass": 57000.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Cobalt",
        "batteryMaterialIdentifier": "7440-48-4",
        "batteryMaterialMass": 7100.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Manganese",
        "batteryMaterialIdentifier": "7439-96-5",
        "batteryMaterialMass": 6700.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Natural graphite",
        "batteryMaterialIdentifier": "7782-42-5",
        "batteryMaterialMass": 88000.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Anode"
        }
      }
    ]
  },
  "hazardousSubstances": {
    "type": "StructuredValue",
    "value": [
      {
        "hazardousSubstanceName": "Lithium hexafluorophosphate",
        "hazardousSubstanceIdentifier": "21324-40-3",
        "hazardousSubstanceClass": "AcuteToxicity",
        "hazardousSubstanceConcentration": 1.2,
        "hazardousSubstanceImpact": [
          "H301: Toxic if swallowed",
          "H314: Causes severe skin burns and eye damage",
          "H372: Causes damage to organs through prolonged or repeated exposure"
        ],
        "hazardousSubstanceLocation": {
          "componentName": "Electrolyte"
        }
      },
      {
        "hazardousSubstanceName": "Ethylene carbonate",
        "hazardousSubstanceIdentifier": "96-49-1",
        "hazardousSubstanceClass": "EyeDamageOrIrritation",
        "hazardousSubstanceConcentration": 2.5,
        "hazardousSubstanceImpact": [
          "H319: Causes serious eye irritation"
        ],
        "hazardousSubstanceLocation": {
          "componentName": "Electrolyte"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (shortName NMC, clearName 'Lithium nickel manganese cobalt oxides', Lithium with CAS 7439-93-2, isCriticalRawMaterial true); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  }
}
```

</details>

#### MaterialComposition NGSI-LD key-values Example

Here is an example of a MaterialComposition in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MaterialComposition:bmwk-123456687678",
  "type": "MaterialComposition",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "batteryChemistry": {
    "shortName": "NMC",
    "clearName": "Lithium nickel manganese cobalt oxides"
  },
  "batteryMaterials": [
    {
      "batteryMaterialName": "Lithium",
      "batteryMaterialIdentifier": "7439-93-2",
      "batteryMaterialMass": 9500.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Nickel",
      "batteryMaterialIdentifier": "7440-02-0",
      "batteryMaterialMass": 57000.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Cobalt",
      "batteryMaterialIdentifier": "7440-48-4",
      "batteryMaterialMass": 7100.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Manganese",
      "batteryMaterialIdentifier": "7439-96-5",
      "batteryMaterialMass": 6700.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Cathode"
      }
    },
    {
      "batteryMaterialName": "Natural graphite",
      "batteryMaterialIdentifier": "7782-42-5",
      "batteryMaterialMass": 88000.0,
      "isCriticalRawMaterial": true,
      "batteryMaterialLocation": {
        "componentName": "Anode"
      }
    }
  ],
  "hazardousSubstances": [
    {
      "hazardousSubstanceName": "Lithium hexafluorophosphate",
      "hazardousSubstanceIdentifier": "21324-40-3",
      "hazardousSubstanceClass": "AcuteToxicity",
      "hazardousSubstanceConcentration": 1.2,
      "hazardousSubstanceImpact": [
        "H301: Toxic if swallowed",
        "H314: Causes severe skin burns and eye damage",
        "H372: Causes damage to organs through prolonged or repeated exposure"
      ],
      "hazardousSubstanceLocation": {
        "componentName": "Electrolyte"
      }
    },
    {
      "hazardousSubstanceName": "Ethylene carbonate",
      "hazardousSubstanceIdentifier": "96-49-1",
      "hazardousSubstanceClass": "EyeDamageOrIrritation",
      "hazardousSubstanceConcentration": 2.5,
      "hazardousSubstanceImpact": [
        "H319: Causes serious eye irritation"
      ],
      "hazardousSubstanceLocation": {
        "componentName": "Electrolyte"
      }
    }
  ],
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (shortName NMC, clearName 'Lithium nickel manganese cobalt oxides', Lithium with CAS 7439-93-2, isCriticalRawMaterial true); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/MaterialComposition/context.jsonld"
  ]
}
```

</details>

#### MaterialComposition NGSI-LD normalized Example

Here is an example of a MaterialComposition in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MaterialComposition:bmwk-123456687678",
  "type": "MaterialComposition",
  "refGeneralProductInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "batteryChemistry": {
    "type": "Property",
    "value": {
      "shortName": "NMC",
      "clearName": "Lithium nickel manganese cobalt oxides"
    }
  },
  "batteryMaterials": {
    "type": "Property",
    "value": [
      {
        "batteryMaterialName": "Lithium",
        "batteryMaterialIdentifier": "7439-93-2",
        "batteryMaterialMass": 9500.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Nickel",
        "batteryMaterialIdentifier": "7440-02-0",
        "batteryMaterialMass": 57000.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Cobalt",
        "batteryMaterialIdentifier": "7440-48-4",
        "batteryMaterialMass": 7100.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Manganese",
        "batteryMaterialIdentifier": "7439-96-5",
        "batteryMaterialMass": 6700.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Cathode"
        }
      },
      {
        "batteryMaterialName": "Natural graphite",
        "batteryMaterialIdentifier": "7782-42-5",
        "batteryMaterialMass": 88000.0,
        "isCriticalRawMaterial": true,
        "batteryMaterialLocation": {
          "componentName": "Anode"
        }
      }
    ]
  },
  "hazardousSubstances": {
    "type": "Property",
    "value": [
      {
        "hazardousSubstanceName": "Lithium hexafluorophosphate",
        "hazardousSubstanceIdentifier": "21324-40-3",
        "hazardousSubstanceClass": "AcuteToxicity",
        "hazardousSubstanceConcentration": 1.2,
        "hazardousSubstanceImpact": [
          "H301: Toxic if swallowed",
          "H314: Causes severe skin burns and eye damage",
          "H372: Causes damage to organs through prolonged or repeated exposure"
        ],
        "hazardousSubstanceLocation": {
          "componentName": "Electrolyte"
        }
      },
      {
        "hazardousSubstanceName": "Ethylene carbonate",
        "hazardousSubstanceIdentifier": "96-49-1",
        "hazardousSubstanceClass": "EyeDamageOrIrritation",
        "hazardousSubstanceConcentration": 2.5,
        "hazardousSubstanceImpact": [
          "H319: Causes serious eye irritation"
        ],
        "hazardousSubstanceLocation": {
          "componentName": "Electrolyte"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (shortName NMC, clearName 'Lithium nickel manganese cobalt oxides', Lithium with CAS 7439-93-2, isCriticalRawMaterial true); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/MaterialComposition/context.jsonld"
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
