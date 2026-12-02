<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SupplyChainDueDiligence
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Data model for Battery due diligence Copyright ? 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#SupplyChainDueDiligence. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SupplyChainDueDiligence'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `refGeneralProductInformation[uri]`: Not a Battery Pass term (Smart Data Models addition). Reference to the GeneralProductInformation entity of the same battery passport, which carries the product and passport identifiers. The Battery Pass aspects themselves have no shared identifier field; in the source they are tied together by the passport that contains them.
- `supplyChainDueDiligenceReport[uri]`: The battery passport must include the �information on responsible sourcing as indicated in the report on its due diligence policy referred to in BattReg Article 52(3)�. The due diligence report must be accessible free of charge to the public via the battery passport and also on the internet. The report and hence also the information in the battery passport must provide data and information on four aspects: - Supply chain due diligence policy: steps taken by the economic operator to comply with the requirements of Article 49. - Risk management plan: steps taken by the economic operator to comply with the requirements of Article 50, including findings of significant adverse impacts. - Summary report of the third-party verification carried out (Article 51). - An elaboration on access to information, public participation in decision-making and access to justice. DIN DKE Spec 99100 chapter reference: 6.4.2. Model: [urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#supplyChainDueDiligenceReport](urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#supplyChainDueDiligenceReport)
- `thirdPartyAussurances[uri]`: As a non-mandatory data attribute the battery passport should contain information on third-party supply chain assurances such as certifications, of recognised supply chain schemes. Based on the provided guidance, explore which and how to best make third-party assurances available via the battery passport DIN DKE Spec 99100 chapter reference: 6.4.3. Model: [urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#thirdPartyAussurances](urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#thirdPartyAussurances)
- `supplyChainIndicies[number]`: As a non-mandatory data attribute the battery passport should contain supply chain indices to allow easy assessment for consumers on level of responsible sourcing. ESGE+ indices under development by the GBA (Global Battery Alliance), scoring and benchmarking sustainability performance. Once developed, explore how to best make the indices available via the battery passport. DIN DKE Spec 99100 chapter reference: 6.4.4. Model: [urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#supplyChainIndicies](urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#supplyChainIndicies)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `refGeneralProductInformation`
- `supplyChainDueDiligenceReport`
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
SupplyChainDueDiligence:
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
      - SupplyChainDueDiligence
      description: NGSI-LD Entity type. It must be equal to 'SupplyChainDueDiligence'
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
    supplyChainDueDiligenceReport:
      type: string
      format: uri
      description: |-
        The battery passport must include the �information on responsible sourcing as indicated in the report on its due diligence policy referred to in BattReg Article 52(3)�.

        The due diligence report must be accessible free of charge to the public via the battery passport and also on the internet.

        The report and hence also the information in the battery passport must provide data and information on four aspects:
        - Supply chain due diligence policy: steps taken by the economic operator to comply with the requirements of Article 49.
        - Risk management plan: steps taken by the economic operator to comply with the requirements of Article 50, including findings of significant adverse impacts.
        - Summary report of the third-party verification carried out (Article 51).
        - An elaboration on access to information, public participation in decision-making and access to justice.

        DIN DKE Spec 99100 chapter reference: 6.4.2
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#supplyChainDueDiligenceReport
    thirdPartyAussurances:
      type: string
      format: uri
      description: |-
        As a non-mandatory data attribute the battery passport should contain information on third-party supply chain assurances such as certifications, of recognised supply chain schemes. Based on the provided guidance, explore which and how to best make third-party assurances available via the battery passport

        DIN DKE Spec 99100 chapter reference: 6.4.3
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#thirdPartyAussurances
    supplyChainIndicies:
      type: number
      description: |-
        As a non-mandatory data attribute the battery passport should contain supply chain indices to allow easy assessment for consumers on level of responsible sourcing. ESGE+ indices under development by the GBA (Global Battery Alliance), scoring and benchmarking sustainability performance. Once developed, explore how to best make the indices available via the battery passport.

        DIN DKE Spec 99100 chapter reference: 6.4.4
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#supplyChainIndicies
  type: object
  description: |-
    Data model for Battery due diligence

    Copyright ? 2024 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.SupplyChainDueDiligence:1.2.0#SupplyChainDueDiligence. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)
  required:
  - id
  - type
  - supplyChainDueDiligenceReport
  - refGeneralProductInformation
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/SupplyChainDueDiligence/schema.json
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

#### SupplyChainDueDiligence NGSI-v2 key-values Example

Here is an example of a SupplyChainDueDiligence in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyChainDueDiligence:bmwk-123456687678",
  "type": "SupplyChainDueDiligence",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "supplyChainDueDiligenceReport": "https://www.example.com/battery-passport/123456687678/supply-chain-due-diligence-report-2026.pdf",
  "thirdPartyAussurances": "https://www.example.com/battery-passport/123456687678/third-party-assurances.pdf",
  "supplyChainIndicies": 72.0,
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (none in this aspect); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### SupplyChainDueDiligence NGSI-v2 normalized Example

Here is an example of a SupplyChainDueDiligence in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyChainDueDiligence:bmwk-123456687678",
  "type": "SupplyChainDueDiligence",
  "refGeneralProductInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "supplyChainDueDiligenceReport": {
    "type": "URL",
    "value": "https://www.example.com/battery-passport/123456687678/supply-chain-due-diligence-report-2026.pdf"
  },
  "thirdPartyAussurances": {
    "type": "URL",
    "value": "https://www.example.com/battery-passport/123456687678/third-party-assurances.pdf"
  },
  "supplyChainIndicies": {
    "type": "Number",
    "value": 72.0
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

#### SupplyChainDueDiligence NGSI-LD key-values Example

Here is an example of a SupplyChainDueDiligence in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyChainDueDiligence:bmwk-123456687678",
  "type": "SupplyChainDueDiligence",
  "refGeneralProductInformation": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "supplyChainDueDiligenceReport": "https://www.example.com/battery-passport/123456687678/supply-chain-due-diligence-report-2026.pdf",
  "thirdPartyAussurances": "https://www.example.com/battery-passport/123456687678/third-party-assurances.pdf",
  "supplyChainIndicies": 72.0,
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (none in this aspect); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/SupplyChainDueDiligence/context.jsonld"
  ]
}
```

</details>

#### SupplyChainDueDiligence NGSI-LD normalized Example

Here is an example of a SupplyChainDueDiligence in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SupplyChainDueDiligence:bmwk-123456687678",
  "type": "SupplyChainDueDiligence",
  "refGeneralProductInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678"
  },
  "supplyChainDueDiligenceReport": {
    "type": "Relationship",
    "object": "https://www.example.com/battery-passport/123456687678/supply-chain-due-diligence-report-2026.pdf"
  },
  "thirdPartyAussurances": {
    "type": "Relationship",
    "object": "https://www.example.com/battery-passport/123456687678/third-party-assurances.pdf"
  },
  "supplyChainIndicies": {
    "type": "Property",
    "value": 72.0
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/SupplyChainDueDiligence/context.jsonld"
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
