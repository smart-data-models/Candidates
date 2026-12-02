<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Labeling
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Data model for battery labels and conformity Copyright 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.Labels:1.2.0#Labeling. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Labeling'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refGeneralProductInformation[uri]`: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
- `declarationOfConformity[uri]`: A battery passport must include the EU declaration of conformity. The regulation specifies the following requirements regarding the EU declaration of conformity (see BattReg Annex XIII (1r) and BattReg Article 18 (2)): - The EU declaration of conformity has the model structure set out in Annex IX. - The EU declaration of conformity must contain the elements specified in the relevant modules set out in Annex VIII. - The EU declaration of conformity must be kept up to date. - It is translated into the language or languages required by the Member State in which the battery is placed or made available on the market or put into service. - It must be drawn up in electronic format and, where requested, it must be provided in paper format. DIN DKE Spec chapter reference: 6.2.7. Model: [urn:samm:io.BatteryPass.Labels:1.2.0#declarationOfConformity](urn:samm:io.BatteryPass.Labels:1.2.0#declarationOfConformity)
- `resultOfTestReport[uri]`: URL to a document that includes results of tests reports proving compliance in the market conformity assessment procedure with the requirements as per the technical documentation (Art. 7-10, Art. 12-14 and due diligence policies ). DIN DKE Spec chapter reference 6.2.8. Model: [urn:samm:io.BatteryPass.Labels:1.2.0#resultOfTestReport](urn:samm:io.BatteryPass.Labels:1.2.0#resultOfTestReport)
- `labels[array]`: 'Separate collection' or 'WEEE label' indicating that a product should not be discarded as unsorted waste but must be sent to separate collection facilities for recovery and recycling. To be printed on the physical label and displayed via the battery passport, suggested to be translated also to text to ensure machine readability. DIN DKE Spec chapter reference: 6.2.2 Separate collection 6.2.3 Material symbol for Cadmium and Lead 6.2.4 Carbon Footprint perfromance class 6.2.5 Extinguishing agent. Model: [urn:samm:io.BatteryPass.Labels:1.2.0#labels](urn:samm:io.BatteryPass.Labels:1.2.0#labels)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `declarationOfConformity`
- `id`
- `labels`
- `refGeneralProductInformation`
- `resultOfTestReport`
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
Labeling:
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
      - Labeling
      description: NGSI-LD Entity type. It must be equal to 'Labeling'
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
    declarationOfConformity:
      type: string
      format: uri
      description: |-
        A battery passport must include the EU declaration of conformity.

        The regulation specifies the following requirements regarding the EU declaration of conformity (see BattReg Annex XIII (1r) and BattReg Article 18 (2)):

        - The EU declaration of conformity has the model structure set out in Annex IX.
        - The EU declaration of conformity must contain the elements specified in the relevant modules set out in Annex VIII.
        - The EU declaration of conformity must be kept up to date.
        - It is translated into the language or languages required by the Member State in which the battery is placed or made available on the market or put into service.
        - It must be drawn up in electronic format and, where requested, it must be provided in paper format.

        DIN DKE Spec chapter reference: 6.2.7
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Labels:1.2.0#declarationOfConformity
    resultOfTestReport:
      type: string
      format: uri
      description: |-
        URL to a document that includes results of tests reports proving compliance in the market conformity assessment procedure with the requirements as per the technical documentation (Art. 7-10, Art. 12-14 and due diligence policies ).

        DIN DKE Spec chapter reference 6.2.8
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Labels:1.2.0#resultOfTestReport
    labels:
      description: "'Separate collection' or 'WEEE label' indicating that a product should not be discarded as unsorted waste but must be sent to separate collection facilities for recovery and recycling. To be printed on the physical label and displayed via the battery passport, suggested to be translated also to text to ensure machine readability.\n\nDIN DKE Spec chapter reference: \n\n6.2.2 Separate collection\n6.2.3 Material symbol for Cadmium and Lead\n6.2.4 Carbon Footprint perfromance class\n6.2.5 Extinguishing agent"
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Labels:1.2.0#labels
      type: array
      items:
        description: Entity for the definition required battery labeling
        type: object
        properties:
          labelingSymbol:
            type: string
            format: uri
            description: The path of a resource.
          labelingMeaning:
            type: object
            description: Explanation of the meaning of all symbols and labels (including separate collection; cadmium and lead; and carbon footprint and carbon footprint performance class symbols; and symbols and labels printed on batteries or their accompanying documents but not accessible via the battery passport).
          labelingSubject:
            type: string
            enum:
            - SeparateCollection
            - HazardousMaterial
            - CarbonFootPrint
            - ExtinguishingAgent
            description: Short name of required labeling subjects
        required:
        - labelingSymbol
        - labelingMeaning
        - labelingSubject
  type: object
  description: |-
    Data model for battery labels and conformity

    Copyright 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.Labels:1.2.0#Labeling. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)
  required:
  - id
  - type
  - declarationOfConformity
  - resultOfTestReport
  - labels
  - refGeneralProductInformation
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/Labeling/schema.json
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

#### Labeling NGSI-v2 key-values Example

Here is an example of a Labeling in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Labeling:bmwk-123456687678",
  "type": "Labeling",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "declarationOfConformity": "https://www.example.com/battery-passport/123456687678/eu-declaration-of-conformity.pdf",
  "resultOfTestReport": "https://www.example.com/battery-passport/123456687678/test-report-summary.pdf",
  "labels": [
    {
      "labelingSubject": "SeparateCollection",
      "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/separate-collection.svg",
      "labelingMeaning": {
        "en": "Separate Collection"
      }
    },
    {
      "labelingSubject": "CarbonFootPrint",
      "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/carbon-footprint-class-b.svg",
      "labelingMeaning": {
        "en": "Carbon footprint performance class B"
      }
    }
  ],
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (labelingMeaning 'Separate Collection'); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### Labeling NGSI-v2 normalized Example

Here is an example of a Labeling in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Labeling:bmwk-123456687678",
  "type": "Labeling",
  "refGeneralProductInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "declarationOfConformity": {
    "type": "URL",
    "value": "https://www.example.com/battery-passport/123456687678/eu-declaration-of-conformity.pdf"
  },
  "resultOfTestReport": {
    "type": "URL",
    "value": "https://www.example.com/battery-passport/123456687678/test-report-summary.pdf"
  },
  "labels": {
    "type": "StructuredValue",
    "value": [
      {
        "labelingSubject": "SeparateCollection",
        "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/separate-collection.svg",
        "labelingMeaning": {
          "en": "Separate Collection"
        }
      },
      {
        "labelingSubject": "CarbonFootPrint",
        "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/carbon-footprint-class-b.svg",
        "labelingMeaning": {
          "en": "Carbon footprint performance class B"
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (labelingMeaning 'Separate Collection'); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  }
}
```

</details>

#### Labeling NGSI-LD key-values Example

Here is an example of a Labeling in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Labeling:bmwk-123456687678",
  "type": "Labeling",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "declarationOfConformity": "https://www.example.com/battery-passport/123456687678/eu-declaration-of-conformity.pdf",
  "resultOfTestReport": "https://www.example.com/battery-passport/123456687678/test-report-summary.pdf",
  "labels": [
    {
      "labelingSubject": "SeparateCollection",
      "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/separate-collection.svg",
      "labelingMeaning": {
        "en": "Separate Collection"
      }
    },
    {
      "labelingSubject": "CarbonFootPrint",
      "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/carbon-footprint-class-b.svg",
      "labelingMeaning": {
        "en": "Carbon footprint performance class B"
      }
    }
  ],
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (labelingMeaning 'Separate Collection'); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/Labeling/context.jsonld"
  ]
}
```

</details>

#### Labeling NGSI-LD normalized Example

Here is an example of a Labeling in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Labeling:bmwk-123456687678",
  "type": "Labeling",
  "refGeneralProductInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "declarationOfConformity": {
    "type": "Relationship",
    "object": "https://www.example.com/battery-passport/123456687678/eu-declaration-of-conformity.pdf"
  },
  "resultOfTestReport": {
    "type": "Relationship",
    "object": "https://www.example.com/battery-passport/123456687678/test-report-summary.pdf"
  },
  "labels": {
    "type": "Property",
    "value": [
      {
        "labelingSubject": "SeparateCollection",
        "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/separate-collection.svg",
        "labelingMeaning": {
          "en": "Separate Collection"
        }
      },
      {
        "labelingSubject": "CarbonFootPrint",
        "labelingSymbol": "https://www.example.com/battery-passport/123456687678/symbols/carbon-footprint-class-b.svg",
        "labelingMeaning": {
          "en": "Carbon footprint performance class B"
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (labelingMeaning 'Separate Collection'); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/Labeling/context.jsonld"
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
