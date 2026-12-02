<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: SubsidiaryLocation
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Subsidiary location (era:SubsidiaryLocation's own definition, verbatim, in the source ontology): Subsidiary location must be linked to a Primary Location and specifies in more detailed way part, attributes, or usage of Primary location. It may be also a non-rail point or a rail point that is not managed by an Infrastructure Manager (IM). It may be defined by entity having company code according to their needs. The Subsidiary location is optional and dependent upon business needs. Inherits attributes from era:Feature (inlined here rather than via schema $ref, per this repo's convention).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'SubsidiaryLocation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `allocationCompany[uri]`: The organisation in charge to allocate the code for the subsidiary location.
- `linkedToPrimaryLocation[uri]`: Relates a subsidiary location with a primary location.
- `subsidiaryLocationCode[string]`: The numeric code for the subsidiary location
- `subsidiaryLocationName[string]`: The common name given to the subsidiary location
- `subsidiaryLocationType[uri]`: Indicates the subsidiary location type that belongs to a taxonomy. Controlled-vocabulary value: IRI of a skos:Concept from ERA's 'Subsidiary location types' SKOS concept scheme (http://data.europa.eu/949/concepts/subsidiary-location-types/SubsidiaryLocationTypes), 37 concepts, enumerated below from era-skos.
- `validity[uri]`: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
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
SubsidiaryLocation:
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
      - SubsidiaryLocation
      description: NGSI-LD Entity type. It must be equal to 'SubsidiaryLocation'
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
    allocationCompany:
      type: string
      format: uri
      description: The organisation in charge to allocate the code for the subsidiary location.
      x-ngsi:
        type: Relationship
    linkedToPrimaryLocation:
      type: string
      format: uri
      description: Relates a subsidiary location with a primary location.
      x-ngsi:
        type: Relationship
    subsidiaryLocationCode:
      type: string
      description: The numeric code for the subsidiary location
      x-ngsi:
        type: Property
    subsidiaryLocationName:
      type: string
      description: The common name given to the subsidiary location
      x-ngsi:
        type: Property
    subsidiaryLocationType:
      type: string
      format: uri
      description: 'Indicates the subsidiary location type that belongs to a taxonomy. Controlled-vocabulary value: IRI of a skos:Concept from ERA''s ''Subsidiary location types'' SKOS concept scheme (http://data.europa.eu/949/concepts/subsidiary-location-types/SubsidiaryLocationTypes), 37 concepts, enumerated below from era-skos.'
      x-ngsi:
        type: Property
      enum:
      - http://data.europa.eu/949/concepts/subsidiary-location-types/00
      - http://data.europa.eu/949/concepts/subsidiary-location-types/04
      - http://data.europa.eu/949/concepts/subsidiary-location-types/05
      - http://data.europa.eu/949/concepts/subsidiary-location-types/06
      - http://data.europa.eu/949/concepts/subsidiary-location-types/07
      - http://data.europa.eu/949/concepts/subsidiary-location-types/09
      - http://data.europa.eu/949/concepts/subsidiary-location-types/25
      - http://data.europa.eu/949/concepts/subsidiary-location-types/28
      - http://data.europa.eu/949/concepts/subsidiary-location-types/29
      - http://data.europa.eu/949/concepts/subsidiary-location-types/36
      - http://data.europa.eu/949/concepts/subsidiary-location-types/37
      - http://data.europa.eu/949/concepts/subsidiary-location-types/39
      - http://data.europa.eu/949/concepts/subsidiary-location-types/40
      - http://data.europa.eu/949/concepts/subsidiary-location-types/41
      - http://data.europa.eu/949/concepts/subsidiary-location-types/42
      - http://data.europa.eu/949/concepts/subsidiary-location-types/43
      - http://data.europa.eu/949/concepts/subsidiary-location-types/45
      - http://data.europa.eu/949/concepts/subsidiary-location-types/46
      - http://data.europa.eu/949/concepts/subsidiary-location-types/47
      - http://data.europa.eu/949/concepts/subsidiary-location-types/48
      - http://data.europa.eu/949/concepts/subsidiary-location-types/50
      - http://data.europa.eu/949/concepts/subsidiary-location-types/51
      - http://data.europa.eu/949/concepts/subsidiary-location-types/52
      - http://data.europa.eu/949/concepts/subsidiary-location-types/54
      - http://data.europa.eu/949/concepts/subsidiary-location-types/56
      - http://data.europa.eu/949/concepts/subsidiary-location-types/57
      - http://data.europa.eu/949/concepts/subsidiary-location-types/58
      - http://data.europa.eu/949/concepts/subsidiary-location-types/59
      - http://data.europa.eu/949/concepts/subsidiary-location-types/60
      - http://data.europa.eu/949/concepts/subsidiary-location-types/61
      - http://data.europa.eu/949/concepts/subsidiary-location-types/70
      - http://data.europa.eu/949/concepts/subsidiary-location-types/71
      - http://data.europa.eu/949/concepts/subsidiary-location-types/72
      - http://data.europa.eu/949/concepts/subsidiary-location-types/74
      - http://data.europa.eu/949/concepts/subsidiary-location-types/75
      - http://data.europa.eu/949/concepts/subsidiary-location-types/76
      - http://data.europa.eu/949/concepts/subsidiary-location-types/99
    validity:
      type: string
      format: uri
      description: Relates a feature with a temporal feature to indicate a validity period. Target type (TemporalFeature) is not published as its own SDM model in this RINF pass.
      x-ngsi:
        type: Relationship
  type: object
  description: 'Subsidiary location (era:SubsidiaryLocation''s own definition, verbatim, in the source ontology): Subsidiary location must be linked to a Primary Location and specifies in more detailed way part, attributes, or usage of Primary location. It may be also a non-rail point or a rail point that is not managed by an Infrastructure Manager (IM). It may be defined by entity having company code according to their needs. The Subsidiary location is optional and dependent upon business needs. Inherits attributes from era:Feature (inlined here rather than via schema $ref, per this repo''s convention).'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: ERA,RINF,Railway,Infrastructure
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/SubsidiaryLocation/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/era-rinf
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### SubsidiaryLocation NGSI-v2 key-values Example

Here is an example of a SubsidiaryLocation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SubsidiaryLocation:fictburg-sl1",
  "type": "SubsidiaryLocation",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "allocationCompany": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "linkedToPrimaryLocation": "urn:ngsi-ld:PrimaryLocation:fictburg-pl",
  "subsidiaryLocationCode": "Subsidiary Location Code",
  "subsidiaryLocationName": "Subsidiary Location Name",
  "subsidiaryLocationType": "http://data.europa.eu/949/concepts/subsidiary-location-types/00",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1"
}
```

</details>

#### SubsidiaryLocation NGSI-v2 normalized Example

Here is an example of a SubsidiaryLocation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SubsidiaryLocation:fictburg-sl1",
  "type": "SubsidiaryLocation",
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
  "allocationCompany": {
    "type": "URL",
    "value": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "linkedToPrimaryLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:PrimaryLocation:fictburg-pl"
  },
  "subsidiaryLocationCode": {
    "type": "Text",
    "value": "Subsidiary Location Code"
  },
  "subsidiaryLocationName": {
    "type": "Text",
    "value": "Subsidiary Location Name"
  },
  "subsidiaryLocationType": {
    "type": "URL",
    "value": "http://data.europa.eu/949/concepts/subsidiary-location-types/00"
  },
  "validity": {
    "type": "URL",
    "value": "urn:ngsi-ld:TemporalFeature:tf1"
  }
}
```

</details>

#### SubsidiaryLocation NGSI-LD key-values Example

Here is an example of a SubsidiaryLocation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SubsidiaryLocation:fictburg-sl1",
  "type": "SubsidiaryLocation",
  "dateCreated": "2026-01-10T09:00:00Z",
  "dateModified": "2026-06-01T12:00:00Z",
  "source": "https://rinf.data.era.europa.eu/",
  "dataProvider": "European Union Agency for Railways (ERA)",
  "allocationCompany": "urn:ngsi-ld:OrganisationRole:im-role-fictrail",
  "linkedToPrimaryLocation": "urn:ngsi-ld:PrimaryLocation:fictburg-pl",
  "subsidiaryLocationCode": "Subsidiary Location Code",
  "subsidiaryLocationName": "Subsidiary Location Name",
  "subsidiaryLocationType": "http://data.europa.eu/949/concepts/subsidiary-location-types/00",
  "validity": "urn:ngsi-ld:TemporalFeature:tf1",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/SubsidiaryLocation/context.jsonld"
  ]
}
```

</details>

#### SubsidiaryLocation NGSI-LD normalized Example

Here is an example of a SubsidiaryLocation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:SubsidiaryLocation:fictburg-sl1",
  "type": "SubsidiaryLocation",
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
  "allocationCompany": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:OrganisationRole:im-role-fictrail"
  },
  "linkedToPrimaryLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PrimaryLocation:fictburg-pl"
  },
  "subsidiaryLocationCode": {
    "type": "Property",
    "value": "Subsidiary Location Code"
  },
  "subsidiaryLocationName": {
    "type": "Property",
    "value": "Subsidiary Location Name"
  },
  "subsidiaryLocationType": {
    "type": "Relationship",
    "object": "http://data.europa.eu/949/concepts/subsidiary-location-types/00"
  },
  "validity": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:TemporalFeature:tf1"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/era-rinf/models/SubsidiaryLocation/context.jsonld"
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
