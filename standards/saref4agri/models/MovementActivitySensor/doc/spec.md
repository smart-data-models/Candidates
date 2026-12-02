<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: MovementActivitySensor
==============================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/MovementActivitySensor. A class to describe a motion sensor. Subclass of saref:Sensor (SAREF core class, not modeled here); inherited saref:Sensor vocabulary is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. NOTE: the SAREF4AGRI v2.1.1 ontology does not declare a dedicated saref4agri:Property named individual for 'movement'/'activity level' (unlike Precipitation, SoilMoisture, etc.); 'observes' is therefore left as free text rather than constrained to the ten declared named individuals. NOTE: the official dataModel.Agrifood subject publishes a conceptually related but differently-named 'AnimalMovement' entity.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'MovementActivitySensor'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `observes[string]`: Property/Relationship. saref:observes. A free-text label for the quantity observed (e.g. 'MovementActivity'), since v2.1.1 declares no dedicated saref4agri:Property named individual for motion/activity level.
- `hasFeatureOfInterest[uri]`: saref:hasFeatureOfInterest. The Animal (or AnimalGroup) this measurement is about.
- `value[number]`: saref:hasValue. The last activity-level measurement reported by the sensor (e.g. a motion/step count).
- `unitCode[string]`: saref:isMeasuredIn. The unit of measure for 'value' (e.g. 'counts/h').
- `dateObserved[date-time]`: The date and time this measurement was made.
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
MovementActivitySensor:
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
      - MovementActivitySensor
      description: NGSI-LD Entity type. It must be equal to 'MovementActivitySensor'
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
    observes:
      type: string
      description: Property/Relationship. saref:observes. A free-text label for the quantity observed (e.g. 'MovementActivity'), since v2.1.1 declares no dedicated saref4agri:Property named individual for motion/activity level.
    hasFeatureOfInterest:
      type: string
      format: uri
      description: saref:hasFeatureOfInterest. The Animal (or AnimalGroup) this measurement is about.
      x-ngsi:
        type: Relationship
    value:
      type: number
      description: saref:hasValue. The last activity-level measurement reported by the sensor (e.g. a motion/step count).
      x-ngsi:
        type: Property
    unitCode:
      type: string
      description: saref:isMeasuredIn. The unit of measure for 'value' (e.g. 'counts/h').
      x-ngsi:
        type: Property
    dateObserved:
      type: string
      format: date-time
      description: The date and time this measurement was made.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4agri/MovementActivitySensor. A class to describe a motion sensor. Subclass of saref:Sensor (SAREF core class, not modeled here); inherited saref:Sensor vocabulary is documented here rather than repeated structurally, per the Gaia-X inheritance-flattening precedent. NOTE: the SAREF4AGRI v2.1.1 ontology does not declare a dedicated saref4agri:Property named individual for ''movement''/''activity level'' (unlike Precipitation, SoilMoisture, etc.); ''observes'' is therefore left as free text rather than constrained to the ten declared named individuals. NOTE: the official dataModel.Agrifood subject publishes a conceptually related but differently-named ''AnimalMovement'' entity.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,Livestock,Sensor
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/MovementActivitySensor/schema.json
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

#### MovementActivitySensor NGSI-v2 key-values Example

Here is an example of a MovementActivitySensor in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MovementActivitySensor:Cow3Motion01",
  "type": "MovementActivitySensor",
  "dateCreated": "2019-01-01T00:00:00Z",
  "dateModified": "2019-03-01T15:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Farm_Jansen_and_Son_Eindhoven",
  "observes": "MovementActivity",
  "hasFeatureOfInterest": "urn:ngsi-ld:Animal:Cow3",
  "value": 142,
  "unitCode": "counts/h",
  "dateObserved": "2019-03-01T15:00:00Z"
}
```

</details>

#### MovementActivitySensor NGSI-v2 normalized Example

Here is an example of a MovementActivitySensor in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MovementActivitySensor:Cow3Motion01",
  "type": "MovementActivitySensor",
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
  "observes": {
    "type": "Text",
    "value": "MovementActivity"
  },
  "hasFeatureOfInterest": {
    "type": "URL",
    "value": "urn:ngsi-ld:Animal:Cow3"
  },
  "value": {
    "type": "Number",
    "value": 142
  },
  "unitCode": {
    "type": "Text",
    "value": "counts/h"
  },
  "dateObserved": {
    "type": "DateTime",
    "value": "2019-03-01T15:00:00Z"
  }
}
```

</details>

#### MovementActivitySensor NGSI-LD key-values Example

Here is an example of a MovementActivitySensor in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MovementActivitySensor:Cow3Motion01",
  "type": "MovementActivitySensor",
  "dateCreated": "2019-01-01T00:00:00Z",
  "dateModified": "2019-03-01T15:00:00Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Farm_Jansen_and_Son_Eindhoven",
  "observes": "MovementActivity",
  "hasFeatureOfInterest": "urn:ngsi-ld:Animal:Cow3",
  "value": 142,
  "unitCode": "counts/h",
  "dateObserved": "2019-03-01T15:00:00Z",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/MovementActivitySensor/context.jsonld"
  ]
}
```

</details>

#### MovementActivitySensor NGSI-LD normalized Example

Here is an example of a MovementActivitySensor in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MovementActivitySensor:Cow3Motion01",
  "type": "MovementActivitySensor",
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
  "observes": {
    "type": "Property",
    "value": "MovementActivity"
  },
  "hasFeatureOfInterest": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Animal:Cow3"
  },
  "value": {
    "type": "Property",
    "value": 142
  },
  "unitCode": {
    "type": "Property",
    "value": "counts/h"
  },
  "dateObserved": {
    "type": "Property",
    "value": "2019-03-01T15:00:00Z"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/MovementActivitySensor/context.jsonld"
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
