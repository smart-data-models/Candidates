<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GeneralProductInformation
=================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Mandatory data: Product identification; manufacturer?s identification; manufacturing place; manufacturing date; battery category; battery weight; battery status (Annex VI, Part A and Annex XIII) Copyright ? 2023 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#GeneralProductInformation. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity. Built as urn:ngsi-ld:&lt;type&gt;:&lt;battery passport id&gt;, the same suffix for every aspect of one passport.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GeneralProductInformation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `productIdentifier[string]`: Unique identifier allowing for the unambiguous identification of each individual battery and hence each corresponding battery passport (exploration of a potential additional battery passport identifier (not requried per Battery Regulation) ongoing). DIN DKE Spec chapter reference: 6.1.2.2. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#productIdentifier](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#productIdentifier)
- `batteryPassportIdentifier[string]`: Unique identifier allowing for the unambiguous identification of each individual battery and hence each corresponding battery passport (exploration of a potential additional battery passport identifier (not requried per Battery Regulation) ongoing). Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryPassportIdentifier](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryPassportIdentifier)
- `batteryCategory[string]`: Categories relevant for the battery passport: LMT battery, ?electric vehicle battery, stationary or other industrial battery &gt;2kWh. DIN DKE Spec chapter reference: 6.1.3.5. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryCategory](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryCategory)
- `manufacturerInformation[object]`: Unambiguous identification of the manufacturer of the battery, suggested via a unique operator identifier (as unique string of characters for the identification of actors involved in the value chain of products, ESPR Art. 2(32)). DIN DKE Spec chapter reference: 6.1.2.4. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturerInformation](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturerInformation)
  - `contactName[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
  - `postalAddress[object]`
  - `identifier[string]`: Not demanded by the EU Battery Regulation
  - `emailAddress[string]`: email address
  - `webAddress[uri]`: Web address.
- `manufacturingDate[date-time]`: The manufacturing date should not only relate to the battery model, but to the battery item. The date code should comply with DIN ISO 8601 1:2020 12 and ISO 8601 2:2019. DIN DKE Spec chapter reference: 6.1.3.2. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturingDate](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturingDate)
- `batteryStatus[string]`: Lifecycle status of the battery. Status defined from a list, with the options suggested as follows: 'original', 'repurposed', 'reused', 'remanufactured', 'waste'. DIN DKE Spec chapter reference: 6.1.3.7. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryStatus](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryStatus)
- `batteryMass[number]`: Mass of the entire battery in kilograms. Voluntary: if the battery is defined on pack or module level: also weight of the modules and/or cells. DIN DKE Spec chapter reference: 6.1.3.6 Units: 'kilogram' (SAMM unit, as declared in the source). Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryMass](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryMass)
- `manufacturingPlace[object]`: Unambiguous identification of the manufacturing facility (e.g. country, city, street, building (if needed)), suggested via a unique facility identifier (as unique string of characters for the identification of locations or buildings involved in the value chain of a product or used by actors involved in the value chain of a product, ESPR Art. 2(33)). DIN DKE Spec chapter reference: 6.1.3.1. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturingPlace](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturingPlace)
  - `addressCountry[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
  - `postalCode[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
  - `streetAddress[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
- `operatorInformation[object]`: State the name, trade name or mark, postal address, web ad-dress, e-mail address. Suggested reporting via a unique operator identifier (see requirements of unique battery identifier). DIN DKE Spec chapter reference: 6.1.2.3. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#operatorInformation](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#operatorInformation)
  - `contactName[string]`: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
  - `postalAddress[object]`
  - `identifier[string]`: Not demanded by the EU Battery Regulation
  - `emailAddress[string]`: email address
  - `webAddress[uri]`: Web address.
- `puttingIntoService[string]`: Where appropriate, the battery passport must include information on the date of putting the battery into service. BR Annex VI Part A (1); Art. 3(33); Art. 38(7); ESPR Art. 2(32) DIN DKE Spec chapter reference: 6.1.3.3. Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#puttingIntoService](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#puttingIntoService)
- `warrentyPeriod[string]`: The battery passport must include information about the period for which the commercial warranty applies. DIN DKE Spec chapter reference: 6.1.3.4 Units: 'month' (SAMM unit, as declared in the source). Model: [urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#warrentyPeriod](urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#warrentyPeriod)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `batteryCategory`
- `batteryMass`
- `batteryPassportIdentifier`
- `batteryStatus`
- `id`
- `manufacturerInformation`
- `manufacturingDate`
- `manufacturingPlace`
- `operatorInformation`
- `productIdentifier`
- `puttingIntoService`
- `type`
- `warrentyPeriod`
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
GeneralProductInformation:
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
      - GeneralProductInformation
      description: NGSI-LD Entity type. It must be equal to 'GeneralProductInformation'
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
    productIdentifier:
      type: string
      description: |-
        Unique identifier allowing for the unambiguous identification of each individual battery and hence each corresponding battery passport (exploration of a potential additional battery passport identifier (not requried per Battery Regulation) ongoing).
        DIN DKE Spec chapter reference: 6.1.2.2
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#productIdentifier
    batteryPassportIdentifier:
      type: string
      description: Unique identifier allowing for the unambiguous identification of each individual battery and hence each corresponding battery passport (exploration of a potential additional battery passport identifier (not requried per Battery Regulation) ongoing).
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryPassportIdentifier
      pattern: ^urn:[a-z0-9]+:[a-z0-9]+$
    batteryCategory:
      type: string
      enum:
      - lmt
      - ev
      - industrial
      - stationary
      description: |-
        Categories relevant for the battery passport: LMT battery, ?electric vehicle battery, stationary or other industrial battery >2kWh.

        DIN DKE Spec chapter reference: 6.1.3.5
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryCategory
    manufacturerInformation:
      type: object
      properties:
        contactName:
          type: string
          description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
        postalAddress:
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
        identifier:
          type: string
          description: Not demanded by the EU Battery Regulation
        emailAddress:
          type: string
          description: email address
          pattern: ^[w.-]+@[w.-]+.[A-Za-z]{2,}$
        webAddress:
          type: string
          format: uri
          description: Web address.
      required:
      - contactName
      - postalAddress
      - identifier
      description: "Unambiguous identification of the manufacturer of the battery, suggested via a unique operator identifier (as unique string of characters for the identification of actors involved in the value chain of products, ESPR Art. 2(32)). \n\nDIN DKE Spec chapter reference: 6.1.2.4"
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturerInformation
    manufacturingDate:
      type: string
      format: date-time
      description: |-
        The manufacturing date should not only relate to the battery model, but to the battery item.

        The date code should comply with DIN ISO 8601 1:2020 12 and ISO 8601 2:2019.

        DIN DKE Spec chapter reference: 6.1.3.2
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturingDate
    batteryStatus:
      type: string
      description: |-
        Lifecycle status of the battery. Status defined from a list, with the options suggested as follows: 'original', 'repurposed', 'reused', 'remanufactured', 'waste'.

        DIN DKE Spec chapter reference: 6.1.3.7
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryStatus
      enum:
      - Original
      - Repurposed
      - Reused
      - Remanufactured
      - Waste
    batteryMass:
      type: number
      description: |-
        Mass of the entire battery in kilograms. Voluntary: if the battery is defined on pack or module level: also weight of the modules and/or cells.

        DIN DKE Spec chapter reference: 6.1.3.6 Units: 'kilogram' (SAMM unit, as declared in the source).
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#batteryMass
    manufacturingPlace:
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
      description: |-
        Unambiguous identification of the manufacturing facility (e.g. country, city, street, building (if needed)), suggested via a unique facility identifier (as unique string of characters for the identification of locations or buildings involved in the value chain of a product or used by actors involved in the value chain of a product, ESPR Art. 2(33)).

        DIN DKE Spec chapter reference: 6.1.3.1
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#manufacturingPlace
    operatorInformation:
      type: object
      properties:
        contactName:
          type: string
          description: Describes a Property which contains plain text. This is intended exclusively for human readable strings, not for identifiers, measurement values, etc.
        postalAddress:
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
        identifier:
          type: string
          description: Not demanded by the EU Battery Regulation
        emailAddress:
          type: string
          description: email address
          pattern: ^[w.-]+@[w.-]+.[A-Za-z]{2,}$
        webAddress:
          type: string
          format: uri
          description: Web address.
      required:
      - contactName
      - postalAddress
      - identifier
      description: |-
        State the name, trade name or mark, postal address, web ad-dress, e-mail address. Suggested reporting via a unique operator identifier (see requirements of unique battery identifier).

        DIN DKE Spec chapter reference: 6.1.2.3
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#operatorInformation
    puttingIntoService:
      type: string
      pattern: -?([1-9][0-9]{3,}|0[0-9]{3})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])T(([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?|(24:00:00(\.0+)?))(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
      description: |-
        Where appropriate, the battery passport must include information on the date of putting the battery into service. BR Annex VI Part A (1); Art. 3(33); Art. 38(7); ESPR Art. 2(32)

        DIN DKE Spec chapter reference: 6.1.3.3
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#puttingIntoService
    warrentyPeriod:
      type: string
      pattern: --(0[1-9]|1[0-2])(Z|(\+|-)((0[0-9]|1[0-3]):[0-5][0-9]|14:00))?
      description: |-
        The battery passport must include information about the period for which the commercial warranty applies.

        DIN DKE Spec chapter reference: 6.1.3.4 Units: 'month' (SAMM unit, as declared in the source).
      x-ngsi:
        type: Property
        model: urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#warrentyPeriod
  type: object
  description: |-
    Mandatory data: Product identification; manufacturer?s identification; manufacturing place; manufacturing date; battery category; battery weight; battery status (Annex VI, Part A and Annex XIII)
    Copyright ? 2023 Circulor (for and on behalf of the Battery Pass Consortium). This work is li-censed under a Creative Commons License Attribution-NonCommercial 4.0 International (CC BY-NC 4.0). Readers may reproduce material for their own publications, as long as it is not sold com-mercially and is given appropriate attribution. (Battery Pass Data Model aspect urn:samm:io.BatteryPass.GeneralProductInformation:1.2.0#GeneralProductInformation. Structure from the SAMM-generated JSON Schema; property names, descriptions and units from the current .ttl source, with names kept verbatim, including their original spelling.)
  required:
  - id
  - type
  - productIdentifier
  - batteryPassportIdentifier
  - batteryCategory
  - manufacturerInformation
  - manufacturingDate
  - batteryStatus
  - batteryMass
  - manufacturingPlace
  - operatorInformation
  - puttingIntoService
  - warrentyPeriod
  x-version: 0.0.1
  x-model-tags: BatteryPass,BatteryPassport,DigitalProductPassport,EUBatteryRegulation,SAMM,DIN-DKE-SPEC-99100
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/GeneralProductInformation/schema.json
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

#### GeneralProductInformation NGSI-v2 key-values Example

Here is an example of a GeneralProductInformation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "type": "GeneralProductInformation",
  "batteryPassportIdentifier": "urn:bmwk:123456687678",
  "productIdentifier": "EVB-NMC-95-2026-000417",
  "batteryCategory": "ev",
  "batteryStatus": "Original",
  "batteryMass": 699.0,
  "manufacturingDate": "2026-03-02T08:00:00Z",
  "puttingIntoService": "2026-05-15T10:00:00+02:00",
  "warrentyPeriod": "--08",
  "manufacturingPlace": {
    "streetAddress": "Hindenburgstr. 10",
    "postalCode": "10719",
    "addressCountry": "DE"
  },
  "manufacturerInformation": {
    "identifier": "DE-VAT-DE999999999",
    "contactName": "Example Battery Manufacturing GmbH",
    "postalAddress": {
      "streetAddress": "Hindenburgstr. 10",
      "postalCode": "10719",
      "addressCountry": "DE"
    },
    "webAddress": "https://www.example.com/battery-manufacturer"
  },
  "operatorInformation": {
    "identifier": "DE-VAT-DE888888888",
    "contactName": "Example Motors AG",
    "postalAddress": {
      "streetAddress": "Musterallee 5",
      "postalCode": "80331",
      "addressCountry": "DE"
    },
    "webAddress": "https://www.example.com/vehicle-oem"
  },
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (batteryPassportIdentifier urn:bmwk:123456687678, batteryMass 699, batteryStatus Original, manufacturing address Hindenburgstr. 10 / 10719 / DE); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
}
```

</details>

#### GeneralProductInformation NGSI-v2 normalized Example

Here is an example of a GeneralProductInformation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "type": "GeneralProductInformation",
  "batteryPassportIdentifier": {
    "type": "Text",
    "value": "urn:bmwk:123456687678"
  },
  "productIdentifier": {
    "type": "Text",
    "value": "EVB-NMC-95-2026-000417"
  },
  "batteryCategory": {
    "type": "Text",
    "value": "ev"
  },
  "batteryStatus": {
    "type": "Text",
    "value": "Original"
  },
  "batteryMass": {
    "type": "Number",
    "value": 699.0
  },
  "manufacturingDate": {
    "type": "DateTime",
    "value": "2026-03-02T08:00:00Z"
  },
  "puttingIntoService": {
    "type": "Text",
    "value": "2026-05-15T10:00:00+02:00"
  },
  "warrentyPeriod": {
    "type": "Text",
    "value": "--08"
  },
  "manufacturingPlace": {
    "type": "StructuredValue",
    "value": {
      "streetAddress": "Hindenburgstr. 10",
      "postalCode": "10719",
      "addressCountry": "DE"
    }
  },
  "manufacturerInformation": {
    "type": "StructuredValue",
    "value": {
      "identifier": "DE-VAT-DE999999999",
      "contactName": "Example Battery Manufacturing GmbH",
      "postalAddress": {
        "streetAddress": "Hindenburgstr. 10",
        "postalCode": "10719",
        "addressCountry": "DE"
      },
      "webAddress": "https://www.example.com/battery-manufacturer"
    }
  },
  "operatorInformation": {
    "type": "StructuredValue",
    "value": {
      "identifier": "DE-VAT-DE888888888",
      "contactName": "Example Motors AG",
      "postalAddress": {
        "streetAddress": "Musterallee 5",
        "postalCode": "80331",
        "addressCountry": "DE"
      },
      "webAddress": "https://www.example.com/vehicle-oem"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (batteryPassportIdentifier urn:bmwk:123456687678, batteryMass 699, batteryStatus Original, manufacturing address Hindenburgstr. 10 / 10719 / DE); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Text",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  }
}
```

</details>

#### GeneralProductInformation NGSI-LD key-values Example

Here is an example of a GeneralProductInformation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "type": "GeneralProductInformation",
  "batteryPassportIdentifier": "urn:bmwk:123456687678",
  "productIdentifier": "EVB-NMC-95-2026-000417",
  "batteryCategory": "ev",
  "batteryStatus": "Original",
  "batteryMass": 699.0,
  "manufacturingDate": "2026-03-02T08:00:00Z",
  "puttingIntoService": "2026-05-15T10:00:00+02:00",
  "warrentyPeriod": "--08",
  "manufacturingPlace": {
    "streetAddress": "Hindenburgstr. 10",
    "postalCode": "10719",
    "addressCountry": "DE"
  },
  "manufacturerInformation": {
    "identifier": "DE-VAT-DE999999999",
    "contactName": "Example Battery Manufacturing GmbH",
    "postalAddress": {
      "streetAddress": "Hindenburgstr. 10",
      "postalCode": "10719",
      "addressCountry": "DE"
    },
    "webAddress": "https://www.example.com/battery-manufacturer"
  },
  "operatorInformation": {
    "identifier": "DE-VAT-DE888888888",
    "contactName": "Example Motors AG",
    "postalAddress": {
      "streetAddress": "Musterallee 5",
      "postalCode": "80331",
      "addressCountry": "DE"
    },
    "webAddress": "https://www.example.com/vehicle-oem"
  },
  "source": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (batteryPassportIdentifier urn:bmwk:123456687678, batteryMass 699, batteryStatus Original, manufacturing address Hindenburgstr. 10 / 10719 / DE); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain.",
  "dataProvider": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/GeneralProductInformation/context.jsonld"
  ]
}
```

</details>

#### GeneralProductInformation NGSI-LD normalized Example

Here is an example of a GeneralProductInformation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeneralProductInformation:bmwk-123456687678",
  "type": "GeneralProductInformation",
  "batteryPassportIdentifier": {
    "type": "Property",
    "value": "urn:bmwk:123456687678"
  },
  "productIdentifier": {
    "type": "Property",
    "value": "EVB-NMC-95-2026-000417"
  },
  "batteryCategory": {
    "type": "Property",
    "value": "ev"
  },
  "batteryStatus": {
    "type": "Property",
    "value": "Original"
  },
  "batteryMass": {
    "type": "Property",
    "value": 699.0
  },
  "manufacturingDate": {
    "type": "Property",
    "value": "2026-03-02T08:00:00Z"
  },
  "puttingIntoService": {
    "type": "Property",
    "value": "2026-05-15T10:00:00+02:00"
  },
  "warrentyPeriod": {
    "type": "Property",
    "value": "--08"
  },
  "manufacturingPlace": {
    "type": "Property",
    "value": {
      "streetAddress": "Hindenburgstr. 10",
      "postalCode": "10719",
      "addressCountry": "DE"
    }
  },
  "manufacturerInformation": {
    "type": "Property",
    "value": {
      "identifier": "DE-VAT-DE999999999",
      "contactName": "Example Battery Manufacturing GmbH",
      "postalAddress": {
        "streetAddress": "Hindenburgstr. 10",
        "postalCode": "10719",
        "addressCountry": "DE"
      },
      "webAddress": "https://www.example.com/battery-manufacturer"
    }
  },
  "operatorInformation": {
    "type": "Property",
    "value": {
      "identifier": "DE-VAT-DE888888888",
      "contactName": "Example Motors AG",
      "postalAddress": {
        "streetAddress": "Musterallee 5",
        "postalCode": "80331",
        "addressCountry": "DE"
      },
      "webAddress": "https://www.example.com/vehicle-oem"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no public battery passport data exists yet). One fictional 95 kWh NMC electric-vehicle battery shared by all 7 aspects. Values taken from the Battery Pass Data Model's own SAMM exampleValue entries where they exist (batteryPassportIdentifier urn:bmwk:123456687678, batteryMass 699, batteryStatus Original, manufacturing address Hindenburgstr. 10 / 10719 / DE); all other values are illustrative, chosen to be physically consistent and to satisfy the schema. URLs use the reserved example.com domain."
  },
  "dataProvider": {
    "type": "Property",
    "value": "Smart Data Models (synthetic example for the Battery Pass Data Model candidate)"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/battery-pass-data-model/models/GeneralProductInformation/context.jsonld"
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
