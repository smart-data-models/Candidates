<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: HealthDevice
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://saref.etsi.org/saref4ehaw/HealthDevice. Health devices, e.g. BAN hub, health sensor/actuator/wearable (ttl rdfs:comment). Modelled as a subClassOf saref:Device. Superclass of HealthActuator, HealthSensor, HealthWearable and BanHub, all zero-own-property candidates that inherit every property declared here. HealthDevice carries the bulk of device characteristics in this extension because the ttl defines most of them only as undomained saref:Property/saref:FeatureKind individuals (comments like 'of a device'/'of a feature of interest'), and HealthDevice is the most specific common class in this extension that is not itself a zero-own-property leaf class.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'HealthDevice'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `serialNb[string]`: The serial number of a health device. ttl-confirmed, domain HealthDevice (s4ehaw:serialNb). Model: [https://saref.etsi.org/saref4ehaw/serialNb](https://saref.etsi.org/saref4ehaw/serialNb)
- `isAttachedTo[uri]`: A health Device is attached to a health actor such as a patient, a user and or a caregiver. ttl-confirmed, domain HealthDevice, range HealthActor (s4ehaw:isAttachedTo). Model: [https://saref.etsi.org/saref4ehaw/isAttachedTo](https://saref.etsi.org/saref4ehaw/isAttachedTo)
- `hasInterface[array]`: A health device has one or multiple interfaces (Bluetooth, UWB, IEEE 802.15.6, serial interface, etc.). Attested in ETSI TS 103 410-8 Table 4 (domain HealthDevice, range Interface); NOT found as a declared OWL property in the currently-published saref4ehaw.ttl (dcterms:modified 2025-04-25) -- flagged as a possible ttl/TS synchronisation gap, provisional IRI constructed by namespace pattern. Target entity type is CommunicationInterface. Model: [https://saref.etsi.org/saref4ehaw/hasInterface](https://saref.etsi.org/saref4ehaw/hasInterface)
- `locationRelativeToBody[string]`: The location of the device relative to the body (on the body surface or implanted). ttl-confirmed State class, the body-relative branch of the generic Location State ('on - body surface - or in the body - implant -'); attached to HealthDevice because the ttl's explicit OWL restriction hasState hasValue Location is declared directly on HealthDevice (see also HealthActor.hasPhysicalLocation for the other, geolocation branch of the same generic Location State). Model: [https://saref.etsi.org/saref4ehaw/LocationRelativeToBody](https://saref.etsi.org/saref4ehaw/LocationRelativeToBody)
- `availableFlash[number]`: The available flash memory (in bytes) of a device. It is a dynamic attribute. ttl-confirmed individual (undomained saref:Property); ETSI TS 103 410-8 Table 5 additionally tables a lowercase-initial s4ehaw:availableFlash as a formal xsd:long DatatypeProperty with domain HealthDevice. Model: [https://saref.etsi.org/saref4ehaw/AvailableFlash](https://saref.etsi.org/saref4ehaw/AvailableFlash)
- `availableRam[number]`: Indicates the available volatile memory space (in bytes) of a device. It is a dynamic attribute. Same pattern as availableFlash; TS Table 5 confirms domain HealthDevice. Model: [https://saref.etsi.org/saref4ehaw/AvailableRam](https://saref.etsi.org/saref4ehaw/AvailableRam)
- `remainingBatteryLevel[number]`: The level of remaining battery (if any, in percent) for a health device. It is a dynamic attribute. Same pattern as availableFlash; TS Table 5 confirms domain HealthDevice. Model: [https://saref.etsi.org/saref4ehaw/RemainingBatteryLevel](https://saref.etsi.org/saref4ehaw/RemainingBatteryLevel)
- `computingPower[object]`: The computing power capabilities of a device. ttl-confirmed (s4ehaw:ComputingPower rdf:type saref:Property; saref:consistsOf s4ehaw:DutyCycle, s4ehaw:MaximumFlash, s4ehaw:MaximumRam, s4ehaw:CPUFrequency); ETSI TS 103 410-8 Figure 4 attaches it to HealthDevice via the reused saref:hasProperty relationship. Model: [https://saref.etsi.org/saref4ehaw/ComputingPower](https://saref.etsi.org/saref4ehaw/ComputingPower)
  - `dutyCycle[number]`: The duty cycle of an embedded processor of a device, typically in percent. Model: [https://saref.etsi.org/saref4ehaw/DutyCycle.](https://saref.etsi.org/saref4ehaw/DutyCycle.)
  - `maximumFlash[number]`: The maximum flash memory space (in bytes) of a device. Model: [https://saref.etsi.org/saref4ehaw/MaximumFlash.](https://saref.etsi.org/saref4ehaw/MaximumFlash.)
  - `maximumRam[number]`: The maximum volatile memory space (in bytes) of a device. Model: [https://saref.etsi.org/saref4ehaw/MaximumRam.](https://saref.etsi.org/saref4ehaw/MaximumRam.)
  - `cpuFrequency[number]`: The number of instructions an embedded processor within a device can perform per second (MIPS). Model: [https://saref.etsi.org/saref4ehaw/CPUFrequency.](https://saref.etsi.org/saref4ehaw/CPUFrequency.)
- `powerSource[array]`: Characteristic describing the energy source of the health device. ttl individual, undomained (section header plus 5 saref:FeatureKind individuals: SolarPowered, BatteryPowered, MainsPowered, Rechargeable, NotRechargeable); attached to HealthDevice per its own comment 'Characteristic describing energy source and battery related capabilities of the health device'. Model: [https://saref.etsi.org/saref4ehaw/PowerSource](https://saref.etsi.org/saref4ehaw/PowerSource)
- `rechargeable[boolean]`: Whether the device's power source is rechargeable. ttl individual, undomained; simplifies the Rechargeable/NotRechargeable FeatureKind pair into one boolean. Model: [https://saref.etsi.org/saref4ehaw/Rechargeable](https://saref.etsi.org/saref4ehaw/Rechargeable)
- `numberOfPowerSource[integer]`: Number of power sources of the device. ttl-confirmed individual, undomained. Model: [https://saref.etsi.org/saref4ehaw/NumberOfPowerSource](https://saref.etsi.org/saref4ehaw/NumberOfPowerSource)
- `availablePowerLevel[number]`: Power level still available for the device to function. ttl-confirmed individual, undomained. Model: [https://saref.etsi.org/saref4ehaw/AvailablePowerLevel](https://saref.etsi.org/saref4ehaw/AvailablePowerLevel)
- `dimensions[object]`: The dimensions of the device, consisting of a length, a width and a height. ttl-confirmed (s4ehaw:Dimensions rdf:type saref:Property; saref:consistsOf s4ehaw:Height, s4ehaw:Width, s4ehaw:Length), undomained; attached to HealthDevice as a physical-device characteristic. Model: [https://saref.etsi.org/saref4ehaw/Dimensions](https://saref.etsi.org/saref4ehaw/Dimensions)
  - `height[number]`: The height dimension of the device. Model: [https://saref.etsi.org/saref4ehaw/Height.](https://saref.etsi.org/saref4ehaw/Height.)
  - `width[number]`: The width dimension of the device. Model: [https://saref.etsi.org/saref4ehaw/Width.](https://saref.etsi.org/saref4ehaw/Width.)
  - `length[number]`: The length dimension of the device. Model: [https://saref.etsi.org/saref4ehaw/Length.](https://saref.etsi.org/saref4ehaw/Length.)
- `weight[number]`: The weight of the device. ttl-confirmed individual, undomained. Model: [https://saref.etsi.org/saref4ehaw/Weight](https://saref.etsi.org/saref4ehaw/Weight)
- `sendingFrequency[number]`: The sending frequency of a device with a periodic communication function. ttl-confirmed individual, undomained. Model: [https://saref.etsi.org/saref4ehaw/SendingFrequency](https://saref.etsi.org/saref4ehaw/SendingFrequency)
- `precision[number]`: The degree of reproducibility of a measured quantity (when the same quantity is measured several times how close are the measurements from each other). ttl-confirmed individual, undomained. Model: [https://saref.etsi.org/saref4ehaw/Precision](https://saref.etsi.org/saref4ehaw/Precision)
- `hasFunction[array]`: Reused SAREF core relationship; summarises the SAREF4EHAW-defined saref:Function individuals this device may support (ttl-confirmed individuals, domain not restricted to HealthDevice specifically). Model: [https://saref.etsi.org/core/hasFunction](https://saref.etsi.org/core/hasFunction)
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
HealthDevice:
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
      - HealthDevice
      description: NGSI-LD Entity type. It must be equal to 'HealthDevice'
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
    serialNb:
      type: string
      description: The serial number of a health device. ttl-confirmed, domain HealthDevice (s4ehaw:serialNb).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/serialNb
    isAttachedTo:
      type: string
      format: uri
      description: A health Device is attached to a health actor such as a patient, a user and or a caregiver. ttl-confirmed, domain HealthDevice, range HealthActor (s4ehaw:isAttachedTo).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/isAttachedTo
    hasInterface:
      type: array
      items:
        type: string
        format: uri
      description: A health device has one or multiple interfaces (Bluetooth, UWB, IEEE 802.15.6, serial interface, etc.). Attested in ETSI TS 103 410-8 Table 4 (domain HealthDevice, range Interface); NOT found as a declared OWL property in the currently-published saref4ehaw.ttl (dcterms:modified 2025-04-25) -- flagged as a possible ttl/TS synchronisation gap, provisional IRI constructed by namespace pattern. Target entity type is CommunicationInterface.
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/saref4ehaw/hasInterface
    locationRelativeToBody:
      type: string
      enum:
      - ArmpitWeared
      - WristWeared
      - ImplantLocation
      description: The location of the device relative to the body (on the body surface or implanted). ttl-confirmed State class, the body-relative branch of the generic Location State ('on - body surface - or in the body - implant -'); attached to HealthDevice because the ttl's explicit OWL restriction hasState hasValue Location is declared directly on HealthDevice (see also HealthActor.hasPhysicalLocation for the other, geolocation branch of the same generic Location State).
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/LocationRelativeToBody
    availableFlash:
      type: number
      description: The available flash memory (in bytes) of a device. It is a dynamic attribute. ttl-confirmed individual (undomained saref:Property); ETSI TS 103 410-8 Table 5 additionally tables a lowercase-initial s4ehaw:availableFlash as a formal xsd:long DatatypeProperty with domain HealthDevice.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/AvailableFlash
    availableRam:
      type: number
      description: Indicates the available volatile memory space (in bytes) of a device. It is a dynamic attribute. Same pattern as availableFlash; TS Table 5 confirms domain HealthDevice.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/AvailableRam
    remainingBatteryLevel:
      type: number
      description: The level of remaining battery (if any, in percent) for a health device. It is a dynamic attribute. Same pattern as availableFlash; TS Table 5 confirms domain HealthDevice.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/RemainingBatteryLevel
    computingPower:
      type: object
      description: The computing power capabilities of a device. ttl-confirmed (s4ehaw:ComputingPower rdf:type saref:Property; saref:consistsOf s4ehaw:DutyCycle, s4ehaw:MaximumFlash, s4ehaw:MaximumRam, s4ehaw:CPUFrequency); ETSI TS 103 410-8 Figure 4 attaches it to HealthDevice via the reused saref:hasProperty relationship.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/ComputingPower
      properties:
        dutyCycle:
          type: number
          description: The duty cycle of an embedded processor of a device, typically in percent
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/DutyCycle.
        maximumFlash:
          type: number
          description: The maximum flash memory space (in bytes) of a device
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/MaximumFlash.
        maximumRam:
          type: number
          description: The maximum volatile memory space (in bytes) of a device
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/MaximumRam.
        cpuFrequency:
          type: number
          description: The number of instructions an embedded processor within a device can perform per second (MIPS)
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/CPUFrequency.
    powerSource:
      type: array
      items:
        type: string
        enum:
        - SolarPowered
        - BatteryPowered
        - MainsPowered
      description: 'Characteristic describing the energy source of the health device. ttl individual, undomained (section header plus 5 saref:FeatureKind individuals: SolarPowered, BatteryPowered, MainsPowered, Rechargeable, NotRechargeable); attached to HealthDevice per its own comment ''Characteristic describing energy source and battery related capabilities of the health device''.'
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/PowerSource
    rechargeable:
      type: boolean
      description: Whether the device's power source is rechargeable. ttl individual, undomained; simplifies the Rechargeable/NotRechargeable FeatureKind pair into one boolean.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/Rechargeable
    numberOfPowerSource:
      type: integer
      description: Number of power sources of the device. ttl-confirmed individual, undomained.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/NumberOfPowerSource
    availablePowerLevel:
      type: number
      description: Power level still available for the device to function. ttl-confirmed individual, undomained.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/AvailablePowerLevel
    dimensions:
      type: object
      description: The dimensions of the device, consisting of a length, a width and a height. ttl-confirmed (s4ehaw:Dimensions rdf:type saref:Property; saref:consistsOf s4ehaw:Height, s4ehaw:Width, s4ehaw:Length), undomained; attached to HealthDevice as a physical-device characteristic.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/Dimensions
      properties:
        height:
          type: number
          description: The height dimension of the device
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/Height.
        width:
          type: number
          description: The width dimension of the device
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/Width.
        length:
          type: number
          description: The length dimension of the device
          x-ngsi:
            model: https://saref.etsi.org/saref4ehaw/Length.
    weight:
      type: number
      description: The weight of the device. ttl-confirmed individual, undomained.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/Weight
    sendingFrequency:
      type: number
      description: The sending frequency of a device with a periodic communication function. ttl-confirmed individual, undomained.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/SendingFrequency
    precision:
      type: number
      description: The degree of reproducibility of a measured quantity (when the same quantity is measured several times how close are the measurements from each other). ttl-confirmed individual, undomained.
      x-ngsi:
        type: Property
        model: https://saref.etsi.org/saref4ehaw/Precision
    hasFunction:
      type: array
      items:
        type: string
        enum:
        - CommunicationFunction
        - PeriodicCommunicationFunction
        - EventDrivenCommunicationFunction
        - OnRequestCommunicationFunction
        - Alarm
        - Reminder
      description: Reused SAREF core relationship; summarises the SAREF4EHAW-defined saref:Function individuals this device may support (ttl-confirmed individuals, domain not restricted to HealthDevice specifically).
      x-ngsi:
        type: Relationship
        model: https://saref.etsi.org/core/hasFunction
  type: object
  description: https://saref.etsi.org/saref4ehaw/HealthDevice. Health devices, e.g. BAN hub, health sensor/actuator/wearable (ttl rdfs:comment). Modelled as a subClassOf saref:Device. Superclass of HealthActuator, HealthSensor, HealthWearable and BanHub, all zero-own-property candidates that inherit every property declared here. HealthDevice carries the bulk of device characteristics in this extension because the ttl defines most of them only as undomained saref:Property/saref:FeatureKind individuals (comments like 'of a device'/'of a feature of interest'), and HealthDevice is the most specific common class in this extension that is not itself a zero-own-property leaf class.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: SAREF4EHAW,eHealth,Device
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthDevice/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/saref4ehaw
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### HealthDevice NGSI-v2 key-values Example

Here is an example of a HealthDevice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthDevice:example01",
  "type": "HealthDevice",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "serialNb": "SN-DEMO-00123",
  "isAttachedTo": "urn:ngsi-ld:Patient:example01",
  "hasInterface": ["urn:ngsi-ld:CommunicationInterface:example01"],
  "locationRelativeToBody": "WristWeared",
  "availableFlash": 1048576,
  "availableRam": 262144,
  "remainingBatteryLevel": 78,
  "computingPower": {
    "dutyCycle": 12.5,
    "maximumFlash": 4194304,
    "maximumRam": 524288,
    "cpuFrequency": 48
  },
  "powerSource": ["BatteryPowered"],
  "rechargeable": true,
  "numberOfPowerSource": 1,
  "availablePowerLevel": 78,
  "dimensions": {
    "height": 1.2,
    "width": 4.5,
    "length": 4.5
  },
  "weight": 35,
  "sendingFrequency": 0.1,
  "precision": 0.02,
  "hasFunction": ["PeriodicCommunicationFunction", "Alarm"]
}
```

</details>

#### HealthDevice NGSI-v2 normalized Example

Here is an example of a HealthDevice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthDevice:example01",
  "type": "HealthDevice",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "SAREF4EHAW"
  },
  "serialNb": {
    "type": "Text",
    "value": "SN-DEMO-00123"
  },
  "isAttachedTo": {
    "type": "URL",
    "value": "urn:ngsi-ld:Patient:example01"
  },
  "hasInterface": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CommunicationInterface:example01"
    ]
  },
  "locationRelativeToBody": {
    "type": "Text",
    "value": "WristWeared"
  },
  "availableFlash": {
    "type": "Number",
    "value": 1048576
  },
  "availableRam": {
    "type": "Number",
    "value": 262144
  },
  "remainingBatteryLevel": {
    "type": "Number",
    "value": 78
  },
  "computingPower": {
    "type": "StructuredValue",
    "value": {
      "dutyCycle": 12.5,
      "maximumFlash": 4194304,
      "maximumRam": 524288,
      "cpuFrequency": 48
    }
  },
  "powerSource": {
    "type": "StructuredValue",
    "value": [
      "BatteryPowered"
    ]
  },
  "rechargeable": {
    "type": "Boolean",
    "value": true
  },
  "numberOfPowerSource": {
    "type": "Number",
    "value": 1
  },
  "availablePowerLevel": {
    "type": "Number",
    "value": 78
  },
  "dimensions": {
    "type": "StructuredValue",
    "value": {
      "height": 1.2,
      "width": 4.5,
      "length": 4.5
    }
  },
  "weight": {
    "type": "Number",
    "value": 35
  },
  "sendingFrequency": {
    "type": "Number",
    "value": 0.1
  },
  "precision": {
    "type": "Number",
    "value": 0.02
  },
  "hasFunction": {
    "type": "StructuredValue",
    "value": [
      "PeriodicCommunicationFunction",
      "Alarm"
    ]
  }
}
```

</details>

#### HealthDevice NGSI-LD key-values Example

Here is an example of a HealthDevice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthDevice:example01",
  "type": "HealthDevice",
  "dateCreated": "2026-10-14T10:00:00Z",
  "dateModified": "2026-10-14T10:00:00Z",
  "source": "https://saref.etsi.org/saref4ehaw/v2.1.1/",
  "dataProvider": "SAREF4EHAW",
  "serialNb": "SN-DEMO-00123",
  "isAttachedTo": "urn:ngsi-ld:Patient:example01",
  "hasInterface": [
    "urn:ngsi-ld:CommunicationInterface:example01"
  ],
  "locationRelativeToBody": "WristWeared",
  "availableFlash": 1048576,
  "availableRam": 262144,
  "remainingBatteryLevel": 78,
  "computingPower": {
    "dutyCycle": 12.5,
    "maximumFlash": 4194304,
    "maximumRam": 524288,
    "cpuFrequency": 48
  },
  "powerSource": [
    "BatteryPowered"
  ],
  "rechargeable": true,
  "numberOfPowerSource": 1,
  "availablePowerLevel": 78,
  "dimensions": {
    "height": 1.2,
    "width": 4.5,
    "length": 4.5
  },
  "weight": 35,
  "sendingFrequency": 0.1,
  "precision": 0.02,
  "hasFunction": [
    "PeriodicCommunicationFunction",
    "Alarm"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthDevice/context.jsonld"
  ]
}
```

</details>

#### HealthDevice NGSI-LD normalized Example

Here is an example of a HealthDevice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:HealthDevice:example01",
  "type": "HealthDevice",
  "dateCreated": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-10-14T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://saref.etsi.org/saref4ehaw/v2.1.1/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "SAREF4EHAW"
  },
  "serialNb": {
    "type": "Property",
    "value": "SN-DEMO-00123"
  },
  "isAttachedTo": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Patient:example01"
  },
  "hasInterface": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CommunicationInterface:example01"
    ]
  },
  "locationRelativeToBody": {
    "type": "Property",
    "value": "WristWeared"
  },
  "availableFlash": {
    "type": "Property",
    "value": 1048576
  },
  "availableRam": {
    "type": "Property",
    "value": 262144
  },
  "remainingBatteryLevel": {
    "type": "Property",
    "value": 78
  },
  "computingPower": {
    "type": "Property",
    "value": {
      "dutyCycle": 12.5,
      "maximumFlash": 4194304,
      "maximumRam": 524288,
      "cpuFrequency": 48
    }
  },
  "powerSource": {
    "type": "Property",
    "value": [
      "BatteryPowered"
    ]
  },
  "rechargeable": {
    "type": "Property",
    "value": true
  },
  "numberOfPowerSource": {
    "type": "Property",
    "value": 1
  },
  "availablePowerLevel": {
    "type": "Property",
    "value": 78
  },
  "dimensions": {
    "type": "Property",
    "value": {
      "height": 1.2,
      "width": 4.5,
      "length": 4.5
    }
  },
  "weight": {
    "type": "Property",
    "value": 35
  },
  "sendingFrequency": {
    "type": "Property",
    "value": 0.1
  },
  "precision": {
    "type": "Property",
    "value": 0.02
  },
  "hasFunction": {
    "type": "Property",
    "value": [
      "PeriodicCommunicationFunction",
      "Alarm"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/saref4ehaw/models/HealthDevice/context.jsonld"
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
