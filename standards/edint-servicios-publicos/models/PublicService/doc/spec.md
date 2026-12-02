<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PublicService
=====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A municipal public service offered by a public administration or by an entity on its behalf (edintserpub:PublicService). NOTE: the source ontology's own generated ontology.ttl has two tooling artifacts affecting this class: its own class IRI is malformed (declared under 'http://www.semanticweb.org/owl/owlapi/turtle#' instead of this ontology's real servicios-publicos# namespace), and it is declared rdfs:subClassOf itself (a tautology). Both ignored here; this entity uses the real servicios-publicos# IRI confirmed by the property domains and the source's own real example data.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PublicService'
- `dateCreated[date-time]`: Entity creation timestamp. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification of the entity. This will usually be allocated by the storage platform. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `name[string]`: Name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `alternateName[string]`: An alternative name for this item. Model: [https://schema.org/alternateName](https://schema.org/alternateName)
- `description[string]`: Description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `seeAlso[array]`: list of uri pointing to additional resources about the item. Model: [https://schema.org/URL](https://schema.org/URL)
- `identifier[string]`: A unique code assigned to the service to enable identification across systems (edintserpub:identifier), e.g. 'SP-URB-001'.
- `availability[string]`: The current or declared availability of the public service (edintserpub:availability), e.g. channels and periods when it can be accessed. The source ontology does not constrain this to a structured format.
- `typePublicService[uri]`: The category of public service, from the PublicServicesType controlled vocabulary (edintserpub:typePublicService, subproperty of DCAT-AP/CPSV's data.europa.eu/m8g/isClassifiedBy). Kept as a Relationship to the concept URI rather than an enum -- the source's own KOS scheme has ~48 concepts, similar in scale to edint-infraestructura's InfrastructureType.
- `hasAdministrativeProcedure[uri]`: The AdministrativeProcedure through which this service is managed, processed, or resolved (edintserpub:hasAdministrativeProcedure).
- `hasCompetentAuthority[uri]`: The public organization ultimately responsible for managing and providing the service (edintserpub:hasCompetentAuthority, reusing the EU Core Public Service Vocabulary's cv:PublicOrganisation concept per its definition). Not formally declared with an rdfs:domain in the source ontology, but used on PublicService in the source's own real example data.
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
PublicService:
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
      - PublicService
      description: NGSI-LD Entity type. It must be equal to 'PublicService'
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
    identifier:
      type: string
      description: A unique code assigned to the service to enable identification across systems (edintserpub:identifier), e.g. 'SP-URB-001'.
      x-ngsi:
        type: Property
    availability:
      type: string
      description: The current or declared availability of the public service (edintserpub:availability), e.g. channels and periods when it can be accessed. The source ontology does not constrain this to a structured format.
      x-ngsi:
        type: Property
    typePublicService:
      type: string
      format: uri
      description: The category of public service, from the PublicServicesType controlled vocabulary (edintserpub:typePublicService, subproperty of DCAT-AP/CPSV's data.europa.eu/m8g/isClassifiedBy). Kept as a Relationship to the concept URI rather than an enum -- the source's own KOS scheme has ~48 concepts, similar in scale to edint-infraestructura's InfrastructureType.
      x-ngsi:
        type: Relationship
    hasAdministrativeProcedure:
      type: string
      format: uri
      description: The AdministrativeProcedure through which this service is managed, processed, or resolved (edintserpub:hasAdministrativeProcedure).
      x-ngsi:
        type: Relationship
    hasCompetentAuthority:
      type: string
      format: uri
      description: The public organization ultimately responsible for managing and providing the service (edintserpub:hasCompetentAuthority, reusing the EU Core Public Service Vocabulary's cv:PublicOrganisation concept per its definition). Not formally declared with an rdfs:domain in the source ontology, but used on PublicService in the source's own real example data.
      x-ngsi:
        type: Relationship
  type: object
  description: 'A municipal public service offered by a public administration or by an entity on its behalf (edintserpub:PublicService). NOTE: the source ontology''s own generated ontology.ttl has two tooling artifacts affecting this class: its own class IRI is malformed (declared under ''http://www.semanticweb.org/owl/owlapi/turtle#'' instead of this ontology''s real servicios-publicos# namespace), and it is declared rdfs:subClassOf itself (a tautology). Both ignored here; this entity uses the real servicios-publicos# IRI confirmed by the property domains and the source''s own real example data.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: EDINT,SmartCities
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-servicios-publicos/models/PublicService/schema.json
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

#### PublicService NGSI-v2 key-values Example

Here is an example of a PublicService in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:SP-URB-001",
  "type": "PublicService",
  "name": "Servicio de licencia de obra menor",
  "description": "Servicio municipal que permite a la ciudadanía solicitar autorización para realizar obras menores en viviendas, locales o inmuebles dentro del término municipal.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos",
  "identifier": "SP-URB-001",
  "availability": "Disponible durante todo el año a través de la sede electrónica municipal y de la oficina de atención ciudadana.",
  "typePublicService": "http://vocab.linkeddata.es/datosabiertos/kos/edint/PublicServicesType/servicioObras",
  "hasAdministrativeProcedure": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor",
  "hasCompetentAuthority": "urn:ngsi-ld:Organization:AreaUrbanismo"
}
```

</details>

#### PublicService NGSI-v2 normalized Example

Here is an example of a PublicService in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:SP-URB-001",
  "type": "PublicService",
  "name": {
    "type": "Text",
    "value": "Servicio de licencia de obra menor"
  },
  "description": {
    "type": "Text",
    "value": "Servicio municipal que permite a la ciudadanía solicitar autorización para realizar obras menores en viviendas, locales o inmuebles dentro del término municipal."
  },
  "source": {
    "type": "URL",
    "value": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos"
  },
  "identifier": {
    "type": "Text",
    "value": "SP-URB-001"
  },
  "availability": {
    "type": "Text",
    "value": "Disponible durante todo el año a través de la sede electrónica municipal y de la oficina de atención ciudadana."
  },
  "typePublicService": {
    "type": "URL",
    "value": "http://vocab.linkeddata.es/datosabiertos/kos/edint/PublicServicesType/servicioObras"
  },
  "hasAdministrativeProcedure": {
    "type": "URL",
    "value": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor"
  },
  "hasCompetentAuthority": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:AreaUrbanismo"
  }
}
```

</details>

#### PublicService NGSI-LD key-values Example

Here is an example of a PublicService in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:SP-URB-001",
  "type": "PublicService",
  "name": "Servicio de licencia de obra menor",
  "description": "Servicio municipal que permite a la ciudadanía solicitar autorización para realizar obras menores en viviendas, locales o inmuebles dentro del término municipal.",
  "source": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos",
  "identifier": "SP-URB-001",
  "availability": "Disponible durante todo el año a través de la sede electrónica municipal y de la oficina de atención ciudadana.",
  "typePublicService": "http://vocab.linkeddata.es/datosabiertos/kos/edint/PublicServicesType/servicioObras",
  "hasAdministrativeProcedure": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor",
  "hasCompetentAuthority": "urn:ngsi-ld:Organization:AreaUrbanismo",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-servicios-publicos/models/PublicService/context.jsonld"
  ]
}
```

</details>

#### PublicService NGSI-LD normalized Example

Here is an example of a PublicService in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PublicService:SP-URB-001",
  "type": "PublicService",
  "name": {
    "type": "Property",
    "value": "Servicio de licencia de obra menor"
  },
  "description": {
    "type": "Property",
    "value": "Servicio municipal que permite a la ciudadanía solicitar autorización para realizar obras menores en viviendas, locales o inmuebles dentro del término municipal."
  },
  "source": {
    "type": "Relationship",
    "object": "https://github.com/EDINT-Ontologia/edint-ontologia-servicios-publicos"
  },
  "identifier": {
    "type": "Property",
    "value": "SP-URB-001"
  },
  "availability": {
    "type": "Property",
    "value": "Disponible durante todo el año a través de la sede electrónica municipal y de la oficina de atención ciudadana."
  },
  "typePublicService": {
    "type": "Relationship",
    "object": "http://vocab.linkeddata.es/datosabiertos/kos/edint/PublicServicesType/servicioObras"
  },
  "hasAdministrativeProcedure": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AdministrativeProcedure:ProcedimientoLicenciaObraMenor"
  },
  "hasCompetentAuthority": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:AreaUrbanismo"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/edint-servicios-publicos/models/PublicService/context.jsonld"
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
