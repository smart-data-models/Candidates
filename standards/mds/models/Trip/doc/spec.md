<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Trip
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An MDS trip: a journey taken by a mobility-as-a-service customer (or an operator movement) with a start and end point, duration, distance and cost. (MDS 2.1.0, data-types.md section 'Trips'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Trip:&lt;trip_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Trip'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `provider_id[uuid]`: A UUID for the Provider, unique within MDS. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/provider_id)
- `data_provider_id[uuid]`: If different than 'provider_id', a UUID for the data solution provider managing this data endpoint. See MDS provider list which includes both service operators and data solution providers. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/data_provider_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/data_provider_id)
- `device_id[uri]`: A unique device ID in UUID format. Cross reference with '/vehicles' for more device details. Points to Vehicle entities (urn:ngsi-ld:Vehicle:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/device_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/device_id)
- `journey_id[uuid]`: A unique journey ID for associating collections of trips for its mode. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/journey_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/journey_id)
- `journey_attributes[object]`: Mode Specific. Journey attributes given as unordered key-value pairs. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/journey_attributes](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/journey_attributes)
- `trip_id[uuid]`: A unique ID for each trip. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_id)
- `trip_type[string]`: Mode Specific. The trip type describing the purpose of a trip segment. _Note: if not provided, only send trips of the default 'trip_type', as marked for each mode._. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_type](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_type)
- `trip_attributes[object]`: Mode Specific. Trip attributes given as unordered key-value pairs. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_attributes](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_attributes)
- `fare_attributes[object]`: Mode Specific. Fare attributes given as unordered key-value pairs. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/fare_attributes](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/fare_attributes)
- `start_time[integer]`: Start of the passenger/driver trip. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/start_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/start_time)
- `end_time[integer]`: End of the passenger/driver trip. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/end_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/end_time)
- `start_location[object]`: Location of the start of the trip. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/start_location](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/start_location)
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
- `end_location[object]`: Location of the end of the trip. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/end_location](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/end_location)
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
- `duration[integer]`: Time, in Seconds. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/duration](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/duration)
- `distance[integer]`: Trip Distance, in Meters. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/distance](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/distance)
- `publication_time[integer]`: Date/time that trip became available through the trips endpoint. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/publication_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/publication_time)
- `accessibility_attributes[array]`: Mode Specific. Accessibility attributes given as an array of enumerated values. List of any accessibility attributes used during the trip. (Required if Available.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/accessibility_attributes](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/accessibility_attributes)
- `parking_verification_url[uri]`: A URL to a photo (or other evidence) of proper vehicle parking at the end of a trip, provided by customer or operator. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/parking_verification_url](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/parking_verification_url)
- `parking_category[string]`: The type of parking location detected or provided and the end of a trip. One of 'corral', 'curb', 'rack', 'space', 'dock', 'other_valid', 'invalid'. Note that 'other_valid' covers any other allowed parking location beyond what is enumerated, and 'invalid' is any improper parking based on agency parking rules. Use 'external_references' to specify more details, like a link to CDS Curb Zones. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/parking_category](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/parking_category)
- `standard_cost[integer]`: The cost, in the currency defined in 'currency', to perform that trip in the standard operation of the System (see Costs & Currencies). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/standard_cost](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/standard_cost)
- `actual_cost[integer]`: The actual cost, in the currency defined in 'currency', paid by the customer of the *mobility as a service* provider (see Costs & Currencies). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/actual_cost](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/actual_cost)
- `currency[string]`: An ISO 4217 Alphabetic Currency Code representing the currency of the payee (see Costs & Currencies) (Optional, USD cents is implied if null..). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/currency](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/currency)
- `gtfs_trip_id[string]`: A unique trip ID for the associated scheduled GTFS route-trip. Matches GTFS 'trip_id' in the trips.txt and other files. (Required if Applicable.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/gtfs_trip_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/gtfs_trip_id)
- `gtfs_api_url[uri]`: Full URL to the location where the associated GTFS dataset zip files are located. (Required if Applicable.). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/gtfs_api_url](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/gtfs_api_url)
- `external_references[array]`: One or more references impacting or related to this Trip. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/external_references](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/external_references)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `device_id`
- `distance`
- `duration`
- `end_location`
- `end_time`
- `id`
- `provider_id`
- `start_location`
- `start_time`
- `trip_id`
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
Trip:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Trip:<trip_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Trip
      description: NGSI-LD Entity type. It must be equal to 'Trip'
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
    provider_id:
      type: string
      format: uuid
      description: A UUID for the Provider, unique within MDS. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/provider_id
    data_provider_id:
      type: string
      format: uuid
      description: If different than 'provider_id', a UUID for the data solution provider managing this data endpoint. See MDS provider list which includes both service operators and data solution providers.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/data_provider_id
    device_id:
      type: string
      format: uri
      description: A unique device ID in UUID format. Cross reference with '/vehicles' for more device details. Points to Vehicle entities (urn:ngsi-ld:Vehicle:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/device_id
    journey_id:
      type: string
      format: uuid
      description: A unique journey ID for associating collections of trips for its mode.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/journey_id
    journey_attributes:
      type: object
      description: Mode Specific. Journey attributes given as unordered key-value pairs.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/journey_attributes
    trip_id:
      type: string
      format: uuid
      description: A unique ID for each trip.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_id
    trip_type:
      type: string
      enum:
      - rider
      - rebalance
      - maintenance
      - private
      - shared
      - reservation
      - mapping
      - empty
      - delivery
      - return
      - advertising
      - roaming
      - testing
      description: 'Mode Specific. The trip type describing the purpose of a trip segment. _Note: if not provided, only send trips of the default ''trip_type'', as marked for each mode._.'
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_type
    trip_attributes:
      type: object
      description: Mode Specific. Trip attributes given as unordered key-value pairs.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/trip_attributes
    fare_attributes:
      type: object
      description: Mode Specific. Fare attributes given as unordered key-value pairs.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/fare_attributes
    start_time:
      type: integer
      minimum: 0
      description: Start of the passenger/driver trip
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/start_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
    end_time:
      type: integer
      minimum: 0
      description: End of the passenger/driver trip
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/end_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
    start_location:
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
      description: Location of the start of the trip.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/start_location
    end_location:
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
      description: Location of the end of the trip.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/end_location
    duration:
      type: integer
      description: Time, in Seconds
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/duration
        units: seconds.
    distance:
      type: integer
      description: Trip Distance, in Meters
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/distance
        units: meters.
    publication_time:
      type: integer
      minimum: 0
      description: Date/time that trip became available through the trips endpoint
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/publication_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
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
      description: Mode Specific. Accessibility attributes given as an array of enumerated values. List of any accessibility attributes used during the trip. (Required if Available.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/accessibility_attributes
    parking_verification_url:
      type: string
      format: uri
      description: A URL to a photo (or other evidence) of proper vehicle parking at the end of a trip, provided by customer or operator.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/parking_verification_url
    parking_category:
      type: string
      enum:
      - corral
      - curb
      - rack
      - space
      - dock
      - other_valid
      - invalid
      description: The type of parking location detected or provided and the end of a trip. One of 'corral', 'curb', 'rack', 'space', 'dock', 'other_valid', 'invalid'. Note that 'other_valid' covers any other allowed parking location beyond what is enumerated, and 'invalid' is any improper parking based on agency parking rules. Use 'external_references' to specify more details, like a link to CDS Curb Zones.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/parking_category
    standard_cost:
      type: integer
      description: The cost, in the currency defined in 'currency', to perform that trip in the standard operation of the System (see Costs & Currencies)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/standard_cost
    actual_cost:
      type: integer
      description: The actual cost, in the currency defined in 'currency', paid by the customer of the *mobility as a service* provider (see Costs & Currencies)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/actual_cost
    currency:
      type: string
      pattern: ^[A-Z]{3}$
      description: An ISO 4217 Alphabetic Currency Code representing the currency of the payee (see Costs & Currencies) (Optional, USD cents is implied if null..)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/currency
    gtfs_trip_id:
      type: string
      description: A unique trip ID for the associated scheduled GTFS route-trip. Matches GTFS 'trip_id' in the trips.txt and other files. (Required if Applicable.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/gtfs_trip_id
    gtfs_api_url:
      type: string
      format: uri
      description: Full URL to the location where the associated GTFS dataset zip files are located. (Required if Applicable.)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/gtfs_api_url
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
      description: One or more references impacting or related to this Trip.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#trips/external_references
  type: object
  description: 'An MDS trip: a journey taken by a mobility-as-a-service customer (or an operator movement) with a start and end point, duration, distance and cost. (MDS 2.1.0, data-types.md section ''Trips''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - provider_id
  - device_id
  - trip_id
  - start_time
  - end_time
  - start_location
  - end_location
  - duration
  - distance
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Trip/schema.json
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

#### Trip NGSI-v2 key-values Example

Here is an example of a Trip in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4",
  "type": "Trip",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "device_id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "journey_id": "231ca42d-a418-5213-ae9d-93f315bfb391",
  "trip_id": "3d2178aa-4aaf-5124-b419-da333aece4c4",
  "trip_type": "rider",
  "start_time": 1794503112000,
  "end_time": 1794503620000,
  "start_location": {
    "lat": 38.2593,
    "lng": -85.7468,
    "altitude": 140.2,
    "heading": 245.0,
    "speed": 0.0,
    "horizontal_accuracy": 4.5,
    "satellites": 11
  },
  "end_location": {
    "lat": 38.2526,
    "lng": -85.7585,
    "altitude": 143.6,
    "heading": 210.0,
    "speed": 0.0,
    "horizontal_accuracy": 5.0,
    "satellites": 10
  },
  "duration": 508,
  "distance": 1460,
  "publication_time": 1794503702000,
  "parking_category": "corral",
  "standard_cost": 375,
  "actual_cost": 375,
  "currency": "USD",
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
}
```

</details>

#### Trip NGSI-v2 normalized Example

Here is an example of a Trip in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4",
  "type": "Trip",
  "provider_id": {
    "type": "Text",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "device_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "journey_id": {
    "type": "Text",
    "value": "231ca42d-a418-5213-ae9d-93f315bfb391"
  },
  "trip_id": {
    "type": "Text",
    "value": "3d2178aa-4aaf-5124-b419-da333aece4c4"
  },
  "trip_type": {
    "type": "Text",
    "value": "rider"
  },
  "start_time": {
    "type": "Number",
    "value": 1794503112000
  },
  "end_time": {
    "type": "Number",
    "value": 1794503620000
  },
  "start_location": {
    "type": "StructuredValue",
    "value": {
      "lat": 38.2593,
      "lng": -85.7468,
      "altitude": 140.2,
      "heading": 245.0,
      "speed": 0.0,
      "horizontal_accuracy": 4.5,
      "satellites": 11
    }
  },
  "end_location": {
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
  "duration": {
    "type": "Number",
    "value": 508
  },
  "distance": {
    "type": "Number",
    "value": 1460
  },
  "publication_time": {
    "type": "Number",
    "value": 1794503702000
  },
  "parking_category": {
    "type": "Text",
    "value": "corral"
  },
  "standard_cost": {
    "type": "Number",
    "value": 375
  },
  "actual_cost": {
    "type": "Number",
    "value": 375
  },
  "currency": {
    "type": "Text",
    "value": "USD"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  }
}
```

</details>

#### Trip NGSI-LD key-values Example

Here is an example of a Trip in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4",
  "type": "Trip",
  "provider_id": "963aab9a-0e40-5e5e-a26c-e93af811d266",
  "device_id": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb",
  "journey_id": "231ca42d-a418-5213-ae9d-93f315bfb391",
  "trip_id": "3d2178aa-4aaf-5124-b419-da333aece4c4",
  "trip_type": "rider",
  "start_time": 1794503112000,
  "end_time": 1794503620000,
  "start_location": {
    "lat": 38.2593,
    "lng": -85.7468,
    "altitude": 140.2,
    "heading": 245.0,
    "speed": 0.0,
    "horizontal_accuracy": 4.5,
    "satellites": 11
  },
  "end_location": {
    "lat": 38.2526,
    "lng": -85.7585,
    "altitude": 143.6,
    "heading": 210.0,
    "speed": 0.0,
    "horizontal_accuracy": 5.0,
    "satellites": 10
  },
  "duration": 508,
  "distance": 1460,
  "publication_time": 1794503702000,
  "parking_category": "corral",
  "standard_cost": 375,
  "actual_cost": 375,
  "currency": "USD",
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Trip/context.jsonld"
  ]
}
```

</details>

#### Trip NGSI-LD normalized Example

Here is an example of a Trip in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Trip:3d2178aa-4aaf-5124-b419-da333aece4c4",
  "type": "Trip",
  "provider_id": {
    "type": "Property",
    "value": "963aab9a-0e40-5e5e-a26c-e93af811d266"
  },
  "device_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Vehicle:0e991e70-0eb3-5355-9f45-d8df004141cb"
  },
  "journey_id": {
    "type": "Property",
    "value": "231ca42d-a418-5213-ae9d-93f315bfb391"
  },
  "trip_id": {
    "type": "Property",
    "value": "3d2178aa-4aaf-5124-b419-da333aece4c4"
  },
  "trip_type": {
    "type": "Property",
    "value": "rider"
  },
  "start_time": {
    "type": "Property",
    "value": 1794503112000
  },
  "end_time": {
    "type": "Property",
    "value": 1794503620000
  },
  "start_location": {
    "type": "Property",
    "value": {
      "lat": 38.2593,
      "lng": -85.7468,
      "altitude": 140.2,
      "heading": 245.0,
      "speed": 0.0,
      "horizontal_accuracy": 4.5,
      "satellites": 11
    }
  },
  "end_location": {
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
  "duration": {
    "type": "Property",
    "value": 508
  },
  "distance": {
    "type": "Property",
    "value": 1460
  },
  "publication_time": {
    "type": "Property",
    "value": 1794503702000
  },
  "parking_category": {
    "type": "Property",
    "value": "corral"
  },
  "standard_cost": {
    "type": "Property",
    "value": 375
  },
  "actual_cost": {
    "type": "Property",
    "value": 375
  },
  "currency": {
    "type": "Property",
    "value": "USD"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Trip/context.jsonld"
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
