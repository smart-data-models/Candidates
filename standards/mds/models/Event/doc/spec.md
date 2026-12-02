<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Event
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An MDS vehicle event: a change of vehicle state (vehicle_state) caused by one or more event types, with the position where it happened. (MDS 2.1.0, data-types.md section 'Events'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Event:&lt;event_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Event'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `device_id[uri]`: A unique device ID in UUID format. Points to Vehicle entities (urn:ngsi-ld:Vehicle:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/device_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/device_id)
- `provider_id[uuid]`: A UUID for the Provider, unique within MDS. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/provider_id)
- `data_provider_id[uuid]`: If different than 'provider_id', a UUID for the data solution provider managing the data feed in this endpoint. See MDS provider list which includes both service operators and data solution providers. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/data_provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/data_provider_id)
- `event_id[uuid]`: A unique event ID. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_id)
- `vehicle_state[string]`: See vehicle state table. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/vehicle_state](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/vehicle_state)
- `event_types[array]`: Vehicle event types for state change, with allowable values determined by 'vehicle_state'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_types](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_types)
- `timestamp[integer]`: Date/time that event occurred at. See Event Times. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/timestamp](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/timestamp)
- `publication_time[integer]`: Date/time that event became available through the status changes endpoint. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/publication_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/publication_time)
- `mdsLocation[object]`: See also Telemetry. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/location](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/location)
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
- `software_version[string]`: Software version the main device is running on. Can be provided only when there is an update. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/software_version](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/software_version)
- `description[string]`: Description of the reason for the event, e.g. the type and reason for maintenance performed, note a software version upgrade, reason for system suspension, comms lost details, provider pickup reason, inspection details, etc. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/description](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/description)
- `event_geographies[array]`: Array of Geography UUIDs consisting of every Geography that contains the location of the status change. See Geography Driven Events. Required if 'location' and 'statistical_area_ids' are not present. Points to Geography entities (urn:ngsi-ld:Geography:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_geographies](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_geographies)
- `statistical_areas[array]`: Array of statistical area identifier(s) where the event occurred. e.g. US census area IDs (tract, block group, block, etc), Canadian dissemination blocks or areas, UK output areas, etc, or any other pre-defined standard district, area, sector, neighborhood, etc. Details of the type and meaning of these identifiers are communicated between the public agency and operator outside of MDS. Note that instead of these pre-defined areas, custom geographic areas can be defined using 'event_geographies'. Required if 'location' and 'event_geographies' are not present. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/statistical_areas](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/statistical_areas)
- `battery_percent[integer]`: Percent battery charge of vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/battery_percent](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/battery_percent)
- `fuel_percent[integer]`: Percent fuel in vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/fuel_percent](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/fuel_percent)
- `trip_ids[array]`: Trip UUIDs (foreign key to /trips endpoint), required if 'event_types' contains 'trip_start', 'trip_end', 'trip_cancel', 'trip_enter_jurisdiction', or 'trip_leave_jurisdiction'. (Required if Applicable.) Points to Trip entities (urn:ngsi-ld:Trip:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/trip_ids](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/trip_ids)
- `stop_id[uri]`: Stop that the vehicle is currently located at. See Stops. (Required if Applicable.) Points to Stop entities (urn:ngsi-ld:Stop:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/stop_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/stop_id)
- `associated_ticket[string]`: Identifier for an associated ticket inside an Agency-maintained 311 or CRM system. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/associated_ticket](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/associated_ticket)
- `gtfs_stop_id[string]`: A unique stop ID to be recorded when a vehicle makes a stop event at a location. Matches GTFS 'stop_id'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/gtfs_stop_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/gtfs_stop_id)
- `external_references[array]`: One or more references impacting or related to this Event. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/external_references](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/external_references)
- `location[object]`: Geojson reference to the item. Not an MDS field (Smart Data Models addition): a GeoJSON Point built from lng/lat of the MDS GPS object (mdsLocation), so that NGSI-LD geo-queries work. The MDS object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `device_id`
- `event_id`
- `event_types`
- `id`
- `mdsLocation`
- `provider_id`
- `timestamp`
- `type`
- `vehicle_state`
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
Event:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Event:<event_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Event
      description: NGSI-LD Entity type. It must be equal to 'Event'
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
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/device_id
    provider_id:
      type: string
      format: uuid
      description: A UUID for the Provider, unique within MDS. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/provider_id
    data_provider_id:
      type: string
      format: uuid
      description: If different than 'provider_id', a UUID for the data solution provider managing the data feed in this endpoint. See MDS provider list which includes both service operators and data solution providers.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/data_provider_id
    event_id:
      type: string
      format: uuid
      description: A unique event ID.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_id
    vehicle_state:
      type: string
      enum:
      - removed
      - available
      - non_operational
      - reserved
      - on_trip
      - stopped
      - non_contactable
      - missing
      - elsewhere
      description: See vehicle state table.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/vehicle_state
    event_types:
      type: array
      minItems: 1
      items:
        type: string
        enum:
        - agency_drop_off
        - agency_pick_up
        - battery_charged
        - battery_low
        - changed_geographies
        - charging_end
        - charging_start
        - comms_lost
        - comms_restored
        - compliance_pick_up
        - customer_cancellation
        - decommissioned
        - driver_cancellation
        - fueling_end
        - fueling_start
        - located
        - maintenance
        - maintenance_end
        - maintenance_pick_up
        - not_located
        - off_hours
        - on_hours
        - order_drop_off
        - order_pick_up
        - passenger_cancellation
        - provider_cancellation
        - provider_drop_off
        - rebalance_pick_up
        - recommission
        - remote_end
        - remote_start
        - reservation_cancel
        - reservation_start
        - reservation_stop
        - service_end
        - service_start
        - system_resume
        - system_suspend
        - trip_cancel
        - trip_end
        - trip_enter_jurisdiction
        - trip_leave_jurisdiction
        - trip_pause
        - trip_resume
        - trip_start
        - trip_stop
        - unspecified
      description: Vehicle event types for state change, with allowable values determined by 'vehicle_state'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_types
    timestamp:
      type: integer
      minimum: 0
      description: Date/time that event occurred at. See Event Times
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/timestamp
        units: milliseconds since the Unix epoch (MDS Timestamp).
    publication_time:
      type: integer
      minimum: 0
      description: Date/time that event became available through the status changes endpoint
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/publication_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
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
      description: See also Telemetry.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/location
    software_version:
      type: string
      description: Software version the main device is running on. Can be provided only when there is an update.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/software_version
    description:
      type: string
      description: Description of the reason for the event, e.g. the type and reason for maintenance performed, note a software version upgrade, reason for system suspension, comms lost details, provider pickup reason, inspection details, etc.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/description
    event_geographies:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uri
      description: Array of Geography UUIDs consisting of every Geography that contains the location of the status change. See Geography Driven Events. Required if 'location' and 'statistical_area_ids' are not present. Points to Geography entities (urn:ngsi-ld:Geography:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/event_geographies
    statistical_areas:
      type: array
      items:
        type: string
      description: Array of statistical area identifier(s) where the event occurred. e.g. US census area IDs (tract, block group, block, etc), Canadian dissemination blocks or areas, UK output areas, etc, or any other pre-defined standard district, area, sector, neighborhood, etc. Details of the type and meaning of these identifiers are communicated between the public agency and operator outside of MDS. Note that instead of these pre-defined areas, custom geographic areas can be defined using 'event_geographies'. Required if 'location' and 'event_geographies' are not present.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/statistical_areas
    battery_percent:
      type: integer
      description: Percent battery charge of vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/battery_percent
    fuel_percent:
      type: integer
      description: Percent fuel in vehicle, expressed between 0 and 100. (Required if Applicable.) Units:'percent'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/fuel_percent
    trip_ids:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uri
      description: Trip UUIDs (foreign key to /trips endpoint), required if 'event_types' contains 'trip_start', 'trip_end', 'trip_cancel', 'trip_enter_jurisdiction', or 'trip_leave_jurisdiction'. (Required if Applicable.) Points to Trip entities (urn:ngsi-ld:Trip:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/trip_ids
    stop_id:
      type: string
      format: uri
      description: Stop that the vehicle is currently located at. See Stops. (Required if Applicable.) Points to Stop entities (urn:ngsi-ld:Stop:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/stop_id
    associated_ticket:
      type: string
      description: Identifier for an associated ticket inside an Agency-maintained 311 or CRM system.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/associated_ticket
    gtfs_stop_id:
      type: string
      description: A unique stop ID to be recorded when a vehicle makes a stop event at a location. Matches GTFS 'stop_id'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/gtfs_stop_id
    external_references:
      type: array
      items:
        type: object
        properties:
          reference_url:
            type: string
            format: uri
            description: A web-accessible identifier URL for the source of the publicly or privately accessible data feed, document, website, etc. This MUST be a full HTTPS URL pointing to a location which contains more information impacting or explaining the location, event, or policy, etc.
          name:
            type: string
            description: Name of the data source for reference. E.g. WZDx, CWZ, CDS, GBFS, GTFS, MDS.
          public:
            type: boolean
            description: Is this data source able to be viewed with out any sort of authentication? If 'true', the 'reference_url' is public. If 'false', the 'reference_url' requires some sort of authentication, authorization, or API key to access. This is an informational field to set access expectations for the data source user, and does not provide any credentials directly unless explicitly contained in the 'reference_url'.
          identifier_name:
            type: string
            description: The name of the data field identifier or object that is referenced by the unique 'ids'. E.g. id, report_id, trip_id, vehicle_id, RoadEventFeature, etc, if relevant and available in 'reference_url'.
          ids:
            type: array
            items:
              type: string
            description: An array of one or more ids from the data sources that impacts the use of or relationship to part of MDS, e.g. Trips, Events, Stops, etc. The ids and their details are be found in the referenced 'reference_url'.
        required:
        - reference_url
      description: One or more references impacting or related to this Event.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#events/external_references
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
  description: 'An MDS vehicle event: a change of vehicle state (vehicle_state) caused by one or more event types, with the position where it happened. (MDS 2.1.0, data-types.md section ''Events''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - device_id
  - provider_id
  - event_id
  - vehicle_state
  - event_types
  - timestamp
  - mdsLocation
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Event/schema.json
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

#### Event NGSI-v2 key-values Example

Here is an example of a Event in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:c9c30efd-56f2-5059-80c9-fa4cb402d46a",
  "type": "Event",
  "device_id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "event_id": "c9c30efd-56f2-5059-80c9-fa4cb402d46a",
  "vehicle_state": "available",
  "event_types": [
    "trip_end"
  ],
  "timestamp": 1794503620000,
  "publication_time": 1794503638000,
  "mdsLocation": {
    "lat": 38.2526,
    "lng": -85.7585,
    "altitude": 143.6,
    "heading": 210.0,
    "speed": 0.0,
    "horizontal_accuracy": 5.0,
    "satellites": 10
  },
  "event_geographies": [
    "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208"
  ],
  "battery_percent": 64,
  "trip_ids": [
    "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
  ],
  "stop_id": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69",
  "location": {
    "type": "Point",
    "coordinates": [
      -85.7585,
      38.2526
    ]
  },
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
}
```

</details>

#### Event NGSI-v2 normalized Example

Here is an example of a Event in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:c9c30efd-56f2-5059-80c9-fa4cb402d46a",
  "type": "Event",
  "device_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "provider_id": {
    "type": "Text",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "event_id": {
    "type": "Text",
    "value": "c9c30efd-56f2-5059-80c9-fa4cb402d46a"
  },
  "vehicle_state": {
    "type": "Text",
    "value": "available"
  },
  "event_types": {
    "type": "StructuredValue",
    "value": [
      "trip_end"
    ]
  },
  "timestamp": {
    "type": "Number",
    "value": 1794503620000
  },
  "publication_time": {
    "type": "Number",
    "value": 1794503638000
  },
  "mdsLocation": {
    "type": "StructuredValue",
    "value": {
      "lat": 38.2526,
      "lng": -85.7585,
      "altitude": 143.6,
      "heading": 210.0,
      "speed": 0.0,
      "horizontal_accuracy": 5.0,
      "satellites": 10
    }
  },
  "event_geographies": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208"
    ]
  },
  "battery_percent": {
    "type": "Number",
    "value": 64
  },
  "trip_ids": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
    ]
  },
  "stop_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -85.7585,
        38.2526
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

#### Event NGSI-LD key-values Example

Here is an example of a Event in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:c9c30efd-56f2-5059-80c9-fa4cb402d46a",
  "type": "Event",
  "device_id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "event_id": "c9c30efd-56f2-5059-80c9-fa4cb402d46a",
  "vehicle_state": "available",
  "event_types": [
    "trip_end"
  ],
  "timestamp": 1794503620000,
  "publication_time": 1794503638000,
  "mdsLocation": {
    "lat": 38.2526,
    "lng": -85.7585,
    "altitude": 143.6,
    "heading": 210.0,
    "speed": 0.0,
    "horizontal_accuracy": 5.0,
    "satellites": 10
  },
  "event_geographies": [
    "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208"
  ],
  "battery_percent": 64,
  "trip_ids": [
    "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
  ],
  "stop_id": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69",
  "location": {
    "type": "Point",
    "coordinates": [
      -85.7585,
      38.2526
    ]
  },
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Event/context.jsonld"
  ]
}
```

</details>

#### Event NGSI-LD normalized Example

Here is an example of a Event in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Event:c9c30efd-56f2-5059-80c9-fa4cb402d46a",
  "type": "Event",
  "device_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "provider_id": {
    "type": "Property",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "event_id": {
    "type": "Property",
    "value": "c9c30efd-56f2-5059-80c9-fa4cb402d46a"
  },
  "vehicle_state": {
    "type": "Property",
    "value": "available"
  },
  "event_types": {
    "type": "Property",
    "value": [
      "trip_end"
    ]
  },
  "timestamp": {
    "type": "Property",
    "value": 1794503620000
  },
  "publication_time": {
    "type": "Property",
    "value": 1794503638000
  },
  "mdsLocation": {
    "type": "Property",
    "value": {
      "lat": 38.2526,
      "lng": -85.7585,
      "altitude": 143.6,
      "heading": 210.0,
      "speed": 0.0,
      "horizontal_accuracy": 5.0,
      "satellites": 10
    }
  },
  "event_geographies": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208"
    ]
  },
  "battery_percent": {
    "type": "Property",
    "value": 64
  },
  "trip_ids": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4"
    ]
  },
  "stop_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -85.7585,
        38.2526
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Event/context.jsonld"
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
