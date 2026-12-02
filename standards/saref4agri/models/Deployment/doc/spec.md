<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Deployment
==================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4agri)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4agri/Deployment. The scenario, including temporal and spatial information, in which the systems and devices are installed. Subclass of ssn:Deployment (W3C SSN, not modeled here). Represents a specific installation of a given agricultural system (e.g. a smart irrigation system) on a sosa:Platform for a given time period and at a given geographical location. See the ex:ArvalisDeployment20162017Land07 example in ETSI TS 103 410-6 clause 4.3.2, Figure 9.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Deployment'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `deployedOnPlatform[uri]`: ssn:deployedOnPlatform some sosa:Platform (inverse: ssn:inDeployment). The relation between a deployment and the Platform in which it is deployed.
- `deployedSystem[uri]`: ssn:deployedSystem some ssn:System (inverse: ssn:hasDeployment). The relation between a deployment and the system deployed (e.g. a WateringSystem or WeatherStation).
- `deploymentPeriodStart[date-time]`: s4agri:hasDeploymentPeriod some time:Interval, time:hasBeginning. The start of the time span during which the system is deployed.
- `deploymentPeriodEnd[date-time]`: s4agri:hasDeploymentPeriod some time:Interval, time:hasEnd. The end of the time span during which the system is deployed.
- `location[object]`: s4agri:isDeployedAtSpace some geo:SpatialObject. The spatial area in which the system is deployed.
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
Deployment:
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
      - Deployment
      description: NGSI-LD Entity type. It must be equal to 'Deployment'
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
    deployedOnPlatform:
      type: string
      format: uri
      description: 'ssn:deployedOnPlatform some sosa:Platform (inverse: ssn:inDeployment). The relation between a deployment and the Platform in which it is deployed.'
      x-ngsi:
        type: Relationship
    deployedSystem:
      type: string
      format: uri
      description: 'ssn:deployedSystem some ssn:System (inverse: ssn:hasDeployment). The relation between a deployment and the system deployed (e.g. a WateringSystem or WeatherStation).'
      x-ngsi:
        type: Relationship
    deploymentPeriodStart:
      type: string
      format: date-time
      description: s4agri:hasDeploymentPeriod some time:Interval, time:hasBeginning. The start of the time span during which the system is deployed.
      x-ngsi:
        type: Property
    deploymentPeriodEnd:
      type: string
      format: date-time
      description: s4agri:hasDeploymentPeriod some time:Interval, time:hasEnd. The end of the time span during which the system is deployed.
      x-ngsi:
        type: Property
    location:
      type: object
      description: s4agri:isDeployedAtSpace some geo:SpatialObject. The spatial area in which the system is deployed.
      x-ngsi:
        type: GeoProperty
  type: object
  description: https://saref.etsi.org/saref4agri/Deployment. The scenario, including temporal and spatial information, in which the systems and devices are installed. Subclass of ssn:Deployment (W3C SSN, not modeled here). Represents a specific installation of a given agricultural system (e.g. a smart irrigation system) on a sosa:Platform for a given time period and at a given geographical location. See the ex:ArvalisDeployment20162017Land07 example in ETSI TS 103 410-6 clause 4.3.2, Figure 9.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4AGRI,Agriculture,SmartIrrigation,Deployment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Deployment/schema.json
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

#### Deployment NGSI-v2 key-values Example

Here is an example of a Deployment in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Deployment:ArvalisDeployment20162017Land07",
  "type": "Deployment",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2017-12-31T23:59:59Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "deployedOnPlatform": "urn:ngsi-ld:Platform:ArvalisLand07",
  "deployedSystem": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01",
  "deploymentPeriodStart": "2016-01-01T00:00:00Z",
  "deploymentPeriodEnd": "2017-12-31T23:59:59Z",
  "location": {
    "type": "Point",
    "coordinates": [1.9039, 47.9025]
  }
}
```

</details>

#### Deployment NGSI-v2 normalized Example

Here is an example of a Deployment in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Deployment:ArvalisDeployment20162017Land07",
  "type": "Deployment",
  "dateCreated": {
    "type": "DateTime",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2017-12-31T23:59:59Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Arvalis"
  },
  "deployedOnPlatform": {
    "type": "URL",
    "value": "urn:ngsi-ld:Platform:ArvalisLand07"
  },
  "deployedSystem": {
    "type": "URL",
    "value": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01"
  },
  "deploymentPeriodStart": {
    "type": "DateTime",
    "value": "2016-01-01T00:00:00Z"
  },
  "deploymentPeriodEnd": {
    "type": "DateTime",
    "value": "2017-12-31T23:59:59Z"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        1.9039,
        47.9025
      ]
    }
  }
}
```

</details>

#### Deployment NGSI-LD key-values Example

Here is an example of a Deployment in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Deployment:ArvalisDeployment20162017Land07",
  "type": "Deployment",
  "dateCreated": "2016-01-01T00:00:00Z",
  "dateModified": "2017-12-31T23:59:59Z",
  "source": "https://saref.etsi.org/saref4agri/v2.1.1/",
  "dataProvider": "Arvalis",
  "deployedOnPlatform": "urn:ngsi-ld:Platform:ArvalisLand07",
  "deployedSystem": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01",
  "deploymentPeriodStart": "2016-01-01T00:00:00Z",
  "deploymentPeriodEnd": "2017-12-31T23:59:59Z",
  "location": {
    "type": "Point",
    "coordinates": [
      1.9039,
      47.9025
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Deployment/context.jsonld"
  ]
}
```

</details>

#### Deployment NGSI-LD normalized Example

Here is an example of a Deployment in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Deployment:ArvalisDeployment20162017Land07",
  "type": "Deployment",
  "dateCreated": {
    "type": "Property",
    "value": "2016-01-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2017-12-31T23:59:59Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4agri/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Arvalis"
  },
  "deployedOnPlatform": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Platform:ArvalisLand07"
  },
  "deployedSystem": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:WateringSystem:ArvalisIrrinovStation01"
  },
  "deploymentPeriodStart": {
    "type": "Property",
    "value": "2016-01-01T00:00:00Z"
  },
  "deploymentPeriodEnd": {
    "type": "Property",
    "value": "2017-12-31T23:59:59Z"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        1.9039,
        47.9025
      ]
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4agri/models/Deployment/context.jsonld"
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
