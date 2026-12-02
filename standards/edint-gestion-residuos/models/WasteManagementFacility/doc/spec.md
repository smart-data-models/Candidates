<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WasteManagementFacility
===============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A facility authorized to manage/treat waste, e.g. a classification or treatment plant (edintwaste:WasteManagementFacility, subclass of edintwaste:WasteFacility, edint-infraestructura's Facility).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WasteManagementFacility'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `address[object]`: The mailing address (reusing esdir:DireccionPostal). Inherited from WasteFacility. Model: [https://schema.org/address](https://schema.org/address)
  - `streetAddress[string]`: . Model: [https://schema.org/streetAddress.](https://schema.org/streetAddress.)
  - `addressLocality[string]`: . Model: [https://schema.org/addressLocality.](https://schema.org/addressLocality.)
  - `postalCode[string]`: . Model: [https://schema.org/postalCode.](https://schema.org/postalCode.)
  - `addressRegion[string]`: . Model: [https://schema.org/addressRegion.](https://schema.org/addressRegion.)
  - `addressCountry[string]`: . Model: [https://schema.org/addressCountry.](https://schema.org/addressCountry.)
- `belongsTo[array]`: Territorial unit(s) (Barrio, Distrito or Municipio) this facility belongs to (edintwaste:belongsTo). Modeled as an array since the source's own real example data shows a WasteContainer belonging to both a Barrio and a Distrito simultaneously. Inherited from WasteFacility.
- `contactPoint[object]`: Contact point for this facility. Model: [https://schema.org/ContactPoint](https://schema.org/ContactPoint)
  - `telephone[string]`: . Model: [https://schema.org/telephone.](https://schema.org/telephone.)
  - `faxNumber[string]`: . Model: [https://schema.org/faxNumber.](https://schema.org/faxNumber.)
- `legalName[string]`: The facility's legal (company) name. Model: [https://schema.org/legalName](https://schema.org/legalName)
- `hasManagementScope[array]`: Scope(s) of waste management authorized for this facility, from the ManagementScope controlled vocabulary (edintwaste:hasManagementScope). Kept as an open string rather than a fixed enum -- the source's own example data uses a notation ('ClasificacionResiduosNoPeligrososTrituracionMadera') that doesn't exactly match any concept published in this repository's own kos/skos-ManagementScope.ttl ('ClasificacionDeResiduosNoPeligrososYTrituracionDeMadera'); see standard-metadata.yaml.
- `hasTreatmentProcess[array]`: Treatment process(es) performed at this facility, from the TreatmentProcess controlled vocabulary (edintwaste:hasTreatmentProcess). Same open-string treatment as hasManagementScope, for the same reason.
- `managesWasteType[array]`: Waste type(s) managed by this facility, from the WasteType controlled vocabulary (edintwaste:managesWasteType).
- `isConstructionDemolitionWasteManager[boolean]`: Whether this facility manages construction/demolition waste (edintwaste:isConstructionDemolitionWasteManager).
- `nif[string]`: Spanish tax identification number (NIF) of the managing organization (edintwaste:nif).
- `nima[string]`: Spanish environmental register identifier (NIMA) of the facility (edintwaste:nima).
- `registrationNumber[string]`: The facility's waste-management authorization/registration number (edintwaste:registrationNumber).
- `registrationType[string]`: Type of authorization/registration held, e.g. 'Autorización de gestión de residuos no peligrosos' (edintwaste:registrationType). The source ontology does not constrain this to a controlled vocabulary.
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
WasteManagementFacility:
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
      - WasteManagementFacility
      description: NGSI-LD Entity type. It must be equal to 'WasteManagementFacility'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    name:
      type: string
      description: Name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    alternateName:
      type: string
      description: An alternative name for this item.
      x-ngsi:
        type: Property
        model: https://schema.org/alternateName
    description:
      type: string
      description: Description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    seeAlso:
      type: array
      items:
        type: string
        format: uri
      description: list of uri pointing to additional resources about the item.
      x-ngsi:
        type: Property
        model: https://schema.org/URL
    address:
      type: object
      description: The mailing address (reusing esdir:DireccionPostal). Inherited from WasteFacility.
      x-ngsi:
        type: Property
        model: https://schema.org/address
      properties:
        streetAddress:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/streetAddress.
        addressLocality:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/addressLocality.
        postalCode:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/postalCode.
        addressRegion:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/addressRegion.
        addressCountry:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/addressCountry.
    belongsTo:
      type: array
      items:
        type: string
        format: uri
      description: Territorial unit(s) (Barrio, Distrito or Municipio) this facility belongs to (edintwaste:belongsTo). Modeled as an array since the source's own real example data shows a WasteContainer belonging to both a Barrio and a Distrito simultaneously. Inherited from WasteFacility.
      x-ngsi:
        type: Relationship
    contactPoint:
      type: object
      description: Contact point for this facility.
      x-ngsi:
        type: Property
        model: https://schema.org/ContactPoint
      properties:
        telephone:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/telephone.
        faxNumber:
          type: string
          description: ''
          x-ngsi:
            type: Property
            model: https://schema.org/faxNumber.
    legalName:
      type: string
      description: The facility's legal (company) name.
      x-ngsi:
        type: Property
        model: https://schema.org/legalName
    hasManagementScope:
      type: array
      items:
        type: string
      description: Scope(s) of waste management authorized for this facility, from the ManagementScope controlled vocabulary (edintwaste:hasManagementScope). Kept as an open string rather than a fixed enum -- the source's own example data uses a notation ('ClasificacionResiduosNoPeligrososTrituracionMadera') that doesn't exactly match any concept published in this repository's own kos/skos-ManagementScope.ttl ('ClasificacionDeResiduosNoPeligrososYTrituracionDeMadera'); see standard-metadata.yaml.
      x-ngsi:
        type: Property
    hasTreatmentProcess:
      type: array
      items:
        type: string
      description: Treatment process(es) performed at this facility, from the TreatmentProcess controlled vocabulary (edintwaste:hasTreatmentProcess). Same open-string treatment as hasManagementScope, for the same reason.
      x-ngsi:
        type: Property
    managesWasteType:
      type: array
      items:
        type: string
        enum:
        - ResiduosVoluminosos
        - ComponentesPeligrososRetiradosDeEquiposDesechados
        - ResiduosNoEspecificadosEnOtraCategoria
        - PlasticosMetalesYBriks
        - Vidrio
        - Restos
      description: Waste type(s) managed by this facility, from the WasteType controlled vocabulary (edintwaste:managesWasteType).
      x-ngsi:
        type: Property
    isConstructionDemolitionWasteManager:
      type: boolean
      description: Whether this facility manages construction/demolition waste (edintwaste:isConstructionDemolitionWasteManager).
      x-ngsi:
        type: Property
    nif:
      type: string
      description: Spanish tax identification number (NIF) of the managing organization (edintwaste:nif).
      x-ngsi:
        type: Property
    nima:
      type: string
      description: Spanish environmental register identifier (NIMA) of the facility (edintwaste:nima).
      x-ngsi:
        type: Property
    registrationNumber:
      type: string
      description: The facility's waste-management authorization/registration number (edintwaste:registrationNumber).
      x-ngsi:
        type: Property
    registrationType:
      type: string
      description: Type of authorization/registration held, e.g. 'Autorización de gestión de residuos no peligrosos' (edintwaste:registrationType). The source ontology does not constrain this to a controlled vocabulary.
      x-ngsi:
        type: Property
  type: object
  description: A facility authorized to manage/treat waste, e.g. a classification or treatment plant (edintwaste:WasteManagementFacility, subclass of edintwaste:WasteFacility, edint-infraestructura's Facility).
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,UrbanInfrastructure,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-gestion-residuos/models/WasteManagementFacility/schema.json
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

#### WasteManagementFacility NGSI-v2 key-values Example

Here is an example of a WasteManagementFacility in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteManagementFacility:13G04A1400037921E",
  "type": "WasteManagementFacility",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos",
  "contactPoint": {
    "telephone": "616925592",
    "faxNumber": "916423167"
  },
  "legalName": "Tecnologías del Medio Ambiente, S.A.",
  "hasManagementScope": [
    "ClasificacionResiduosNoPeligrososTrituracionMadera"
  ],
  "hasTreatmentProcess": [
    "ClasificacionResiduosNoPeligrosos"
  ],
  "managesWasteType": [
    "ResiduosVoluminosos"
  ],
  "isConstructionDemolitionWasteManager": false,
  "nif": "A08948143",
  "nima": "2800023654",
  "registrationNumber": "13G04A1400037921E",
  "registrationType": "Autorización de gestión de residuos no peligrosos",
  "belongsTo": [
    "urn:ngsi-ld:Municipio:FUENLABRADA"
  ]
}
```

</details>

#### WasteManagementFacility NGSI-v2 normalized Example

Here is an example of a WasteManagementFacility in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteManagementFacility:13G04A1400037921E",
  "type": "WasteManagementFacility",
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos"
  },
  "contactPoint": {
    "type": "StructuredValue",
    "value": {
      "telephone": "616925592",
      "faxNumber": "916423167"
    }
  },
  "legalName": {
    "type": "Text",
    "value": "Tecnologías del Medio Ambiente, S.A."
  },
  "hasManagementScope": {
    "type": "StructuredValue",
    "value": [
      "ClasificacionResiduosNoPeligrososTrituracionMadera"
    ]
  },
  "hasTreatmentProcess": {
    "type": "StructuredValue",
    "value": [
      "ClasificacionResiduosNoPeligrosos"
    ]
  },
  "managesWasteType": {
    "type": "StructuredValue",
    "value": [
      "ResiduosVoluminosos"
    ]
  },
  "isConstructionDemolitionWasteManager": {
    "type": "Boolean",
    "value": false
  },
  "nif": {
    "type": "Text",
    "value": "A08948143"
  },
  "nima": {
    "type": "Text",
    "value": "2800023654"
  },
  "registrationNumber": {
    "type": "Text",
    "value": "13G04A1400037921E"
  },
  "registrationType": {
    "type": "Text",
    "value": "Autorización de gestión de residuos no peligrosos"
  },
  "belongsTo": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Municipio:FUENLABRADA"
    ]
  }
}
```

</details>

#### WasteManagementFacility NGSI-LD key-values Example

Here is an example of a WasteManagementFacility in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteManagementFacility:13G04A1400037921E",
  "type": "WasteManagementFacility",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos",
  "contactPoint": {
    "telephone": "616925592",
    "faxNumber": "916423167"
  },
  "legalName": "Tecnologías del Medio Ambiente, S.A.",
  "hasManagementScope": [
    "ClasificacionResiduosNoPeligrososTrituracionMadera"
  ],
  "hasTreatmentProcess": [
    "ClasificacionResiduosNoPeligrosos"
  ],
  "managesWasteType": [
    "ResiduosVoluminosos"
  ],
  "isConstructionDemolitionWasteManager": false,
  "nif": "A08948143",
  "nima": "2800023654",
  "registrationNumber": "13G04A1400037921E",
  "registrationType": "Autorización de gestión de residuos no peligrosos",
  "belongsTo": [
    "urn:ngsi-ld:Municipio:FUENLABRADA"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-gestion-residuos/models/WasteManagementFacility/context.jsonld"
  ]
}
```

</details>

#### WasteManagementFacility NGSI-LD normalized Example

Here is an example of a WasteManagementFacility in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WasteManagementFacility:13G04A1400037921E",
  "type": "WasteManagementFacility",
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-gestion-residuos"
  },
  "contactPoint": {
    "type": "Property",
    "value": {
      "telephone": "616925592",
      "faxNumber": "916423167"
    }
  },
  "legalName": {
    "type": "Property",
    "value": "Tecnologías del Medio Ambiente, S.A."
  },
  "hasManagementScope": {
    "type": "Property",
    "value": [
      "ClasificacionResiduosNoPeligrososTrituracionMadera"
    ]
  },
  "hasTreatmentProcess": {
    "type": "Property",
    "value": [
      "ClasificacionResiduosNoPeligrosos"
    ]
  },
  "managesWasteType": {
    "type": "Property",
    "value": [
      "ResiduosVoluminosos"
    ]
  },
  "isConstructionDemolitionWasteManager": {
    "type": "Property",
    "value": false
  },
  "nif": {
    "type": "Property",
    "value": "A08948143"
  },
  "nima": {
    "type": "Property",
    "value": "2800023654"
  },
  "registrationNumber": {
    "type": "Property",
    "value": "13G04A1400037921E"
  },
  "registrationType": {
    "type": "Property",
    "value": "Autorización de gestión de residuos no peligrosos"
  },
  "belongsTo": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Municipio:FUENLABRADA"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-gestion-residuos/models/WasteManagementFacility/context.jsonld"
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
