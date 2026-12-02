<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleTypeAuthorisationCase
====================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle Type Authorisation Case (era:VehicleTypeAuthorisationCase's own definition, verbatim, in the source ontology): The process, as selected by the Applicant in line with (EU)2018/545, allowing the vehicle type authorisation and/or the vehicle authorisation for placing on the market. The type of authorisation cases are described in Art. 14 of (EU)2018/545, and for authorisations before the Fourth Railway Package, a HistoricalAuthorisationCase must be used. Each authorisation case supports a VehicleTypeAuthorisationApplication and is determined by exactly one VehicleType, and a set of Vehicles, which can be empty in some cases. For authorisations before the (EU)2018/545 legislation, use `era:VehicleAuthorisationCase. Inherits attributes from era:Case (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisationCase'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `areaOfUse[uri]`: (32) ‘area of use of a vehicle’ means a network or networks within a Member State or a group of Member States in which a vehicle is intended to be used; Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `authorisingMemberState[uri]`: Indicates the member state where a vehicle type has been authorized. Not to be confused with Area Of Use. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `certificate[uri]`: For this Vehicle Type (and its underlying authorisation cases), - the type or design examination certificate (`era:CertificationLevelDocument`) described in the relevant verification module as issued by Notified Bodies, supporting the EC Declaration(s) of Verification for the subsystems in scope of the type's authorisation by an authorizing entity. - a National certificate reference (`vpa:EvidenceDocument`) Use only if no link can be made with the underlying authorisation and its presented certificates. Target type (EvidenceDocument) is not published as its own SDM model yet.
- `configDependentCompliance[uri]`: This property is used to link a vehicle type with its conformity checks, through the authorisation case(s) Target type (Compliance) is not published as its own SDM model yet.
- `configDependentCondition[uri]`: This property is used to link a vehicle type with its restrictions, through the authorisation case(s) Target type (Compliance) is not published as its own SDM model yet.
- `safetyDeclaration[uri]`: Reference to the written declaration by the proposer referred to in Article 3(11) of Regulation (EU) No 402/2013
- `typeRegistrationMethod[uri]`: The registration method which was used in the vehicle type authorisation process. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Vehicle Type Registration Methods' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-type-registration-methods/VehicleTypeRegistrationMethods), 12 concepts, enumerated below from era-skos.
- `concerns[uri]`: holds as material content, constitutes, embodies the material components of the Scope. Target type (Scope) is not published as its own SDM model yet.
- `constitutes[uri]`: forms a complete, independent, possibly sole part of a request Target type (Request) is not published as its own SDM model yet.
- `permissionType[uri]`: the detailed process which constitutes this Case's permission conditions Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `status[uri]`: the status of the Request, or constituting Case(s), as it is being treated by the PermittingBody Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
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
VehicleTypeAuthorisationCase:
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
      - VehicleTypeAuthorisationCase
      description: NGSI-LD Entity type. It must be equal to 'VehicleTypeAuthorisationCase'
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
    areaOfUse:
      type: string
      format: uri
      description: '(32) ‘area of use of a vehicle’ means a network or networks within a Member State or a group of Member States in which a vehicle is intended to be used; Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    authorisingMemberState:
      type: string
      format: uri
      description: 'Indicates the member state where a vehicle type has been authorized. Not to be confused with Area Of Use. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    certificate:
      type: string
      format: uri
      description: |-
        For this Vehicle Type (and its underlying authorisation cases),
        - the type or design examination certificate (`era:CertificationLevelDocument`) described in the relevant verification module as issued by Notified Bodies, supporting the EC Declaration(s) of Verification for the subsystems in scope of the type's authorisation by an authorizing entity.
        - a National certificate reference (`vpa:EvidenceDocument`)

        Use only if no link can be made with the underlying authorisation and its presented certificates. Target type (EvidenceDocument) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    configDependentCompliance:
      type: string
      format: uri
      description: This property is used to link a vehicle type with its conformity checks, through the authorisation case(s) Target type (Compliance) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    configDependentCondition:
      type: string
      format: uri
      description: This property is used to link a vehicle type with its restrictions, through the authorisation case(s) Target type (Compliance) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    safetyDeclaration:
      type: string
      format: uri
      description: Reference to the written declaration by the proposer referred to in Article 3(11) of Regulation (EU) No 402/2013
      x-ngsi:
        type: Property
    typeRegistrationMethod:
      type: string
      format: uri
      description: 'The registration method which was used in the vehicle type authorisation process. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Vehicle Type Registration Methods'' SKOS concept scheme (http://data.europa.eu/949/concepts/vehicle-type-registration-methods/VehicleTypeRegistrationMethods), 12 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NT
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NTFNP
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NTFRP
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NTFT2008
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NTFT2016
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NVAR
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NVARFT2008
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NVER
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NVERFRP
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NVERFT2008
      - http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NVERFVAR
    concerns:
      type: string
      format: uri
      description: holds as material content, constitutes, embodies the material components of the Scope. Target type (Scope) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    constitutes:
      type: string
      format: uri
      description: forms a complete, independent, possibly sole part of a request Target type (Request) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
    permissionType:
      type: string
      format: uri
      description: 'the detailed process which constitutes this Case''s permission conditions Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
    status:
      type: string
      format: uri
      description: 'the status of the Request, or constituting Case(s), as it is being treated by the PermittingBody Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.'
      x-ngsi:
        type: Property
  type: object
  description: |-
    Vehicle Type Authorisation Case (era:VehicleTypeAuthorisationCase's own definition, verbatim, in the source ontology): The process, as selected by the Applicant in line with (EU)2018/545, allowing the vehicle type authorisation and/or the vehicle authorisation for placing on the market.
    The type of authorisation cases are described in Art. 14 of (EU)2018/545, and for authorisations before the Fourth Railway Package, a HistoricalAuthorisationCase must be used.

    Each authorisation case supports a VehicleTypeAuthorisationApplication and is determined by exactly one VehicleType, and a set of Vehicles, which can be empty in some cases.

    For authorisations before the (EU)2018/545 legislation, use `era:VehicleAuthorisationCase. Inherits attributes from era:Case (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,ERATV,Railway,VehicleType
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationCase/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-eratv
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VehicleTypeAuthorisationCase NGSI-v2 key-values Example

Here is an example of a VehicleTypeAuthorisationCase in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationCase:vtac1",
  "type": "VehicleTypeAuthorisationCase",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaOfUse": "http://data.europa.eu/949/concepts/area-of-use/FR-network",
  "authorisingMemberState": "http://data.europa.eu/949/concepts/authorising-member-state/FR",
  "certificate": "urn:ngsi-ld:EvidenceDocument:ed1",
  "configDependentCompliance": "urn:ngsi-ld:Compliance:compliance1",
  "configDependentCondition": "urn:ngsi-ld:Compliance:compliance1",
  "safetyDeclaration": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
  "typeRegistrationMethod": "http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM",
  "concerns": "urn:ngsi-ld:Scope:ref1",
  "constitutes": "urn:ngsi-ld:Request:ref1",
  "permissionType": "http://data.europa.eu/949/concepts/permission-type/1",
  "status": "http://data.europa.eu/949/concepts/status/1"
}
```

</details>

#### VehicleTypeAuthorisationCase NGSI-v2 normalized Example

Here is an example of a VehicleTypeAuthorisationCase in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationCase:vtac1",
  "type": "VehicleTypeAuthorisationCase",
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
  "areaOfUse": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/area-of-use/FR-network"
  },
  "authorisingMemberState": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/authorising-member-state/FR"
  },
  "certificate": {
    "type": "URL",
    "value": "urn:ngsi-ld:EvidenceDocument:ed1"
  },
  "configDependentCompliance": {
    "type": "URL",
    "value": "urn:ngsi-ld:Compliance:compliance1"
  },
  "configDependentCondition": {
    "type": "URL",
    "value": "urn:ngsi-ld:Compliance:compliance1"
  },
  "safetyDeclaration": {
    "type": "URL",
    "value": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "typeRegistrationMethod": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM"
  },
  "concerns": {
    "type": "URL",
    "value": "urn:ngsi-ld:Scope:ref1"
  },
  "constitutes": {
    "type": "URL",
    "value": "urn:ngsi-ld:Request:ref1"
  },
  "permissionType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/permission-type/1"
  },
  "status": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/status/1"
  }
}
```

</details>

#### VehicleTypeAuthorisationCase NGSI-LD key-values Example

Here is an example of a VehicleTypeAuthorisationCase in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationCase:vtac1",
  "type": "VehicleTypeAuthorisationCase",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaOfUse": "http://data.europa.eu/949/concepts/area-of-use/FR-network",
  "authorisingMemberState": "http://data.europa.eu/949/concepts/authorising-member-state/FR",
  "certificate": "urn:ngsi-ld:EvidenceDocument:ed1",
  "configDependentCompliance": "urn:ngsi-ld:Compliance:compliance1",
  "configDependentCondition": "urn:ngsi-ld:Compliance:compliance1",
  "safetyDeclaration": "https://rinf.data.era.europa.eu/documents/doc1.pdf",
  "typeRegistrationMethod": "http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM",
  "concerns": "urn:ngsi-ld:Scope:ref1",
  "constitutes": "urn:ngsi-ld:Request:ref1",
  "permissionType": "http://data.europa.eu/949/concepts/permission-type/1",
  "status": "http://data.europa.eu/949/concepts/status/1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationCase/context.jsonld"
  ]
}
```

</details>

#### VehicleTypeAuthorisationCase NGSI-LD normalized Example

Here is an example of a VehicleTypeAuthorisationCase in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleTypeAuthorisationCase:vtac1",
  "type": "VehicleTypeAuthorisationCase",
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
  "areaOfUse": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/area-of-use/FR-network"
  },
  "authorisingMemberState": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/authorising-member-state/FR"
  },
  "certificate": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:EvidenceDocument:ed1"
  },
  "configDependentCompliance": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Compliance:compliance1"
  },
  "configDependentCondition": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Compliance:compliance1"
  },
  "safetyDeclaration": {
    "type": "Relationship",
    "object": "https://rinf.data.era.europa.eu/documents/doc1.pdf"
  },
  "typeRegistrationMethod": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM"
  },
  "concerns": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Scope:ref1"
  },
  "constitutes": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Request:ref1"
  },
  "permissionType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/permission-type/1"
  },
  "status": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/status/1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-eratv/models/VehicleTypeAuthorisationCase/context.jsonld"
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
