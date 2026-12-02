<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: NationalRegistrationProperty
====================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **National Registration Property (era:NationalRegistrationProperty's own definition, verbatim, in the source ontology): A property defined at national level by a member state for vehicle registration purposes. Each member state may define its own set of such properties, identified by a national property identifier string. This class avoids creating individual era: predicates for each member-state-specific registration field. The member state is determined by the registeringMemberState of the parent VehicleRegistrationCase.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'NationalRegistrationProperty'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `nationalPropertyIdentifier[uri]`: Identifies the national registration property by pointing to a SKOS Concept from the NationalRegistrationProperties concept scheme. Each concept carries the field name, expected datatype, and is grouped in a skos:Collection per member state. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'National Registration Properties' SKOS concept scheme (http://data.europa.eu/949/concepts/national-reg-props/NationalRegistrationProperties), 104 concepts, enumerated below from era-skos.
- `nationalPropertyValue[string]`: The actual value of this national registration property. The datatype of the literal should match the expected datatype declared via era:nationalPropertyExpectedDatatype.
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
NationalRegistrationProperty:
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
      - NationalRegistrationProperty
      description: NGSI-LD Entity type. It must be equal to 'NationalRegistrationProperty'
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
    nationalPropertyIdentifier:
      type: string
      format: uri
      description: 'Identifies the national registration property by pointing to a SKOS Concept from the NationalRegistrationProperties concept scheme. Each concept carries the field name, expected datatype, and is grouped in a skos:Collection per member state. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''National Registration Properties'' SKOS concept scheme (http://data.europa.eu/949/concepts/national-reg-props/NationalRegistrationProperties), 104 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/national-reg-props/AT/CABIN_BEDS
      - http://data.europa.eu/949/concepts/national-reg-props/AT/FOLDING_SEATS_AVAILABLE
      - http://data.europa.eu/949/concepts/national-reg-props/AT/LENGTH_VEHICLE
      - http://data.europa.eu/949/concepts/national-reg-props/AT/MAX_PERMITTED_LOAD
      - http://data.europa.eu/949/concepts/national-reg-props/AT/Remark
      - http://data.europa.eu/949/concepts/national-reg-props/AT/SEATS_AVAILABLE
      - http://data.europa.eu/949/concepts/national-reg-props/AT/SEATS_AVAILABLE_PRM
      - http://data.europa.eu/949/concepts/national-reg-props/AT/SPECIAL_EQUIPMENT
      - http://data.europa.eu/949/concepts/national-reg-props/AT/TARE_WEIGHT
      - http://data.europa.eu/949/concepts/national-reg-props/BE/MSN
      - http://data.europa.eu/949/concepts/national-reg-props/BE/NVR_VEHICLE_ID
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Cislo_jedn_prvni_registrace
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Cislo_protokolu_a_misto_TBZ
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Cislo_technickych_podminek
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Datum_TBZ
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Druhy_vyrobce_vozidla_reko
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/ETCS_softwarova_verze
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Oznaceni_vozidla_z_vyroby
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Pocet_vzduchovych_jimek
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Poznamky_k_registraci
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Rok_rekonstrukce
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Seznam_rekonstrukci
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Vyrobce_vozidla_prvni
      - http://data.europa.eu/949/concepts/national-reg-props/CZ/Zabezpecovac_ETCS_vyrobce_a_typ
      - http://data.europa.eu/949/concepts/national-reg-props/DK/JOURNAL_NUMBER
      - http://data.europa.eu/949/concepts/national-reg-props/DK/SAGSNRIBRUGTAGNTILL
      - http://data.europa.eu/949/concepts/national-reg-props/DK/SAGSNRTYPEGODK
      - http://data.europa.eu/949/concepts/national-reg-props/DK/TS_APPL_GUID
      - http://data.europa.eu/949/concepts/national-reg-props/DK/VIRKSH_KORETOJSNUMMER
      - http://data.europa.eu/949/concepts/national-reg-props/EE/CONSTRUCTIVE_SPEED
      - http://data.europa.eu/949/concepts/national-reg-props/EE/COUPLING_TYPE
      - http://data.europa.eu/949/concepts/national-reg-props/EE/CRITICAL_LOAD_OF_ONE_WHEELSET
      - http://data.europa.eu/949/concepts/national-reg-props/EE/GROSS_VEHICLE_WEIGHT
      - http://data.europa.eu/949/concepts/national-reg-props/EE/MODEL
      - http://data.europa.eu/949/concepts/national-reg-props/EE/NR_OF_WHEELSETS
      - http://data.europa.eu/949/concepts/national-reg-props/EE/PASSENGER_VEHICLE_CLASS
      - http://data.europa.eu/949/concepts/national-reg-props/EE/POWER
      - http://data.europa.eu/949/concepts/national-reg-props/EE/SUBTYPE
      - http://data.europa.eu/949/concepts/national-reg-props/EE/TYPE
      - http://data.europa.eu/949/concepts/national-reg-props/EE/TYPE_OF_AUTOMATIC_BRAKE
      - http://data.europa.eu/949/concepts/national-reg-props/EE/UNLADEN_MASS
      - http://data.europa.eu/949/concepts/national-reg-props/EE/VOLTAGE
      - http://data.europa.eu/949/concepts/national-reg-props/EL/RU_NAME
      - http://data.europa.eu/949/concepts/national-reg-props/EL/RU_ORGANIZATION_CODE
      - http://data.europa.eu/949/concepts/national-reg-props/ES/PLAN_MANTENIMIENTO_CODIGO
      - http://data.europa.eu/949/concepts/national-reg-props/ES/PLAN_MANTENIMIENTO_EDICION
      - http://data.europa.eu/949/concepts/national-reg-props/ES/PLAN_MANTENIMIENTO_EDICION_FECHA
      - http://data.europa.eu/949/concepts/national-reg-props/ES/PLAN_MANTENIMIENTO_REVISION
      - http://data.europa.eu/949/concepts/national-reg-props/ES/PLAN_MANTENIMIENTO_REVISION_FECHA
      - http://data.europa.eu/949/concepts/national-reg-props/IT/MANUFACTURER_SERIAL
      - http://data.europa.eu/949/concepts/national-reg-props/IT/RCEC
      - http://data.europa.eu/949/concepts/national-reg-props/IT/RS
      - http://data.europa.eu/949/concepts/national-reg-props/IT/SCMT
      - http://data.europa.eu/949/concepts/national-reg-props/IT/SSC
      - http://data.europa.eu/949/concepts/national-reg-props/LT/RCEC
      - http://data.europa.eu/949/concepts/national-reg-props/LT/RS
      - http://data.europa.eu/949/concepts/national-reg-props/LT/SCMT
      - http://data.europa.eu/949/concepts/national-reg-props/LT/SSC
      - http://data.europa.eu/949/concepts/national-reg-props/LU/CF_FRAME_OR_SERIAL_NUMBER
      - http://data.europa.eu/949/concepts/national-reg-props/LU/CF_MANUFACTURER
      - http://data.europa.eu/949/concepts/national-reg-props/LU/CF_NN_OR_ROTA
      - http://data.europa.eu/949/concepts/national-reg-props/LU/CF_OPERATING_NUMBER
      - http://data.europa.eu/949/concepts/national-reg-props/LU/CF_TYPE
      - http://data.europa.eu/949/concepts/national-reg-props/LV/EVN_ORIGINAL
      - http://data.europa.eu/949/concepts/national-reg-props/NL/CF_Dossier_Rnr
      - http://data.europa.eu/949/concepts/national-reg-props/NL/CF_Licenses_Rnr
      - http://data.europa.eu/949/concepts/national-reg-props/PL/ADAPTETUK
      - http://data.europa.eu/949/concepts/national-reg-props/PL/CA
      - http://data.europa.eu/949/concepts/national-reg-props/PL/COMMENTS
      - http://data.europa.eu/949/concepts/national-reg-props/PL/DATEOFDECISION
      - http://data.europa.eu/949/concepts/national-reg-props/PL/DATEOFMODERNIZATION
      - http://data.europa.eu/949/concepts/national-reg-props/PL/DATE_FIRST_AUTH
      - http://data.europa.eu/949/concepts/national-reg-props/PL/DECISIONNUMBER
      - http://data.europa.eu/949/concepts/national-reg-props/PL/ETCS
      - http://data.europa.eu/949/concepts/national-reg-props/PL/FORMOFOWNERSHIP
      - http://data.europa.eu/949/concepts/national-reg-props/PL/HEIGTH
      - http://data.europa.eu/949/concepts/national-reg-props/PL/LOADLENGTH
      - http://data.europa.eu/949/concepts/national-reg-props/PL/MANUFACTURER
      - http://data.europa.eu/949/concepts/national-reg-props/PL/MAXSPEED
      - http://data.europa.eu/949/concepts/national-reg-props/PL/MODCON
      - http://data.europa.eu/949/concepts/national-reg-props/PL/NUMBEROFAXLES
      - http://data.europa.eu/949/concepts/national-reg-props/PL/NUMBEROFBOGIE
      - http://data.europa.eu/949/concepts/national-reg-props/PL/POWER
      - http://data.europa.eu/949/concepts/national-reg-props/PL/PURPOSE
      - http://data.europa.eu/949/concepts/national-reg-props/PL/RADIO
      - http://data.europa.eu/949/concepts/national-reg-props/PL/RADIO_STOP
      - http://data.europa.eu/949/concepts/national-reg-props/PL/RowVer
      - http://data.europa.eu/949/concepts/national-reg-props/PL/SERIALNUMBER
      - http://data.europa.eu/949/concepts/national-reg-props/PL/SERVICEMASS
      - http://data.europa.eu/949/concepts/national-reg-props/PL/SHP
      - http://data.europa.eu/949/concepts/national-reg-props/PL/SUPPLY
      - http://data.europa.eu/949/concepts/national-reg-props/PL/TRACKGAUGE
      - http://data.europa.eu/949/concepts/national-reg-props/PL/TYPEOFBOGIE
      - http://data.europa.eu/949/concepts/national-reg-props/PL/TYPEOFROLLING
      - http://data.europa.eu/949/concepts/national-reg-props/PL/TYPEOFVEHICLE
      - http://data.europa.eu/949/concepts/national-reg-props/PL/UKLADOSI
      - http://data.europa.eu/949/concepts/national-reg-props/PL/UNLADENWEIGHT
      - http://data.europa.eu/949/concepts/national-reg-props/PL/VARIABLEGAUGE
      - http://data.europa.eu/949/concepts/national-reg-props/PL/VEHICLELENGTH
      - http://data.europa.eu/949/concepts/national-reg-props/PL/WIDTH
      - http://data.europa.eu/949/concepts/national-reg-props/PL/oldEIN
      - http://data.europa.eu/949/concepts/national-reg-props/SK/POZNAMKA
      - http://data.europa.eu/949/concepts/national-reg-props/SK/TYP
      - http://data.europa.eu/949/concepts/national-reg-props/SK/VYRCIS
    nationalPropertyValue:
      type: string
      description: The actual value of this national registration property. The datatype of the literal should match the expected datatype declared via era:nationalPropertyExpectedDatatype.
      x-ngsi:
        type: Property
  type: object
  description: 'National Registration Property (era:NationalRegistrationProperty''s own definition, verbatim, in the source ontology): A property defined at national level by a member state for vehicle registration purposes. Each member state may define its own set of such properties, identified by a national property identifier string. This class avoids creating individual era: predicates for each member-state-specific registration field. The member state is determined by the registeringMemberState of the parent VehicleRegistrationCase.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,EVR,Railway,VehicleRegister
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/NationalRegistrationProperty/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### NationalRegistrationProperty NGSI-v2 key-values Example

Here is an example of a NationalRegistrationProperty in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "type": "NationalRegistrationProperty",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "nationalPropertyIdentifier": "http://data.europa.eu/949/concepts/national-reg-props/PL/ADAPTETUK",
  "nationalPropertyValue": "N/A"
}
```

</details>

#### NationalRegistrationProperty NGSI-v2 normalized Example

Here is an example of a NationalRegistrationProperty in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "type": "NationalRegistrationProperty",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "European Union Agency for Railways (ERA)"
  },
  "nationalPropertyIdentifier": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/national-reg-props/PL/ADAPTETUK"
  },
  "nationalPropertyValue": {
    "type": "Text",
    "value": "N/A"
  }
}
```

</details>

#### NationalRegistrationProperty NGSI-LD key-values Example

Here is an example of a NationalRegistrationProperty in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "type": "NationalRegistrationProperty",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "nationalPropertyIdentifier": "http://data.europa.eu/949/concepts/national-reg-props/PL/ADAPTETUK",
  "nationalPropertyValue": "N/A",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/NationalRegistrationProperty/context.jsonld"
  ]
}
```

</details>

#### NationalRegistrationProperty NGSI-LD normalized Example

Here is an example of a NationalRegistrationProperty in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NationalRegistrationProperty:nrp1",
  "type": "NationalRegistrationProperty",
  "dateCreated": {
    "type": "Property",
    "value": "2026-01-10T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-06-01T12:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "European Union Agency for Railways (ERA)"
  },
  "nationalPropertyIdentifier": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/national-reg-props/PL/ADAPTETUK"
  },
  "nationalPropertyValue": {
    "type": "Property",
    "value": "N/A"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/NationalRegistrationProperty/context.jsonld"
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
