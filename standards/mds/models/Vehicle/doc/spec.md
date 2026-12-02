<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Vehicle
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A vehicle (device) registered by a mobility provider in MDS: identity, vehicle type, propulsion and capabilities. (MDS 2.1.0, data-types.md section 'Vehicles'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Vehicle:&lt;device_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Vehicle'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `device_id[uuid]`: A unique device ID in UUID format, should match this device in Provider. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/device_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/device_id)
- `provider_id[uuid]`: A UUID for the Provider, unique within MDS. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/provider_id)
- `data_provider_id[uuid]`: If different than 'provider_id', a UUID for the data solution provider managing the data feed in this endpoint. See MDS provider list which includes both service operators and data solution providers. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/data_provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/data_provider_id)
- `vehicle_id[string]`: A unique vehicle identifier (visible code, license plate, etc), visible on the vehicle itself. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_id)
- `vehicle_type[string]`: The vehicle type. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_type](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_type)
- `vehicle_attributes[object]`: Mode Specific. Vehicle attributes given as mode-specific unordered key-value pairs. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_attributes](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_attributes)
- `propulsion_types[array]`: Array of propulsion types; allows multiple values. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/propulsion_types](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/propulsion_types)
- `accessibility_attributes[array]`: Mode Specific. Accessibility attributes given as an array of enumerated values. List of any accessibility attributes available on the vehicle. (Required if Available.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/accessibility_attributes](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/accessibility_attributes)
- `battery_capacity[integer]`: Capacity of battery expressed as milliamp hours (mAh) (Required if Available.) Units:'mAh'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/battery_capacity](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/battery_capacity)
- `fuel_capacity[integer]`: Capacity of fuel tank (liquid, solid, gaseous) expressed in liters. (Required if Available.) Units:'liters'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/fuel_capacity](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/fuel_capacity)
- `maximum_speed[integer]`: Maximum speed (kph) possible with vehicle under normal, flat incline, smooth surface conditions. Applicable if the device has a built-in or intelligent speed limiter/governor. (Required if Available.) Units:'km/h'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/maximum_speed](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/maximum_speed)
- `hardware_model[string]`: Number, identifier, or description of the main device hardware model. Can apply to any mode. (Required if Available.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/hardware_model](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/hardware_model)
- `commissioned[integer]`: Date/time the vehicle first starts providing service in the jurisdiction. Required if asked for by public agency. (Conditionally Required.) Units:'milliseconds since the Unix epoch (MDS Timestamp)'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/commissioned](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/commissioned)
- `decommissioned[integer]`: Date/time the vehicle stops providing service in the jurisdiction and is decommissioned. Required when the vehicle is retired from operations. (Conditionally Required.) Units:'milliseconds since the Unix epoch (MDS Timestamp)'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/decommissioned](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/decommissioned)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `device_id`
- `id`
- `propulsion_types`
- `provider_id`
- `type`
- `vehicle_id`
- `vehicle_type`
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
Vehicle:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Vehicle:<device_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Vehicle
      description: NGSI-LD Entity type. It must be equal to 'Vehicle'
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
      description: A sequence of characters giving the original source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    device_id:
      type: string
      format: uuid
      description: A unique device ID in UUID format, should match this device in Provider.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/device_id
    provider_id:
      type: string
      format: uuid
      description: A UUID for the Provider, unique within MDS. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/provider_id
    data_provider_id:
      type: string
      format: uuid
      description: If different than 'provider_id', a UUID for the data solution provider managing the data feed in this endpoint. See MDS provider list which includes both service operators and data solution providers.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/data_provider_id
    vehicle_id:
      type: string
      description: A unique vehicle identifier (visible code, license plate, etc), visible on the vehicle itself.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_id
    vehicle_type:
      type: string
      enum:
      - bicycle
      - bus
      - cargo_bicycle
      - car
      - delivery_robot
      - moped
      - motorcycle
      - scooter
      - scooter_standing
      - scooter_seated
      - truck
      - van
      - freight
      - other
      description: The vehicle type.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_type
    vehicle_attributes:
      type: object
      description: Mode Specific. Vehicle attributes given as mode-specific unordered key-value pairs.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/vehicle_attributes
    propulsion_types:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - human
        - electric_assist
        - electric
        - combustion
        - combustion_diesel
        - hybrid
        - hydrogen_fuel_cell
        - plug_in_hybrid
      description: Array of propulsion types; allows multiple values.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/propulsion_types
    accessibility_attributes:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - adaptive
        - wheelchair_accessible
        - audio_cue
        - visual_cue
        - remote_open
      description: Mode Specific. Accessibility attributes given as an array of enumerated values. List of any accessibility attributes available on the vehicle. (Required if Available.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/accessibility_attributes
    battery_capacity:
      type: integer
      description: Capacity of battery expressed as milliamp hours (mAh) (Required if Available.) Units:'mAh'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/battery_capacity
    fuel_capacity:
      type: integer
      description: Capacity of fuel tank (liquid, solid, gaseous) expressed in liters. (Required if Available.) Units:'liters'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/fuel_capacity
    maximum_speed:
      type: integer
      description: Maximum speed (kph) possible with vehicle under normal, flat incline, smooth surface conditions. Applicable if the device has a built-in or intelligent speed limiter/governor. (Required if Available.) Units:'km/h'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/maximum_speed
    hardware_model:
      type: string
      description: Number, identifier, or description of the main device hardware model. Can apply to any mode. (Required if Available.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/hardware_model
    commissioned:
      type: integer
      minimum: 0
      description: Date/time the vehicle first starts providing service in the jurisdiction. Required if asked for by public agency. (Conditionally Required.) Units:'milliseconds since the Unix epoch (MDS Timestamp)'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/commissioned
    decommissioned:
      type: integer
      minimum: 0
      description: Date/time the vehicle stops providing service in the jurisdiction and is decommissioned. Required when the vehicle is retired from operations. (Conditionally Required.) Units:'milliseconds since the Unix epoch (MDS Timestamp)'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#vehicles/decommissioned
  type: object
  description: 'A vehicle (device) registered by a mobility provider in MDS: identity, vehicle type, propulsion and capabilities. (MDS 2.1.0, data-types.md section ''Vehicles''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - device_id
  - provider_id
  - vehicle_id
  - vehicle_type
  - propulsion_types
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Vehicle/schema.json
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

#### Vehicle NGSI-v2 key-values Example

Here is an example of a Vehicle in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "type": "Vehicle",
  "device_id": "0e991e70-0eb3-5355-9f45-d8df004141cb",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "vehicle_id": "LOU-4821",
  "vehicle_type": "scooter_standing",
  "vehicle_attributes": {
    "year": 2025,
    "make": "ExampleMotors",
    "model": "S3"
  },
  "propulsion_types": [
    "electric"
  ],
  "battery_capacity": 15300,
  "maximum_speed": 25,
  "hardware_model": "IoT-module X2",
  "commissioned": 1772463600000,
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
}
```

</details>

#### Vehicle NGSI-v2 normalized Example

Here is an example of a Vehicle in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "type": "Vehicle",
  "device_id": {
    "type": "Text",
    "value": "0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "provider_id": {
    "type": "Text",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "vehicle_id": {
    "type": "Text",
    "value": "LOU-4821"
  },
  "vehicle_type": {
    "type": "Text",
    "value": "scooter_standing"
  },
  "vehicle_attributes": {
    "type": "StructuredValue",
    "value": {
      "year": 2025,
      "make": "ExampleMotors",
      "model": "S3"
    }
  },
  "propulsion_types": {
    "type": "StructuredValue",
    "value": [
      "electric"
    ]
  },
  "battery_capacity": {
    "type": "Number",
    "value": 15300
  },
  "maximum_speed": {
    "type": "Number",
    "value": 25
  },
  "hardware_model": {
    "type": "Text",
    "value": "IoT-module X2"
  },
  "commissioned": {
    "type": "Number",
    "value": 1772463600000
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  }
}
```

</details>

#### Vehicle NGSI-LD key-values Example

Here is an example of a Vehicle in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "type": "Vehicle",
  "device_id": "0e991e70-0eb3-5355-9f45-d8df004141cb",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "vehicle_id": "LOU-4821",
  "vehicle_type": "scooter_standing",
  "vehicle_attributes": {
    "year": 2025,
    "make": "ExampleMotors",
    "model": "S3"
  },
  "propulsion_types": [
    "electric"
  ],
  "battery_capacity": 15300,
  "maximum_speed": 25,
  "hardware_model": "IoT-module X2",
  "commissioned": 1772463600000,
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Vehicle/context.jsonld"
  ]
}
```

</details>

#### Vehicle NGSI-LD normalized Example

Here is an example of a Vehicle in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "type": "Vehicle",
  "device_id": {
    "type": "Property",
    "value": "0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "provider_id": {
    "type": "Property",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "vehicle_id": {
    "type": "Property",
    "value": "LOU-4821"
  },
  "vehicle_type": {
    "type": "Property",
    "value": "scooter_standing"
  },
  "vehicle_attributes": {
    "type": "Property",
    "value": {
      "year": 2025,
      "make": "ExampleMotors",
      "model": "S3"
    }
  },
  "propulsion_types": {
    "type": "Property",
    "value": [
      "electric"
    ]
  },
  "battery_capacity": {
    "type": "Property",
    "value": 15300
  },
  "maximum_speed": {
    "type": "Property",
    "value": 25
  },
  "hardware_model": {
    "type": "Property",
    "value": "IoT-module X2"
  },
  "commissioned": {
    "type": "Property",
    "value": 1772463600000
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Vehicle/context.jsonld"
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
