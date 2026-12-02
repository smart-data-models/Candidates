<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Circularity
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Dismantling information (including at least: exploded diagrams of the battery system/pack showing the location of battery cells; disassembly sequences; type and number of fastening techniques to be unlocked; tools required for disassembly; warnings if risk of damaging parts exists; amount of cells used and layout); part numbers for components and contact details of sources for replacement spares; safety measures (Annex XIII (2b-d)); usable extinguishing agent (Annex VI, Part A(9)). 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is licensed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold commercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.Circularity:1.2.0#Circularity. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Circularity'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refGeneralProductInformation[uri]`: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
- `dismantlingAndRemovalInformation[array]`: Dismantling and Removal information, including at least:- Exploded diagrams of the battery system/pack showing the location of battery cells- Disassembly sequences- Type and number of fastening techniques to be unlocked- Tools required for disassembly- Warnings if risk of damaging parts exists- Amount of cells used and layout. BR Annex XIII (2c) DIN DKE Spec 99100 chapter reference: 6.6.1.2. Model: [urn:samm:io.BatteryPass.Circularity:1.2.0#dismantlingAndRemovalInformation](urn:samm:io.BatteryPass.Circularity:1.2.0#dismantlingAndRemovalInformation)
- `sparePartSources[array]`: Contact details of sources for replacement spares. Postal address, including name and brand names, postal code and place, street and number, country, telephone, if any. BR Annex XIII (2b) DIN DKE Spec 99100 chapter reference: 6.6.1.3. Model: [urn:samm:io.BatteryPass.Circularity:1.2.0#sparePartSources](urn:samm:io.BatteryPass.Circularity:1.2.0#sparePartSources)
- `recycledContent[array]`: Share of material recovered from waste present in active materials for each battery model per year and per manufacturing plant. DIN DKE Spec 99100 chapter reference: 6.6.2.3 - 6.6.2.10. Model: [urn:samm:io.BatteryPass.Circularity:1.2.0#recycledContent](urn:samm:io.BatteryPass.Circularity:1.2.0#recycledContent)
- `safetyMeasures[object]`: Safety measures and instructions should also take past negative and extreme events as well as the separate data attributes ?battery status? and ?battery composition/chemistry? into account. DIN DKE Spec 99100 chapter reference: 6.6.1.5. Model: [urn:samm:io.BatteryPass.Circularity:1.2.0#safetyMeasures](urn:samm:io.BatteryPass.Circularity:1.2.0#safetyMeasures)
  - `safetyInstructions[uri]`: - Safety measures. - Necessary safety instructions to handle waste batteries, including in relation to the risks associated with, and the handling of, batteries containing lithium.
  - `extinguishingAgents[array]`: Usable extinguishing agents refering to classes of extinguishers (A, B, C, D, K).EUBR: Annex XIII (1a) ? Annex VI Part A (9)
- `endOfLifeInformation[object]`: Producer or producer responsibility organisations shall make information available to distributors and end-users on: the role of end-users in contributing to waste prevention, including by information on good practices and recommendations concerning the use of batteries aiming at extending their use phase and the possibilities of re-use, preparing for re-use, preparing for repurpose, repurposing and remanufacturing. DIN DKE Spec 99100 chapter reference: 6.6.3.2 - 6.6.3.4. Model: [urn:samm:io.BatteryPass.Circularity:1.2.0#endOfLifeInformation](urn:samm:io.BatteryPass.Circularity:1.2.0#endOfLifeInformation)
  - `wastePrevention[uri]`: Prevention and management of waste batteries: Point (a) of Article 60(1): Information on the role of end-users in contributing to waste prevention, including by information on good practices and recommendations concerning the use of batteries aiming at extending their use phase and the possibilities of re-use, preparing for re-use, preparing for repurpose, repurposing and remanufacturing
  - `separateCollection[uri]`: Prevention and management of waste batteries: Point (b) of Article 60(1): Information on the role of end-users in contributing to the separate collection of waste batteries in accordance with their obligations under Article 51 so as to allow their treatment
  - `informationOnCollection[uri]`: Prevention and management of waste batteries: Point (c) of Article 60(1): information on the separate collection, the take back, the collection points and preparing for re-use, preparing for repurposing, and recycling operations available for waste batteries
- `renewableContent[number]`: Share of renewable material content. A renewable material is a material made of natural resources that can be replenished. DIN DKE Spec 99100 chapter reference: 6.6.2.11 Units: 'percent' (SAMM unit, as declared in the source). Model: [urn:samm:io.BatteryPass.Circularity:1.2.0#renewableContent](urn:samm:io.BatteryPass.Circularity:1.2.0#renewableContent)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `dismantlingAndRemovalInformation`
- `endOfLifeInformation`
- `id`
- `recycledContent`
- `refGeneralProductInformation`
- `renewableContent`
- `safetyMeasures`
- `sparePartSources`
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
Circularity:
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
      - Circularity
      description: NGSI-LD Entity type. It must be equal to 'Circularity'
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
    dismantlingAndRemovalInformation:
      description: |-
        Dismantling and Removal information, including at least:- Exploded diagrams of the battery system/pack showing the location of battery cells- Disassembly sequences- Type and number of fastening techniques to be unlocked- Tools required for disassembly- Warnings if risk of damaging parts exists- Amount of cells used and layout. BR Annex XIII (2c)

        DIN DKE Spec 99100 chapter reference: 6.6.1.2
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Circularity:1.2.0#dismantlingAndRemovalInformation
      type: array
      items:
        description: 'Dismantling and Removal information, including at least:- Exploded diagrams of the battery system/pack showing the location of battery cells- Disassembly sequences- Type and number of fastening techniques to be unlocked- Tools required for disassembly- Warnings if risk of damaging parts exists- Amount of cells used and layoutEUBR: Annex XIII (2c)'
        type: object
        properties:
          documentType:
            type: string
            enum:
            - BillOfMaterial
            - Model3D
            - DismantlingManual
            - RemovalManual
            - OtherManual
            - Drawing
            description: Describes type for document e.g. Dismantling manual
          mimeType:
            type: string
            description: Defines internet media typ to determin how to interpret the documentURL
          documentURL:
            type: string
            format: uri
            description: Link to document
        required:
        - documentType
        - mimeType
        - documentURL
    sparePartSources:
      type: array
      items:
        description: The part numbers for components should be provided together with the postal address, e-mail address and web address of the sources for spare parts.
        type: object
        properties:
          nameOfSupplier:
            type: string
            description: Name of Supplier
          addressOfSupplier:
            type: object
            properties:
              addressCountry:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
              postalCode:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
              streetAddress:
                type: string
                description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
            required:
            - addressCountry
            - postalCode
            - streetAddress
            description: Postal address of supplier for spare parts.
          emailAddressOfSupplier:
            type: string
            description: E-mail address of supplier for spare parts.
            pattern: ^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$
          supplierWebAddress:
            type: string
            format: uri
            description: Web address of supplier for spare parts.
          components:
            description: Components available at supplier
            type: array
            items:
              type: object
              properties:
                partName:
                  type: string
                  description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
                partNumber:
                  type: string
                  description: Part Number of Component
              required:
              - partName
              - partNumber
        required:
        - nameOfSupplier
        - addressOfSupplier
        - emailAddressOfSupplier
        - supplierWebAddress
        - components
      description: |-
        Contact details of sources for replacement spares. Postal address, including name and brand names, postal code and place, street and number, country, telephone, if any. BR Annex XIII (2b)

        DIN DKE Spec 99100 chapter reference: 6.6.1.3
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Circularity:1.2.0#sparePartSources
    recycledContent:
      type: array
      items:
        description: |-
          A battery passport must include recycled content information.

          The content information must include the percentage share of nickel that is present in active materials and that has been recovered from battery manufacturing waste, for each battery model per year and per manufacturing plant.
        type: object
        properties:
          preConsumerShare:
            type: number
            maximum: 100.0
            minimum: 0.0
            description: Recycled material share from pre-consumer waste (manufacturing waste, excluding run-around scrap) of the active material
            x-ngsi:
              units: percent (SAMM unit, as declared in the source).
          recycledMaterial:
            type: string
            enum:
            - Cobalt
            - Nickel
            - Lithium
            - Lead
            description: Name of recycled material
          postConsumerShare:
            type: number
            maximum: 100.0
            minimum: 0.0
            description: Recycled material share from post-consumer waste (end-of-life scrap) of the active material
            x-ngsi:
              units: percent (SAMM unit, as declared in the source).
        required:
        - preConsumerShare
        - recycledMaterial
        - postConsumerShare
      description: |-
        Share of material recovered from waste present in active materials for each battery model per year and per manufacturing plant.

        DIN DKE Spec 99100 chapter reference:  6.6.2.3 - 6.6.2.10
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Circularity:1.2.0#recycledContent
    safetyMeasures:
      type: object
      description: |-
        Safety measures and instructions should also take past negative and extreme events as well as the separate data attributes ?battery status? and ?battery composition/chemistry? into account.

        DIN DKE Spec 99100 chapter reference: 6.6.1.5
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Circularity:1.2.0#safetyMeasures
      properties:
        safetyInstructions:
          type: string
          format: uri
          description: '- Safety measures. - Necessary safety instructions to handle waste batteries, including in relation to the risks associated with, and the handling of, batteries containing lithium.'
        extinguishingAgents:
          type: array
          items:
            type: string
          description: 'Usable extinguishing agents refering to classes of extinguishers (A, B, C, D, K).EUBR: Annex XIII (1a) ? Annex VI Part A (9)'
      required:
      - safetyInstructions
      - extinguishingAgents
    endOfLifeInformation:
      type: object
      properties:
        wastePrevention:
          type: string
          format: uri
          description: 'Prevention and management of waste batteries: Point (a) of Article 60(1): Information on the role of end-users in contributing to waste prevention, including by information on good practices and recommendations concerning the use of batteries aiming at extending their use phase and the possibilities of re-use, preparing for re-use, preparing for repurpose, repurposing and remanufacturing'
        separateCollection:
          type: string
          format: uri
          description: 'Prevention and management of waste batteries: Point (b) of Article 60(1): Information on the role of end-users in contributing to the separate collection of waste batteries in accordance with their obligations under Article 51 so as to allow their treatment'
        informationOnCollection:
          type: string
          format: uri
          description: 'Prevention and management of waste batteries: Point (c) of Article 60(1): information on the separate collection, the take back, the collection points and preparing for re-use, preparing for repurposing, and recycling operations available for waste batteries'
      required:
      - wastePrevention
      - separateCollection
      - informationOnCollection
      description: |-
        Producer or producer responsibility organisations shall make information available to distributors and end-users on: the role of end-users in contributing to waste prevention, including by information on good practices and recommendations concerning the use of batteries aiming at extending their use phase and the possibilities of re-use, preparing for re-use, preparing for repurpose, repurposing and remanufacturing.

        DIN DKE Spec 99100 chapter reference: 6.6.3.2 - 6.6.3.4
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Circularity:1.2.0#endOfLifeInformation
    renewableContent:
      type: number
      description: "Share of renewable material content. A renewable material is a material made of natural resources that can be replenished. \n\nDIN DKE Spec 99100 chapter reference: 6.6.2.11 Units: 'percent' (SAMM unit, as declared in the source)."
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.Circularity:1.2.0#renewableContent
  type: object
  description: 'Dismantling information (including at least: exploded diagrams of the battery system/pack showing the location of battery cells; disassembly sequences; type and number of fastening techniques to be unlocked; tools required for disassembly; warnings if risk of damaging parts exists; amount of cells used and layout); part numbers for components and contact details of sources for replacement spares; safety measures (Annex XIII (2b-d)); usable extinguishing agent (Annex VI, Part A(9)). 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is licensed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold commercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.Circularity:1.2.0#Circularity. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)'
  required:
  - id
  - type
  - dismantlingAndRemovalInformation
  - sparePartSources
  - recycledContent
  - safetyMeasures
  - endOfLifeInformation
  - renewableContent
  - refGeneralProductInformation
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/Circularity/schema.json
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

#### Circularity NGSI-v2 key-values Example

Here is an example of a Circularity in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Circularity:bmwk-123456687678",
  "type": "Circularity",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "dismantlingAndRemovalInformation": [
    {
      "documentType": "DismantlingManual",
      "mimeType": "application/pdf",
      "documentURL": "https://www.example.com/battery-passport/123456687678/dismantling-manual.pdf"
    },
    {
      "documentType": "BillOfMaterial",
      "mimeType": "text/csv",
      "documentURL": "https://www.example.com/battery-passport/123456687678/bill-of-material.csv"
    }
  ],
  "sparePartSources": [
    {
      "nameOfSupplier": "Example Battery Service GmbH",
      "addressOfSupplier": {
        "streetAddress": "Werkstrasse 12",
        "postalCode": "70173",
        "addressCountry": "DE"
      },
      "emailAddressOfSupplier": "spareparts@example.com",
      "supplierWebAddress": "https://www.example.com/spare-parts",
      "components": [
        {
          "partName": "Cell",
          "partNumber": "CELL-NMC-67AH-01"
        },
        {
          "partName": "Battery management system",
          "partNumber": "BMS-108S-02"
        }
      ]
    }
  ],
  "recycledContent": [
    {
      "recycledMaterial": "Cobalt",
      "preConsumerShare": 4.0,
      "postConsumerShare": 12.0
    },
    {
      "recycledMaterial": "Nickel",
      "preConsumerShare": 2.0,
      "postConsumerShare": 5.0
    },
    {
      "recycledMaterial": "Lithium",
      "preConsumerShare": 1.0,
      "postConsumerShare": 5.5
    }
  ],
  "safetyMeasures": {
    "safetyInstructions": "https://www.example.com/battery-passport/123456687678/safety-instructions.pdf",
    "extinguishingAgents": [
      "A"
    ]
  },
  "endOfLifeInformation": {
    "wastePrevention": "https://www.example.com/battery-passport/123456687678/waste-prevention.html",
    "separateCollection": "https://www.example.com/battery-passport/123456687678/separate-collection.html",
    "informationOnCollection": "https://www.example.com/battery-passport/123456687678/collection-points.html"
  },
  "renewableContent": 3.5,
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (partName Cell); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### Circularity NGSI-v2 normalized Example

Here is an example of a Circularity in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Circularity:bmwk-123456687678",
  "type": "Circularity",
  "refGeneralProductInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "dismantlingAndRemovalInformation": {
    "type": "StructuredValue",
    "value": [
      {
        "documentType": "DismantlingManual",
        "mimeType": "application/pdf",
        "documentURL": "https://www.example.com/battery-passport/123456687678/dismantling-manual.pdf"
      },
      {
        "documentType": "BillOfMaterial",
        "mimeType": "text/csv",
        "documentURL": "https://www.example.com/battery-passport/123456687678/bill-of-material.csv"
      }
    ]
  },
  "sparePartSources": {
    "type": "StructuredValue",
    "value": [
      {
        "nameOfSupplier": "Example Battery Service GmbH",
        "addressOfSupplier": {
          "streetAddress": "Werkstrasse 12",
          "postalCode": "70173",
          "addressCountry": "DE"
        },
        "emailAddressOfSupplier": "spareparts@example.com",
        "supplierWebAddress": "https://www.example.com/spare-parts",
        "components": [
          {
            "partName": "Cell",
            "partNumber": "CELL-NMC-67AH-01"
          },
          {
            "partName": "Battery management system",
            "partNumber": "BMS-108S-02"
          }
        ]
      }
    ]
  },
  "recycledContent": {
    "type": "StructuredValue",
    "value": [
      {
        "recycledMaterial": "Cobalt",
        "preConsumerShare": 4.0,
        "postConsumerShare": 12.0
      },
      {
        "recycledMaterial": "Nickel",
        "preConsumerShare": 2.0,
        "postConsumerShare": 5.0
      },
      {
        "recycledMaterial": "Lithium",
        "preConsumerShare": 1.0,
        "postConsumerShare": 5.5
      }
    ]
  },
  "safetyMeasures": {
    "type": "StructuredValue",
    "value": {
      "safetyInstructions": "https://www.example.com/battery-passport/123456687678/safety-instructions.pdf",
      "extinguishingAgents": [
        "A"
      ]
    }
  },
  "endOfLifeInformation": {
    "type": "StructuredValue",
    "value": {
      "wastePrevention": "https://www.example.com/battery-passport/123456687678/waste-prevention.html",
      "separateCollection": "https://www.example.com/battery-passport/123456687678/separate-collection.html",
      "informationOnCollection": "https://www.example.com/battery-passport/123456687678/collection-points.html"
    }
  },
  "renewableContent": {
    "type": "Number",
    "value": 3.5
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (partName Cell); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  }
}
```

</details>

#### Circularity NGSI-LD key-values Example

Here is an example of a Circularity in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Circularity:bmwk-123456687678",
  "type": "Circularity",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "dismantlingAndRemovalInformation": [
    {
      "documentType": "DismantlingManual",
      "mimeType": "application/pdf",
      "documentURL": "https://www.example.com/battery-passport/123456687678/dismantling-manual.pdf"
    },
    {
      "documentType": "BillOfMaterial",
      "mimeType": "text/csv",
      "documentURL": "https://www.example.com/battery-passport/123456687678/bill-of-material.csv"
    }
  ],
  "sparePartSources": [
    {
      "nameOfSupplier": "Example Battery Service GmbH",
      "addressOfSupplier": {
        "streetAddress": "Werkstrasse 12",
        "postalCode": "70173",
        "addressCountry": "DE"
      },
      "emailAddressOfSupplier": "spareparts@example.com",
      "supplierWebAddress": "https://www.example.com/spare-parts",
      "components": [
        {
          "partName": "Cell",
          "partNumber": "CELL-NMC-67AH-01"
        },
        {
          "partName": "Battery management system",
          "partNumber": "BMS-108S-02"
        }
      ]
    }
  ],
  "recycledContent": [
    {
      "recycledMaterial": "Cobalt",
      "preConsumerShare": 4.0,
      "postConsumerShare": 12.0
    },
    {
      "recycledMaterial": "Nickel",
      "preConsumerShare": 2.0,
      "postConsumerShare": 5.0
    },
    {
      "recycledMaterial": "Lithium",
      "preConsumerShare": 1.0,
      "postConsumerShare": 5.5
    }
  ],
  "safetyMeasures": {
    "safetyInstructions": "https://www.example.com/battery-passport/123456687678/safety-instructions.pdf",
    "extinguishingAgents": [
      "A"
    ]
  },
  "endOfLifeInformation": {
    "wastePrevention": "https://www.example.com/battery-passport/123456687678/waste-prevention.html",
    "separateCollection": "https://www.example.com/battery-passport/123456687678/separate-collection.html",
    "informationOnCollection": "https://www.example.com/battery-passport/123456687678/collection-points.html"
  },
  "renewableContent": 3.5,
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (partName Cell); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/Circularity/context.jsonld"
  ]
}
```

</details>

#### Circularity NGSI-LD normalized Example

Here is an example of a Circularity in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Circularity:bmwk-123456687678",
  "type": "Circularity",
  "refGeneralProductInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "dismantlingAndRemovalInformation": {
    "type": "Property",
    "value": [
      {
        "documentType": "DismantlingManual",
        "mimeType": "application/pdf",
        "documentURL": "https://www.example.com/battery-passport/123456687678/dismantling-manual.pdf"
      },
      {
        "documentType": "BillOfMaterial",
        "mimeType": "text/csv",
        "documentURL": "https://www.example.com/battery-passport/123456687678/bill-of-material.csv"
      }
    ]
  },
  "sparePartSources": {
    "type": "Property",
    "value": [
      {
        "nameOfSupplier": "Example Battery Service GmbH",
        "addressOfSupplier": {
          "streetAddress": "Werkstrasse 12",
          "postalCode": "70173",
          "addressCountry": "DE"
        },
        "emailAddressOfSupplier": "spareparts@example.com",
        "supplierWebAddress": "https://www.example.com/spare-parts",
        "components": [
          {
            "partName": "Cell",
            "partNumber": "CELL-NMC-67AH-01"
          },
          {
            "partName": "Battery management system",
            "partNumber": "BMS-108S-02"
          }
        ]
      }
    ]
  },
  "recycledContent": {
    "type": "Property",
    "value": [
      {
        "recycledMaterial": "Cobalt",
        "preConsumerShare": 4.0,
        "postConsumerShare": 12.0
      },
      {
        "recycledMaterial": "Nickel",
        "preConsumerShare": 2.0,
        "postConsumerShare": 5.0
      },
      {
        "recycledMaterial": "Lithium",
        "preConsumerShare": 1.0,
        "postConsumerShare": 5.5
      }
    ]
  },
  "safetyMeasures": {
    "type": "Property",
    "value": {
      "safetyInstructions": "https://www.example.com/battery-passport/123456687678/safety-instructions.pdf",
      "extinguishingAgents": [
        "A"
      ]
    }
  },
  "endOfLifeInformation": {
    "type": "Property",
    "value": {
      "wastePrevention": "https://www.example.com/battery-passport/123456687678/waste-prevention.html",
      "separateCollection": "https://www.example.com/battery-passport/123456687678/separate-collection.html",
      "informationOnCollection": "https://www.example.com/battery-passport/123456687678/collection-points.html"
    }
  },
  "renewableContent": {
    "type": "Property",
    "value": 3.5
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (partName Cell); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/Circularity/context.jsonld"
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
