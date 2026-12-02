<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VehicleAuthorisationCase
================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-evr)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Vehicle APIS Case (era:VehicleAuthorisationCase's own definition, verbatim, in the source ontology): The process allowing the vehicle authorisation for placing in service (APIS). This authorisation case supported a Vehicle Application for APIS and was determined by exactly one set of Vehicles and if available a VehicleType. For the Authorisation as per EU 2018/545, use era:VehicleTypeAuthorisationCase, which covers all authorisations types under that legislation. Inherits attributes from era:Case (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VehicleAuthorisationCase'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `areaOfUse[uri]`: (32) ‘area of use of a vehicle’ means a network or networks within a Member State or a group of Member States in which a vehicle is intended to be used; Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `authorisingMemberState[uri]`: Indicates the member state where a vehicle type has been authorized. Not to be confused with Area Of Use. Controlled-vocabulary value: IRI of a skos:Concept from the relevant ERA code list (see era-skos), not enumerated here as the source ontology leaves this range open.
- `configDependentCondition[uri]`: This property is used to link a vehicle type with its restrictions, through the authorisation case(s) Target type (Compliance) is not published as its own SDM model yet.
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
VehicleAuthorisationCase:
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
      - VehicleAuthorisationCase
      description: NGSI-LD Entity type. It must be equal to 'VehicleAuthorisationCase'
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
    configDependentCondition:
      type: string
      format: uri
      description: This property is used to link a vehicle type with its restrictions, through the authorisation case(s) Target type (Compliance) is not published as its own SDM model yet.
      x-ngsi:
        type: Relationship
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
    Vehicle APIS Case (era:VehicleAuthorisationCase's own definition, verbatim, in the source ontology): The process allowing the vehicle authorisation for placing in service (APIS).

    This authorisation case supported a Vehicle Application for APIS and was determined by exactly one set of Vehicles and if available a VehicleType.

    For the Authorisation as per EU 2018/545, use era:VehicleTypeAuthorisationCase, which covers all authorisations types under that legislation. Inherits attributes from era:Case (inlined here rather than via schema $ref, per this repo's convention).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,EVR,Railway,VehicleRegister
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleAuthorisationCase/schema.json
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

#### VehicleAuthorisationCase NGSI-v2 key-values Example

Here is an example of a VehicleAuthorisationCase in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleAuthorisationCase:vac1",
  "type": "VehicleAuthorisationCase",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaOfUse": "http://data.europa.eu/949/concepts/area-of-use/FR-network",
  "authorisingMemberState": "http://data.europa.eu/949/concepts/authorising-member-state/FR",
  "configDependentCondition": "urn:ngsi-ld:Compliance:compliance1",
  "typeRegistrationMethod": "http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM",
  "concerns": "urn:ngsi-ld:Scope:ref1",
  "constitutes": "urn:ngsi-ld:Request:req1",
  "permissionType": "http://data.europa.eu/949/concepts/permission-type/1",
  "status": "http://data.europa.eu/949/concepts/status/1"
}
```

</details>

#### VehicleAuthorisationCase NGSI-v2 normalized Example

Here is an example of a VehicleAuthorisationCase in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleAuthorisationCase:vac1",
  "type": "VehicleAuthorisationCase",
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
  "configDependentCondition": {
    "type": "URL",
    "value": "urn:ngsi-ld:Compliance:compliance1"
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
    "value": "urn:ngsi-ld:Request:req1"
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

#### VehicleAuthorisationCase NGSI-LD key-values Example

Here is an example of a VehicleAuthorisationCase in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleAuthorisationCase:vac1",
  "type": "VehicleAuthorisationCase",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "areaOfUse": "http://data.europa.eu/949/concepts/area-of-use/FR-network",
  "authorisingMemberState": "http://data.europa.eu/949/concepts/authorising-member-state/FR",
  "configDependentCondition": "urn:ngsi-ld:Compliance:compliance1",
  "typeRegistrationMethod": "http://data.europa.eu/949/concepts/vehicle-type-registration-methods/NCM",
  "concerns": "urn:ngsi-ld:Scope:ref1",
  "constitutes": "urn:ngsi-ld:Request:req1",
  "permissionType": "http://data.europa.eu/949/concepts/permission-type/1",
  "status": "http://data.europa.eu/949/concepts/status/1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleAuthorisationCase/context.jsonld"
  ]
}
```

</details>

#### VehicleAuthorisationCase NGSI-LD normalized Example

Here is an example of a VehicleAuthorisationCase in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VehicleAuthorisationCase:vac1",
  "type": "VehicleAuthorisationCase",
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
  "configDependentCondition": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Compliance:compliance1"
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
    "object": "urn:ngsi-ld:Request:req1"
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-evr/models/VehicleAuthorisationCase/context.jsonld"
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
