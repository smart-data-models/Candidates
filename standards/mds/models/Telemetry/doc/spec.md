<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Telemetry
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A standard point of MDS vehicle telemetry (GPS/GNSS position and sensor data) during or outside a trip. (MDS 2.1.0, data-types.md section 'Telemetry'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Telemetry:&lt;telemetry_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Telemetry'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `device_id[uri]`: A unique device ID in UUID format. Points to Vehicle entities (urn:ngsi-ld:Vehicle:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/device_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/device_id)
- `provider_id[uuid]`: A UUID for the Provider, unique within MDS. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/provider_id)
- `data_provider_id[uuid]`: If different than 'provider_id', a UUID for the data solution provider managing the data feed in this endpoint. See MDS provider list which includes both service operators and data solution providers. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/data_provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/data_provider_id)
- `telemetry_id[uuid]`: ID used for uniquely-identifying a Telemetry entry. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/telemetry_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/telemetry_id)
- `timestamp[integer]`: Date/time that event occurred. Based on GPS or GNSS clock. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/timestamp](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/timestamp)
- `publication_time[integer]`: Date/time that telemetry data became available through the telemetry endpoint. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/publication_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/publication_time)
- `trip_ids[*]`: If telemetry occurred during a trip, the ID of the trip(s). If not in a trip, 'null'. Points to Trip entities (urn:ngsi-ld:Trip:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/trip_ids](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/trip_ids)
- `journey_id[uuid]`: If telemetry occurred during a trip and journeys are used for the mode, the ID of the journey. If not in a trip, 'null'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/journey_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/journey_id)
- `stop_id[uri]`: Stop that the vehicle is currently located at. See Stops. (Required if Applicable.) Points to Stop entities (urn:ngsi-ld:Stop:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/stop_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/stop_id)
- `mdsLocation[object]`: Telemetry position data. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/location](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/location)
  - `lat[number]`: Latitude of the location.
  - `lng[number]`: Longitude of the location.
  - `altitude[number]`: Altitude above mean sea level in meters. (Required if Available.) Units:'meters'.
  - `heading[number]`: Degrees - clockwise starting at 0 degrees at true North. (Required if Available.) Units:'degrees'.
  - `speed[number]`: Estimated speed in meters / sec as reported by the GPS chipset. (Required if Available.) Units:'meters per second'.
  - `horizontal_accuracy[number]`: Horizontal accuracy, in meters. (Required if Available.) Units:'meters'.
  - `vertical_accuracy[number]`: Vertical accuracy, in meters. (Required if Available.) Units:'meters'.
  - `satellites[integer]`: Number of GPS or GNSS satellites. (Required if Available.)
  - `accelerometer_x[number]`: The x-axis acceleration in G's (gravitational force). (Required if Available.) Units:'g'.
  - `accelerometer_y[number]`: The y-axis acceleration in G's (gravitational force). (Required if Available.) Units:'g'.
  - `accelerometer_z[number]`: The z-axis acceleration in G's (gravitational force). (Required if Available.) Units:'g'.
- `location_type[string]`: If detectable and known, what type of location the device is on or in. One of 'street', 'sidewalk', 'crosswalk', 'garage', 'bike_lane'. (Required if Known.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/location_type](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/location_type)
- `battery_percent[integer]`: Percent battery charge of vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/battery_percent](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/battery_percent)
- `fuel_percent[integer]`: Percent fuel in vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/fuel_percent](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/fuel_percent)
- `tipped_over[boolean]`: If detectable and known, is the device tipped over or not? Default is 'false'. (Required if Known.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/tipped_over](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/tipped_over)
- `gtfs_stop_id[string]`: A unique stop ID to be recorded when a vehicle makes a stop event at a location. Matches GTFS 'stop_id'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/gtfs_stop_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/gtfs_stop_id)
- `incident_ids[array]`: Array of one or more Incident IDs that are connected to this telemetry data point. Points to Incident entities (urn:ngsi-ld:Incident:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/incident_ids](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/incident_ids)
- `location[object]`: Geojson reference to the item. Not an MDS field (Smart Data Models addition): a GeoJSON Point built from lng/lat of the MDS GPS object (mdsLocation), so that NGSI-LD geo-queries work. The MDS object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `device_id`
- `id`
- `journey_id`
- `mdsLocation`
- `provider_id`
- `telemetry_id`
- `timestamp`
- `trip_ids`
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
Telemetry:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Telemetry:<telemetry_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Telemetry
      description: NGSI-LD Entity type. It must be equal to 'Telemetry'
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
      format: uri
      description: A unique device ID in UUID format. Points to Vehicle entities (urn:ngsi-ld:Vehicle:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/device_id
    provider_id:
      type: string
      format: uuid
      description: A UUID for the Provider, unique within MDS. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/provider_id
    data_provider_id:
      type: string
      format: uuid
      description: If different than 'provider_id', a UUID for the data solution provider managing the data feed in this endpoint. See MDS provider list which includes both service operators and data solution providers.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/data_provider_id
    telemetry_id:
      type: string
      format: uuid
      description: ID used for uniquely-identifying a Telemetry entry.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/telemetry_id
    timestamp:
      type: integer
      minimum: 0
      description: Date/time that event occurred. Based on GPS or GNSS clock
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/timestamp
        units: milliseconds since the Unix epoch (MDS Timestamp).
    publication_time:
      type: integer
      minimum: 0
      description: Date/time that telemetry data became available through the telemetry endpoint
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/publication_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
    trip_ids:
      type:
      - array
      - 'null'
      uniqueItems: true
      items:
        type: string
        format: uri
      description: If telemetry occurred during a trip, the ID of the trip(s). If not in a trip, 'null'. Points to Trip entities (urn:ngsi-ld:Trip:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/trip_ids
    journey_id:
      type:
      - string
      - 'null'
      format: uuid
      description: If telemetry occurred during a trip and journeys are used for the mode, the ID of the journey. If not in a trip, 'null'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/journey_id
    stop_id:
      type: string
      format: uri
      description: Stop that the vehicle is currently located at. See Stops. (Required if Applicable.) Points to Stop entities (urn:ngsi-ld:Stop:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/stop_id
    mdsLocation:
      type: object
      properties:
        lat:
          type: number
          description: Latitude of the location.
          minimum: -90
          maximum: 90
        lng:
          type: number
          description: Longitude of the location.
          minimum: -180
          maximum: 180
        altitude:
          type: number
          description: Altitude above mean sea level in meters. (Required if Available.) Units:'meters'.
        heading:
          type: number
          description: Degrees - clockwise starting at 0 degrees at true North. (Required if Available.) Units:'degrees'.
        speed:
          type: number
          description: Estimated speed in meters / sec as reported by the GPS chipset. (Required if Available.) Units:'meters per second'.
        horizontal_accuracy:
          type: number
          description: Horizontal accuracy, in meters. (Required if Available.) Units:'meters'.
        vertical_accuracy:
          type: number
          description: Vertical accuracy, in meters. (Required if Available.) Units:'meters'.
        satellites:
          type: integer
          description: Number of GPS or GNSS satellites. (Required if Available.)
        accelerometer_x:
          type: number
          description: The x-axis acceleration in G's (gravitational force). (Required if Available.) Units:'g'.
        accelerometer_y:
          type: number
          description: The y-axis acceleration in G's (gravitational force). (Required if Available.) Units:'g'.
        accelerometer_z:
          type: number
          description: The z-axis acceleration in G's (gravitational force). (Required if Available.) Units:'g'.
      required:
      - lat
      - lng
      description: Telemetry position data.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/location
    location_type:
      type: string
      enum:
      - street
      - sidewalk
      - crosswalk
      - garage
      - bike_lane
      description: If detectable and known, what type of location the device is on or in. One of 'street', 'sidewalk', 'crosswalk', 'garage', 'bike_lane'. (Required if Known.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/location_type
    battery_percent:
      type: integer
      description: Percent battery charge of vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/battery_percent
    fuel_percent:
      type: integer
      description: Percent fuel in vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/fuel_percent
    tipped_over:
      type: boolean
      description: If detectable and known, is the device tipped over or not? Default is 'false'. (Required if Known.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/tipped_over
    gtfs_stop_id:
      type: string
      description: A unique stop ID to be recorded when a vehicle makes a stop event at a location. Matches GTFS 'stop_id'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/gtfs_stop_id
    incident_ids:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uri
      description: Array of one or more Incident IDs that are connected to this telemetry data point. Points to Incident entities (urn:ngsi-ld:Incident:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#telemetry/incident_ids
    location:
      type: object
      description: 'Geojson reference to the item. Not an MDS field (Smart Data Models addition): a GeoJSON Point built from lng/lat of the MDS GPS object (mdsLocation), so that NGSI-LD geo-queries work. The MDS object is kept unchanged.'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
      required:
      - type
      - coordinates
  type: object
  description: A standard point of MDS vehicle telemetry (GPS/GNSS position and sensor data) during or outside a trip. (MDS 2.1.0, data-types.md section 'Telemetry'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)
  required:
  - id
  - type
  - device_id
  - provider_id
  - telemetry_id
  - timestamp
  - trip_ids
  - journey_id
  - mdsLocation
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Telemetry/schema.json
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

#### Telemetry NGSI-v2 key-values Example

Here is an example of a Telemetry in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Telemetry:05b2aa85-1595-5c2d-8262-8355039f1736",
  "type": "Telemetry",
  "device_id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "telemetry_id": "05b2aa85-1595-5c2d-8262-8355039f1736",
  "timestamp": 1794503310000,
  "publication_time": 1794503321000,
  "trip_ids": [
    "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
  ],
  "journey_id": "231ca42d-a418-5213-ae9d-93f315bfb391",
  "mdsLocation": {
    "lat": 38.2561,
    "lng": -85.7517,
    "altitude": 141.0,
    "heading": 232.0,
    "speed": 5.8,
    "horizontal_accuracy": 3.9,
    "vertical_accuracy": 6.1,
    "satellites": 12,
    "accelerometer_x": 0.02,
    "accelerometer_y": -0.01,
    "accelerometer_z": 0.98
  },
  "location_type": "bike_lane",
  "battery_percent": 69,
  "tipped_over": false,
  "incident_ids": [
    "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446"
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -85.7517,
      38.2561
    ]
  },
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
}
```

</details>

#### Telemetry NGSI-v2 normalized Example

Here is an example of a Telemetry in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Telemetry:05b2aa85-1595-5c2d-8262-8355039f1736",
  "type": "Telemetry",
  "device_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "provider_id": {
    "type": "Text",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "telemetry_id": {
    "type": "Text",
    "value": "05b2aa85-1595-5c2d-8262-8355039f1736"
  },
  "timestamp": {
    "type": "Number",
    "value": 1794503310000
  },
  "publication_time": {
    "type": "Number",
    "value": 1794503321000
  },
  "trip_ids": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
    ]
  },
  "journey_id": {
    "type": "Text",
    "value": "231ca42d-a418-5213-ae9d-93f315bfb391"
  },
  "mdsLocation": {
    "type": "StructuredValue",
    "value": {
      "lat": 38.2561,
      "lng": -85.7517,
      "altitude": 141.0,
      "heading": 232.0,
      "speed": 5.8,
      "horizontal_accuracy": 3.9,
      "vertical_accuracy": 6.1,
      "satellites": 12,
      "accelerometer_x": 0.02,
      "accelerometer_y": -0.01,
      "accelerometer_z": 0.98
    }
  },
  "location_type": {
    "type": "Text",
    "value": "bike_lane"
  },
  "battery_percent": {
    "type": "Number",
    "value": 69
  },
  "tipped_over": {
    "type": "Boolean",
    "value": false
  },
  "incident_ids": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446"
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -85.7517,
        38.2561
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  }
}
```

</details>

#### Telemetry NGSI-LD key-values Example

Here is an example of a Telemetry in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Telemetry:05b2aa85-1595-5c2d-8262-8355039f1736",
  "type": "Telemetry",
  "device_id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "telemetry_id": "05b2aa85-1595-5c2d-8262-8355039f1736",
  "timestamp": 1794503310000,
  "publication_time": 1794503321000,
  "trip_ids": [
    "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
  ],
  "journey_id": "231ca42d-a418-5213-ae9d-93f315bfb391",
  "mdsLocation": {
    "lat": 38.2561,
    "lng": -85.7517,
    "altitude": 141.0,
    "heading": 232.0,
    "speed": 5.8,
    "horizontal_accuracy": 3.9,
    "vertical_accuracy": 6.1,
    "satellites": 12,
    "accelerometer_x": 0.02,
    "accelerometer_y": -0.01,
    "accelerometer_z": 0.98
  },
  "location_type": "bike_lane",
  "battery_percent": 69,
  "tipped_over": false,
  "incident_ids": [
    "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446"
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -85.7517,
      38.2561
    ]
  },
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Telemetry/context.jsonld"
  ]
}
```

</details>

#### Telemetry NGSI-LD normalized Example

Here is an example of a Telemetry in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Telemetry:05b2aa85-1595-5c2d-8262-8355039f1736",
  "type": "Telemetry",
  "device_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "provider_id": {
    "type": "Property",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "telemetry_id": {
    "type": "Property",
    "value": "05b2aa85-1595-5c2d-8262-8355039f1736"
  },
  "timestamp": {
    "type": "Property",
    "value": 1794503310000
  },
  "publication_time": {
    "type": "Property",
    "value": 1794503321000
  },
  "trip_ids": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
    ]
  },
  "journey_id": {
    "type": "Property",
    "value": "231ca42d-a418-5213-ae9d-93f315bfb391"
  },
  "mdsLocation": {
    "type": "Property",
    "value": {
      "lat": 38.2561,
      "lng": -85.7517,
      "altitude": 141.0,
      "heading": 232.0,
      "speed": 5.8,
      "horizontal_accuracy": 3.9,
      "vertical_accuracy": 6.1,
      "satellites": 12,
      "accelerometer_x": 0.02,
      "accelerometer_y": -0.01,
      "accelerometer_z": 0.98
    }
  },
  "location_type": {
    "type": "Property",
    "value": "bike_lane"
  },
  "battery_percent": {
    "type": "Property",
    "value": 69
  },
  "tipped_over": {
    "type": "Property",
    "value": false
  },
  "incident_ids": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446"
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -85.7517,
        38.2561
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Telemetry/context.jsonld"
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
