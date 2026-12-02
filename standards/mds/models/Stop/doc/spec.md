<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Stop
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An MDS stop: a pre-designated physical place where trips start and end (docking station, corral, suggested parking area), with capacity and availability per vehicle type. (MDS 2.1.0, data-types.md section 'Stops'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Stop:&lt;stop_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Stop'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `stop_id[uuid]`: Unique ID for stop. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/stop_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/stop_id)
- `name[string]`: Name of stop. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/name](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/name)
- `last_updated[integer]`: Date/Time that the stop was last updated. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/last_updated](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/last_updated)
- `mdsLocation[object]`: Simple centerpoint location of the Stop. The use of the optional 'geography_id' is recommended to provide more detail. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/location](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/location)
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
- `status[object]`: Object representing the status of the Stop. See Stop Status. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/status](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/status)
  - `is_installed[boolean]`: See GBFS station_status.json.
  - `is_renting[boolean]`: See GBFS station_status.json.
  - `is_returning[boolean]`: See GBFS station_status.json.
- `capacity[object]`: Number of total places per vehicle_type. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/capacity](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/capacity)
- `num_vehicles_available[object]`: How many vehicles are available per vehicle_type at this stop?. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_vehicles_available](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_vehicles_available)
- `num_vehicles_disabled[object]`: How many vehicles are unavailable/reserved per vehicle_type at this stop?. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_vehicles_disabled](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_vehicles_disabled)
- `provider_id[uuid]`: UUID for the Provider managing this stop. Null/undefined if managed by an Agency. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/provider_id)
- `data_provider_id[uuid]`: UUID for the data provider managing the data coming from this stop. Null/undefined if managed by an agency or a provider. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/data_provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/data_provider_id)
- `geography_id[uri]`: Pointer to the Geography that represents the Stop geospatially via Polygon or MultiPolygon. Points to Geography entities (urn:ngsi-ld:Geography:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/geography_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/geography_id)
- `region_id[string]`: ID of the region where station is located, see GBFS Station Information. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/region_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/region_id)
- `short_name[string]`: Abbreviated stop name. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/short_name](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/short_name)
- `address[string]`: Postal address (useful for directions). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/address](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/address)
- `post_code[string]`: Postal code (e.g. '10036'). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/post_code](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/post_code)
- `rental_methods[array]`: List of payment methods accepted at stop, see GBFS Rental Methods. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/rental_methods](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/rental_methods)
- `cross_street[string]`: Cross street of where the station is located. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/cross_street](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/cross_street)
- `num_places_available[object]`: How many places are free to be populated with vehicles at this stop? Required if the program has station based availability requirements or service level agreements pertaining to stations. (Conditionally Required.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_places_available](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_places_available)
- `num_places_disabled[object]`: How many places are disabled and unable to accept vehicles at this stop? Required if the program has station based availability requirements or service level agreements pertaining to stations. (Conditionally Required.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_places_disabled](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_places_disabled)
- `parent_stop[uri]`: Describe a basic hierarchy of stops (e.g.a stop inside of a greater stop) Points to Stop entities (urn:ngsi-ld:Stop:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/parent_stop](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/parent_stop)
- `devices[array]`: List of device_ids for vehicles which are currently at this stop. Required if the program has station based availability requirements or service level agreements pertaining to stations. (Conditionally Required.) Points to Vehicle entities (urn:ngsi-ld:Vehicle:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/devices](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/devices)
- `image_url[uri]`: Link to an image, photo, or diagram of the stop. Could be used by providers to help riders find or use the stop. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/image_url](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/image_url)
- `external_references[array]`: One or more references impacting or related to this Stop. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/external_references](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/external_references)
- `location[object]`: Geojson reference to the item. Not an MDS field (Smart Data Models addition): a GeoJSON Point built from lng/lat of the MDS GPS object (mdsLocation), so that NGSI-LD geo-queries work. The MDS object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `capacity`
- `id`
- `last_updated`
- `mdsLocation`
- `name`
- `num_vehicles_available`
- `num_vehicles_disabled`
- `status`
- `stop_id`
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
Stop:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Stop:<stop_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Stop
      description: NGSI-LD Entity type. It must be equal to 'Stop'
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
    stop_id:
      type: string
      format: uuid
      description: Unique ID for stop.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/stop_id
    name:
      type: string
      description: Name of stop.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/name
    last_updated:
      type: integer
      minimum: 0
      description: Date/Time that the stop was last updated
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/last_updated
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
      description: Simple centerpoint location of the Stop. The use of the optional 'geography_id' is recommended to provide more detail.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/location
    status:
      type: object
      properties:
        is_installed:
          type: boolean
          description: See GBFS station_status.json.
        is_renting:
          type: boolean
          description: See GBFS station_status.json.
        is_returning:
          type: boolean
          description: See GBFS station_status.json.
      required:
      - is_installed
      - is_renting
      - is_returning
      description: Object representing the status of the Stop. See Stop Status.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/status
    capacity:
      type: object
      propertyNames:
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
      additionalProperties:
        type: integer
        minimum: 0
      description: Number of total places per vehicle_type.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/capacity
    num_vehicles_available:
      type: object
      propertyNames:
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
      additionalProperties:
        type: integer
        minimum: 0
      description: How many vehicles are available per vehicle_type at this stop?
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_vehicles_available
    num_vehicles_disabled:
      type: object
      propertyNames:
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
      additionalProperties:
        type: integer
        minimum: 0
      description: How many vehicles are unavailable/reserved per vehicle_type at this stop?
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_vehicles_disabled
    provider_id:
      type: string
      format: uuid
      description: UUID for the Provider managing this stop. Null/undefined if managed by an Agency. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/provider_id
    data_provider_id:
      type: string
      format: uuid
      description: UUID for the data provider managing the data coming from this stop. Null/undefined if managed by an agency or a provider. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/data_provider_id
    geography_id:
      type: string
      format: uri
      description: Pointer to the Geography that represents the Stop geospatially via Polygon or MultiPolygon. Points to Geography entities (urn:ngsi-ld:Geography:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/geography_id
    region_id:
      type: string
      description: ID of the region where station is located, see GBFS Station Information.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/region_id
    short_name:
      type: string
      description: Abbreviated stop name.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/short_name
    address:
      type: string
      description: Postal address (useful for directions)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/address
    post_code:
      type: string
      description: Postal code (e.g. '10036')
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/post_code
    rental_methods:
      type: array
      uniqueItems: true
      items:
        type: string
      description: List of payment methods accepted at stop, see GBFS Rental Methods.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/rental_methods
    cross_street:
      type: string
      description: Cross street of where the station is located.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/cross_street
    num_places_available:
      type: object
      propertyNames:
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
      additionalProperties:
        type: integer
        minimum: 0
      description: How many places are free to be populated with vehicles at this stop? Required if the program has station based availability requirements or service level agreements pertaining to stations. (Conditionally Required.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_places_available
    num_places_disabled:
      type: object
      propertyNames:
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
      additionalProperties:
        type: integer
        minimum: 0
      description: How many places are disabled and unable to accept vehicles at this stop? Required if the program has station based availability requirements or service level agreements pertaining to stations. (Conditionally Required.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/num_places_disabled
    parent_stop:
      type: string
      format: uri
      description: Describe a basic hierarchy of stops (e.g.a stop inside of a greater stop) Points to Stop entities (urn:ngsi-ld:Stop:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/parent_stop
    devices:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uri
      description: List of device_ids for vehicles which are currently at this stop. Required if the program has station based availability requirements or service level agreements pertaining to stations. (Conditionally Required.) Points to Vehicle entities (urn:ngsi-ld:Vehicle:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/devices
    image_url:
      type: string
      format: uri
      description: Link to an image, photo, or diagram of the stop. Could be used by providers to help riders find or use the stop.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/image_url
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
      description: One or more references impacting or related to this Stop.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#stops/external_references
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
  description: 'An MDS stop: a pre-designated physical place where trips start and end (docking station, corral, suggested parking area), with capacity and availability per vehicle type. (MDS 2.1.0, data-types.md section ''Stops''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - stop_id
  - name
  - last_updated
  - mdsLocation
  - status
  - capacity
  - num_vehicles_available
  - num_vehicles_disabled
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Stop/schema.json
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

#### Stop NGSI-v2 key-values Example

Here is an example of a Stop in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69",
  "type": "Stop",
  "stop_id": "6a12c7b1-4109-57cd-8803-243c7537ec69",
  "name": "Main St & 4th St corral",
  "last_updated": 1794503640000,
  "mdsLocation": {
    "lat": 38.2526,
    "lng": -85.7585
  },
  "status": {
    "is_installed": true,
    "is_renting": true,
    "is_returning": true
  },
  "capacity": {
    "scooter_standing": 12,
    "bicycle": 6
  },
  "num_vehicles_available": {
    "scooter_standing": 5,
    "bicycle": 2
  },
  "num_vehicles_disabled": {
    "scooter_standing": 1,
    "bicycle": 0
  },
  "geography_id": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "short_name": "Main-4th",
  "num_places_available": {
    "scooter_standing": 6,
    "bicycle": 4
  },
  "num_places_disabled": {
    "scooter_standing": 0,
    "bicycle": 0
  },
  "devices": [
    "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  ],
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

#### Stop NGSI-v2 normalized Example

Here is an example of a Stop in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69",
  "type": "Stop",
  "stop_id": {
    "type": "Text",
    "value": "6a12c7b1-4109-57cd-8803-243c7537ec69"
  },
  "name": {
    "type": "Text",
    "value": "Main St & 4th St corral"
  },
  "last_updated": {
    "type": "Number",
    "value": 1794503640000
  },
  "mdsLocation": {
    "type": "StructuredValue",
    "value": {
      "lat": 38.2526,
      "lng": -85.7585
    }
  },
  "status": {
    "type": "StructuredValue",
    "value": {
      "is_installed": true,
      "is_renting": true,
      "is_returning": true
    }
  },
  "capacity": {
    "type": "StructuredValue",
    "value": {
      "scooter_standing": 12,
      "bicycle": 6
    }
  },
  "num_vehicles_available": {
    "type": "StructuredValue",
    "value": {
      "scooter_standing": 5,
      "bicycle": 2
    }
  },
  "num_vehicles_disabled": {
    "type": "StructuredValue",
    "value": {
      "scooter_standing": 1,
      "bicycle": 0
    }
  },
  "geography_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208"
  },
  "short_name": {
    "type": "Text",
    "value": "Main-4th"
  },
  "num_places_available": {
    "type": "StructuredValue",
    "value": {
      "scooter_standing": 6,
      "bicycle": 4
    }
  },
  "num_places_disabled": {
    "type": "StructuredValue",
    "value": {
      "scooter_standing": 0,
      "bicycle": 0
    }
  },
  "devices": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
    ]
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

#### Stop NGSI-LD key-values Example

Here is an example of a Stop in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69",
  "type": "Stop",
  "stop_id": "6a12c7b1-4109-57cd-8803-243c7537ec69",
  "name": "Main St & 4th St corral",
  "last_updated": 1794503640000,
  "mdsLocation": {
    "lat": 38.2526,
    "lng": -85.7585
  },
  "status": {
    "is_installed": true,
    "is_renting": true,
    "is_returning": true
  },
  "capacity": {
    "scooter_standing": 12,
    "bicycle": 6
  },
  "num_vehicles_available": {
    "scooter_standing": 5,
    "bicycle": 2
  },
  "num_vehicles_disabled": {
    "scooter_standing": 1,
    "bicycle": 0
  },
  "geography_id": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208",
  "short_name": "Main-4th",
  "num_places_available": {
    "scooter_standing": 6,
    "bicycle": 4
  },
  "num_places_disabled": {
    "scooter_standing": 0,
    "bicycle": 0
  },
  "devices": [
    "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -85.7585,
      38.2526
    ]
  },
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Stop/context.jsonld"
  ]
}
```

</details>

#### Stop NGSI-LD normalized Example

Here is an example of a Stop in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Stop:6a12c7b1-4109-57cd-8803-243c7537ec69",
  "type": "Stop",
  "stop_id": {
    "type": "Property",
    "value": "6a12c7b1-4109-57cd-8803-243c7537ec69"
  },
  "name": {
    "type": "Property",
    "value": "Main St & 4th St corral"
  },
  "last_updated": {
    "type": "Property",
    "value": 1794503640000
  },
  "mdsLocation": {
    "type": "Property",
    "value": {
      "lat": 38.2526,
      "lng": -85.7585
    }
  },
  "status": {
    "type": "Property",
    "value": {
      "is_installed": true,
      "is_renting": true,
      "is_returning": true
    }
  },
  "capacity": {
    "type": "Property",
    "value": {
      "scooter_standing": 12,
      "bicycle": 6
    }
  },
  "num_vehicles_available": {
    "type": "Property",
    "value": {
      "scooter_standing": 5,
      "bicycle": 2
    }
  },
  "num_vehicles_disabled": {
    "type": "Property",
    "value": {
      "scooter_standing": 1,
      "bicycle": 0
    }
  },
  "geography_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Geography:e00535dd-d8ff-4b1b-920d-34e7404d0208"
  },
  "short_name": {
    "type": "Property",
    "value": "Main-4th"
  },
  "num_places_available": {
    "type": "Property",
    "value": {
      "scooter_standing": 6,
      "bicycle": 4
    }
  },
  "num_places_disabled": {
    "type": "Property",
    "value": {
      "scooter_standing": 0,
      "bicycle": 0
    }
  },
  "devices": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
    ]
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
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Stop/context.jsonld"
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
