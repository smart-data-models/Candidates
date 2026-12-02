<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WearableDevice
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4wear/WearableDevice. A device that is intended to be located near, on or in an organism (its Wearer). Abstract parent of InBodyWearable, OnBodyWearable, NearBodyWearable, TextileBasedWearable and FabricWearable. Subclass of geo:Feature and saref:Device per the SAREF4WEAR ontology (ETSI TS 103 410-9 clause 4.2.3). The ontology's WearableProperty/ElectricalProperty/ElectricalSafetyProperty/EmissionProperty grouping classes, plus EnvironmentalProperty/CrowdProperty (measured by a wearable's environmental/crowd sensors per TS 103 410-9 Figures 6 and 9), are not modelled as separate top-level entities: per explicit translation instruction, each of their named-individual measurement kinds (BatteryRemainingTime, AcousticEmission, HeatEmission, RadioFrequencyEmission, AirQuality, SoundLevel, Temperature, CrowdSize, QueueSize) becomes a directly-named open-vocabulary attribute on this entity instead -- see standard-metadata.yaml for the full rationale. ElectricalSafetyProperty defines no named individual in SAREF4WEAR v2.1.1 and therefore yields no attribute here. hasSensor, measuresFeature and controlsFeature are declared in TS 103 410-9 Table 2 but not yet present in the published saref4wear.ttl v2.1.1 serialization; they are included here under the same s4wear namespace per the normative text.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WearableDevice'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `location[object]`: Current geolocation of the wearable device (it is a subclass of geo:Feature). Model: [https://purl.org/geojson/vocab#Point](https://purl.org/geojson/vocab#Point)
  - `type[string]`
  - `coordinates[array]`
- `hasInterface[array]`: Interface(s) with which this device transmits/receives data. Links to one or more Interface entities.
- `hasPowerSupply[array]`: Power supply equipping this device. Links to one or more PowerSupply entities.
- `hasSensor[array]`: Textile-based sensor(s) used by this device to acquire information from the wearer or the surrounding environment. Links to one or more TextileBasedSensor entities. (Declared in TS 103 410-9 Table 2; not yet in the published ttl.)
- `consistsOf[array]`: Memory storage component(s) installed within this device. Links to one or more MemoryStorage entities.
- `followsPolicy[array]`: Policy/policies followed by this wearable device. Links to one or more Policy entities.
- `hasFunction[array]`: Function(s) this device is capable of. Links to one or more CommunicatingFunction, ControllingFunction, NavigatingFunction or NotifyingFunction entities.
- `isLocated[uri]`: General geographical association between this wearable device and its Wearer. Links to a Wearer entity. (More specific subclasses use isLocatedIn/isLocatedOn/isLocatedNear.)
- `sendsInformationTo[array]`: Other wearable device(s) this device sends information to. Links to one or more WearableDevice entities.
- `sendsNotificationsTo[array]`: Wearer(s) this device sends notifications to. Links to one or more Wearer entities.
- `monitors[array]`: Other device(s) this device monitors. Links to one or more WearableDevice entities.
- `measuresFeature[array]`: Feature(s) of interest measured by this device, independently of any inferable measurement relationship. Links to one or more Wearer, User, LivingOrganism or Software entities. (Declared in TS 103 410-9 Table 2 narrative; not yet in the published ttl.)
- `controlsFeature[array]`: Feature(s) of interest controlled by this device. Links to one or more Wearer, User, LivingOrganism or Software entities. (Declared in TS 103 410-9 Table 2 narrative; not yet in the published ttl.)
- `height[number]`: Height dimension of the wearable device, in centimetres (s4wear:hasHeight).
- `length[number]`: Length dimension of the wearable device, in centimetres (s4wear:hasLength).
- `width[number]`: Width dimension of the wearable device, in centimetres (s4wear:hasWidth).
- `weight[number]`: Weight of the wearable device, in grams (s4wear:hasWeight).
- `operatingTemperature[number]`: Optimal operating temperature of the wearable device, in degrees Celsius (s4wear:hasOperatingTemperature).
- `dataTransmissionRate[number]`: Data transmission rate of the wearable device, in Mbps (s4wear:hasDataTransmissionRate).
- `storage[number]`: Memory storage capacity of the wearable device, in MB (s4wear:hasStorage).
- `batteryRemainingTime[number]`: Time until the device's battery is discharged, in minutes. Open-vocabulary value standing in for the s4wear:BatteryRemainingTime (ElectricalProperty) named individual.
- `acousticEmission[number]`: Acoustic emission of the wearable, in dB. Open-vocabulary value standing in for the s4wear:AcousticEmission (EmissionProperty) named individual.
- `heatEmission[number]`: Heat emission of the wearable, in degrees Celsius. Open-vocabulary value standing in for the s4wear:HeatEmission (EmissionProperty) named individual.
- `radioFrequencyEmission[number]`: Radio frequency emission of the wearable, in dBm. Open-vocabulary value standing in for the s4wear:RadioFrequencyEmission (EmissionProperty) named individual.
- `airQuality[number]`: Air quality index measured by the wearable's environmental sensor. Open-vocabulary value standing in for the s4wear:AirQuality (EnvironmentalProperty) named individual.
- `soundLevel[number]`: Ambient sound level measured by the wearable, in dB. Open-vocabulary value standing in for the s4wear:SoundLevel (EnvironmentalProperty) named individual.
- `temperature[number]`: Ambient temperature measured by the wearable, in degrees Celsius. Open-vocabulary value standing in for the s4wear:Temperature (EnvironmentalProperty) named individual.
- `crowdSize[integer]`: Size of a crowd detected by the wearable (e.g. a crowd-control device). Open-vocabulary value standing in for the s4wear:CrowdSize (CrowdProperty) named individual.
- `queueSize[integer]`: Size of a queue detected by the wearable. Open-vocabulary value standing in for the s4wear:QueueSize (CrowdProperty) named individual.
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
WearableDevice:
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
      - WearableDevice
      description: NGSI-LD Entity type. It must be equal to 'WearableDevice'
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
    location:
      type: object
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          items:
            type: number
          minItems: 2
          maxItems: 2
      description: Current geolocation of the wearable device (it is a subclass of geo:Feature).
      x-ngsi:
        type: GeoProperty
        model: https://purl.org/geojson/vocab#Point
    hasInterface:
      type: array
      items:
        type: string
        format: uri
      description: Interface(s) with which this device transmits/receives data. Links to one or more Interface entities.
      x-ngsi:
        type: Relationship
    hasPowerSupply:
      type: array
      items:
        type: string
        format: uri
      description: Power supply equipping this device. Links to one or more PowerSupply entities.
      x-ngsi:
        type: Relationship
    hasSensor:
      type: array
      items:
        type: string
        format: uri
      description: Textile-based sensor(s) used by this device to acquire information from the wearer or the surrounding environment. Links to one or more TextileBasedSensor entities. (Declared in TS 103 410-9 Table 2; not yet in the published ttl.)
      x-ngsi:
        type: Relationship
    consistsOf:
      type: array
      items:
        type: string
        format: uri
      description: Memory storage component(s) installed within this device. Links to one or more MemoryStorage entities.
      x-ngsi:
        type: Relationship
    followsPolicy:
      type: array
      items:
        type: string
        format: uri
      description: Policy/policies followed by this wearable device. Links to one or more Policy entities.
      x-ngsi:
        type: Relationship
    hasFunction:
      type: array
      items:
        type: string
        format: uri
      description: Function(s) this device is capable of. Links to one or more CommunicatingFunction, ControllingFunction, NavigatingFunction or NotifyingFunction entities.
      x-ngsi:
        type: Relationship
    isLocated:
      type: string
      format: uri
      description: General geographical association between this wearable device and its Wearer. Links to a Wearer entity. (More specific subclasses use isLocatedIn/isLocatedOn/isLocatedNear.)
      x-ngsi:
        type: Relationship
    sendsInformationTo:
      type: array
      items:
        type: string
        format: uri
      description: Other wearable device(s) this device sends information to. Links to one or more WearableDevice entities.
      x-ngsi:
        type: Relationship
    sendsNotificationsTo:
      type: array
      items:
        type: string
        format: uri
      description: Wearer(s) this device sends notifications to. Links to one or more Wearer entities.
      x-ngsi:
        type: Relationship
    monitors:
      type: array
      items:
        type: string
        format: uri
      description: Other device(s) this device monitors. Links to one or more WearableDevice entities.
      x-ngsi:
        type: Relationship
    measuresFeature:
      type: array
      items:
        type: string
        format: uri
      description: Feature(s) of interest measured by this device, independently of any inferable measurement relationship. Links to one or more Wearer, User, LivingOrganism or Software entities. (Declared in TS 103 410-9 Table 2 narrative; not yet in the published ttl.)
      x-ngsi:
        type: Relationship
    controlsFeature:
      type: array
      items:
        type: string
        format: uri
      description: Feature(s) of interest controlled by this device. Links to one or more Wearer, User, LivingOrganism or Software entities. (Declared in TS 103 410-9 Table 2 narrative; not yet in the published ttl.)
      x-ngsi:
        type: Relationship
    height:
      type: number
      description: Height dimension of the wearable device, in centimetres (s4wear:hasHeight).
      x-ngsi:
        type: Property
    length:
      type: number
      description: Length dimension of the wearable device, in centimetres (s4wear:hasLength).
      x-ngsi:
        type: Property
    width:
      type: number
      description: Width dimension of the wearable device, in centimetres (s4wear:hasWidth).
      x-ngsi:
        type: Property
    weight:
      type: number
      description: Weight of the wearable device, in grams (s4wear:hasWeight).
      x-ngsi:
        type: Property
    operatingTemperature:
      type: number
      description: Optimal operating temperature of the wearable device, in degrees Celsius (s4wear:hasOperatingTemperature).
      x-ngsi:
        type: Property
    dataTransmissionRate:
      type: number
      description: Data transmission rate of the wearable device, in Mbps (s4wear:hasDataTransmissionRate).
      x-ngsi:
        type: Property
    storage:
      type: number
      description: Memory storage capacity of the wearable device, in MB (s4wear:hasStorage).
      x-ngsi:
        type: Property
    batteryRemainingTime:
      type: number
      description: Time until the device's battery is discharged, in minutes. Open-vocabulary value standing in for the s4wear:BatteryRemainingTime (ElectricalProperty) named individual.
      x-ngsi:
        type: Property
    acousticEmission:
      type: number
      description: Acoustic emission of the wearable, in dB. Open-vocabulary value standing in for the s4wear:AcousticEmission (EmissionProperty) named individual.
      x-ngsi:
        type: Property
    heatEmission:
      type: number
      description: Heat emission of the wearable, in degrees Celsius. Open-vocabulary value standing in for the s4wear:HeatEmission (EmissionProperty) named individual.
      x-ngsi:
        type: Property
    radioFrequencyEmission:
      type: number
      description: Radio frequency emission of the wearable, in dBm. Open-vocabulary value standing in for the s4wear:RadioFrequencyEmission (EmissionProperty) named individual.
      x-ngsi:
        type: Property
    airQuality:
      type: number
      description: Air quality index measured by the wearable's environmental sensor. Open-vocabulary value standing in for the s4wear:AirQuality (EnvironmentalProperty) named individual.
      x-ngsi:
        type: Property
    soundLevel:
      type: number
      description: Ambient sound level measured by the wearable, in dB. Open-vocabulary value standing in for the s4wear:SoundLevel (EnvironmentalProperty) named individual.
      x-ngsi:
        type: Property
    temperature:
      type: number
      description: Ambient temperature measured by the wearable, in degrees Celsius. Open-vocabulary value standing in for the s4wear:Temperature (EnvironmentalProperty) named individual.
      x-ngsi:
        type: Property
    crowdSize:
      type: integer
      description: Size of a crowd detected by the wearable (e.g. a crowd-control device). Open-vocabulary value standing in for the s4wear:CrowdSize (CrowdProperty) named individual.
      x-ngsi:
        type: Property
    queueSize:
      type: integer
      description: Size of a queue detected by the wearable. Open-vocabulary value standing in for the s4wear:QueueSize (CrowdProperty) named individual.
      x-ngsi:
        type: Property
  type: object
  description: 'https://saref.etsi.org/saref4wear/WearableDevice. A device that is intended to be located near, on or in an organism (its Wearer). Abstract parent of InBodyWearable, OnBodyWearable, NearBodyWearable, TextileBasedWearable and FabricWearable. Subclass of geo:Feature and saref:Device per the SAREF4WEAR ontology (ETSI TS 103 410-9 clause 4.2.3). The ontology''s WearableProperty/ElectricalProperty/ElectricalSafetyProperty/EmissionProperty grouping classes, plus EnvironmentalProperty/CrowdProperty (measured by a wearable''s environmental/crowd sensors per TS 103 410-9 Figures 6 and 9), are not modelled as separate top-level entities: per explicit translation instruction, each of their named-individual measurement kinds (BatteryRemainingTime, AcousticEmission, HeatEmission, RadioFrequencyEmission, AirQuality, SoundLevel, Temperature, CrowdSize, QueueSize) becomes a directly-named open-vocabulary attribute on this entity instead -- see standard-metadata.yaml for the full rationale. ElectricalSafetyProperty defines no named individual in SAREF4WEAR v2.1.1 and therefore yields no attribute here. hasSensor, measuresFeature and controlsFeature are declared in TS 103 410-9 Table 2 but not yet present in the published saref4wear.ttl v2.1.1 serialization; they are included here under the same s4wear namespace per the normative text.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4WEAR,Wearables,Device,eHealth
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/WearableDevice/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4wear
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### WearableDevice NGSI-v2 key-values Example

Here is an example of a WearableDevice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableDevice:Garmin745XT",
  "type": "WearableDevice",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "location": {
    "type": "Point",
    "coordinates": [
      9.19,
      45.4642
    ]
  },
  "hasInterface": [
    "urn:ngsi-ld:Interface:BLE-01"
  ],
  "hasPowerSupply": [
    "urn:ngsi-ld:PowerSupply:LiPo-250mAh"
  ],
  "hasFunction": [
    "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01"
  ],
  "isLocated": "urn:ngsi-ld:Wearer:Runner1",
  "sendsNotificationsTo": [
    "urn:ngsi-ld:Wearer:Runner1"
  ],
  "height": 4.6,
  "width": 4.6,
  "weight": 38,
  "operatingTemperature": 25,
  "dataTransmissionRate": 1.0,
  "storage": 64,
  "batteryRemainingTime": 420
}
```

</details>

#### WearableDevice NGSI-v2 normalized Example

Here is an example of a WearableDevice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableDevice:Garmin745XT",
  "type": "WearableDevice",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T09:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T09:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4wear/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4WEAR"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        9.19,
        45.4642
      ]
    }
  },
  "hasInterface": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Interface:BLE-01"
    ]
  },
  "hasPowerSupply": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PowerSupply:LiPo-250mAh"
    ]
  },
  "hasFunction": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01"
    ]
  },
  "isLocated": {
    "type": "URL",
    "value": "urn:ngsi-ld:Wearer:Runner1"
  },
  "sendsNotificationsTo": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Wearer:Runner1"
    ]
  },
  "height": {
    "type": "Number",
    "value": 4.6
  },
  "width": {
    "type": "Number",
    "value": 4.6
  },
  "weight": {
    "type": "Number",
    "value": 38
  },
  "operatingTemperature": {
    "type": "Number",
    "value": 25
  },
  "dataTransmissionRate": {
    "type": "Number",
    "value": 1.0
  },
  "storage": {
    "type": "Number",
    "value": 64
  },
  "batteryRemainingTime": {
    "type": "Number",
    "value": 420
  }
}
```

</details>

#### WearableDevice NGSI-LD key-values Example

Here is an example of a WearableDevice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableDevice:Garmin745XT",
  "type": "WearableDevice",
  "dateCreated": "2026-10-14T09:00:00Z",
  "dateModified": "2026-10-14T09:00:00Z",
  "source": "https://saref.etsi.org/saref4wear/v2.1.1/",
  "dataProvider": "SAREF4WEAR",
  "location": {
    "type": "Point",
    "coordinates": [
      9.19,
      45.4642
    ]
  },
  "hasInterface": [
    "urn:ngsi-ld:Interface:BLE-01"
  ],
  "hasPowerSupply": [
    "urn:ngsi-ld:PowerSupply:LiPo-250mAh"
  ],
  "hasFunction": [
    "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01"
  ],
  "isLocated": "urn:ngsi-ld:Wearer:Runner1",
  "sendsNotificationsTo": [
    "urn:ngsi-ld:Wearer:Runner1"
  ],
  "height": 4.6,
  "width": 4.6,
  "weight": 38,
  "operatingTemperature": 25,
  "dataTransmissionRate": 1.0,
  "storage": 64,
  "batteryRemainingTime": 420,
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/WearableDevice/context.jsonld"
  ]
}
```

</details>

#### WearableDevice NGSI-LD normalized Example

Here is an example of a WearableDevice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableDevice:Garmin745XT",
  "type": "WearableDevice",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T09:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T09:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4wear/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4WEAR"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        9.19,
        45.4642
      ]
    }
  },
  "hasInterface": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Interface:BLE-01"
    ]
  },
  "hasPowerSupply": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PowerSupply:LiPo-250mAh"
    ]
  },
  "hasFunction": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CommunicatingFunction:BLE-Sync-01"
    ]
  },
  "isLocated": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Wearer:Runner1"
  },
  "sendsNotificationsTo": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Wearer:Runner1"
    ]
  },
  "height": {
    "type": "Property",
    "value": 4.6
  },
  "width": {
    "type": "Property",
    "value": 4.6
  },
  "weight": {
    "type": "Property",
    "value": 38
  },
  "operatingTemperature": {
    "type": "Property",
    "value": 25
  },
  "dataTransmissionRate": {
    "type": "Property",
    "value": 1.0
  },
  "storage": {
    "type": "Property",
    "value": 64
  },
  "batteryRemainingTime": {
    "type": "Property",
    "value": 420
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4wear/models/WearableDevice/context.jsonld"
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
