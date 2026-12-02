<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Animal
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/Animal. An individual and identifiable living organism that feeds on organic matter, typically having specialized sense organs and nervous system and able to respond rapidly to stimuli. Subclass of saref:FeatureOfInterest (SAREF core class, not modeled here); animals and animal groups are related to measurements via the saref:FeatureOfInterest concept of SAREF. Animals can be further specialized using subclasses, e.g. a lactating cow created as a subclass of Animal (ETSI TS 103 410-6 clause 4.2.4/4.3.1 example, not part of the base ontology). NOTE: dataModel.Agrifood (the official Smart Data Models AgriFood subject) already publishes its own distinct entity also named 'Animal'; naming is kept verbatim from the ontology per translation rules, so this is a known name collision to resolve during Candidates review.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Animal'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: rdfs:label (max 1 per the ttl restriction). The name of the animal.
- `identifier[string]`: saref:hasIdentifier (max 1, xsd:string, inherited from SAREF core). The unique identifier of the animal (e.g. ear tag number).
- `taxonRank[string]`: obo:TAXRANK_1000000 ('has taxon rank') some obo:TAXRANK_0000000 ('Taxon rank'), reusing the OBO TAXRANK taxonomy vocabulary. The taxonomic classification of the animal, e.g. 'Bos taurus' (see the ex:Cow1/ex:Cow2 TAXRANK example in ETSI TS 103 410-6 clause 4.3.1, Figure 7).
- `dateOfBirth[date-time]`: s4agri:hasBirthDate (max 1, xsd:dateTime). The birth date of the animal.
- `dateOfDeath[date-time]`: s4agri:hasDeathDate (max 1, xsd:dateTime). The death date of the animal, if applicable.
- `isLocatedIn[uri]`: s4agri:isLocatedIn some geo:Feature (inverse: s4agri:isLocationOf). The physical location (e.g. a Parcel) of the animal.
- `isMemberOf[uri]`: s4agri:isMemberOf some AnimalGroup (inverse: s4agri:hasMember). The AnimalGroup this animal is a member of.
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
Animal:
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
      - Animal
      description: NGSI-LD Entity type. It must be equal to 'Animal'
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
    name:
      type: string
      description: rdfs:label (max 1 per the ttl restriction). The name of the animal.
      x-ngsi:
        type: Property
    identifier:
      type: string
      description: saref:hasIdentifier (max 1, xsd:string, inherited from SAREF core). The unique identifier of the animal (e.g. ear tag number).
      x-ngsi:
        type: Property
    taxonRank:
      type: string
      description: obo:TAXRANK_1000000 ('has taxon rank') some obo:TAXRANK_0000000 ('Taxon rank'), reusing the OBO TAXRANK taxonomy vocabulary. The taxonomic classification of the animal, e.g. 'Bos taurus' (see the ex:Cow1/ex:Cow2 TAXRANK example in ETSI TS 103 410-6 clause 4.3.1, Figure 7).
      x-ngsi:
        type: Property
    dateOfBirth:
      type: string
      format: date-time
      description: s4agri:hasBirthDate (max 1, xsd:dateTime). The birth date of the animal.
      x-ngsi:
        type: Property
    dateOfDeath:
      type: string
      format: date-time
      description: s4agri:hasDeathDate (max 1, xsd:dateTime). The death date of the animal, if applicable.
      x-ngsi:
        type: Property
    isLocatedIn:
      type: string
      format: uri
      description: 's4agri:isLocatedIn some geo:Feature (inverse: s4agri:isLocationOf). The physical location (e.g. a Parcel) of the animal.'
      x-ngsi:
        type: Relationship
    isMemberOf:
      type: string
      format: uri
      description: 's4agri:isMemberOf some AnimalGroup (inverse: s4agri:hasMember). The AnimalGroup this animal is a member of.'
      x-ngsi:
        type: Relationship
  type: object
  description: 'https://saref.etsi.org/saref4agri/Animal. An individual and identifiable living organism that feeds on organic matter, typically having specialized sense organs and nervous system and able to respond rapidly to stimuli. Subclass of saref:FeatureOfInterest (SAREF core class, not modeled here); animals and animal groups are related to measurements via the saref:FeatureOfInterest concept of SAREF. Animals can be further specialized using subclasses, e.g. a lactating cow created as a subclass of Animal (ETSI TS 103 410-6 clause 4.2.4/4.3.1 example, not part of the base ontology). NOTE: dataModel.Agrifood (the official Smart Data Models AgriFood subject) already publishes its own distinct entity also named ''Animal''; naming is kept verbatim from the ontology per translation rules, so this is a known name collision to resolve during Candidates review.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,Livestock,FeatureOfInterest
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Animal/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Animal NGSI-v2 key-values Example

Here is an example of a Animal in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Animal:Cow1",
  "type": "Animal",
  "dateCreated": "2019-01-01T00:00:00Z",
  "dateModified": "2019-03-01T15:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Farm_Jansen_and_Son_Eindhoven",
  "name": "Cow1",
  "identifier": "NL-003456789012",
  "taxonRank": "Bos taurus",
  "dateOfBirth": "2016-04-12T00:00:00Z",
  "isLocatedIn": "urn:ngsi-ld:Parcel:North",
  "isMemberOf": "urn:ngsi-ld:AnimalGroup:CowGroupA"
}
```

</details>

#### Animal NGSI-v2 normalized Example

Here is an example of a Animal in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Animal:Cow1",
  "type": "Animal",
  "dateCreated": {
    "type": "DateTime",
    "value": "2019-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2019-03-01T15:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Farm_Jansen_and_Son_Eindhoven"
  },
  "name": {
    "type": "Text",
    "value": "Cow1"
  },
  "identifier": {
    "type": "Text",
    "value": "NL-003456789012"
  },
  "taxonRank": {
    "type": "Text",
    "value": "Bos taurus"
  },
  "dateOfBirth": {
    "type": "DateTime",
    "value": "2016-04-12T00:00:00Z"
  },
  "isLocatedIn": {
    "type": "URL",
    "value": "urn:ngsi-ld:Parcel:North"
  },
  "isMemberOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:AnimalGroup:CowGroupA"
  }
}
```

</details>

#### Animal NGSI-LD key-values Example

Here is an example of a Animal in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Animal:Cow1",
  "type": "Animal",
  "dateCreated": "2019-01-01T00:00:00Z",
  "dateModified": "2019-03-01T15:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Farm_Jansen_and_Son_Eindhoven",
  "name": "Cow1",
  "identifier": "NL-003456789012",
  "taxonRank": "Bos taurus",
  "dateOfBirth": "2016-04-12T00:00:00Z",
  "isLocatedIn": "urn:ngsi-ld:Parcel:North",
  "isMemberOf": "urn:ngsi-ld:AnimalGroup:CowGroupA",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Animal/context.jsonld"
  ]
}
```

</details>

#### Animal NGSI-LD normalized Example

Here is an example of a Animal in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Animal:Cow1",
  "type": "Animal",
  "dateCreated": {
    "type": "Property",
    "value": "2019-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2019-03-01T15:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Farm_Jansen_and_Son_Eindhoven"
  },
  "name": {
    "type": "Property",
    "value": "Cow1"
  },
  "identifier": {
    "type": "Property",
    "value": "NL-003456789012"
  },
  "taxonRank": {
    "type": "Property",
    "value": "Bos taurus"
  },
  "dateOfBirth": {
    "type": "Property",
    "value": "2016-04-12T00:00:00Z"
  },
  "isLocatedIn": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Parcel:North"
  },
  "isMemberOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AnimalGroup:CowGroupA"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Animal/context.jsonld"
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
