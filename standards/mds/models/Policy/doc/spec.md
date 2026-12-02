<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Policy
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An MDS policy: rules published by a public agency for mobility providers (fleet caps, speed limits, time or distance limits, fees and incentives), each rule applying to geographies, vehicle states and vehicle types. (MDS 2.1.0, policy/README.md section 'Policy'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Policy:&lt;policy_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Policy'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Name of policy. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/name](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/name)
- `mode_id[string]`: Mode this rule should apply, see MDS mode list for options. Default 'micromobility' for backwards compatibility (this default will likely be removed in a subsequent MDS release). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/mode_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/mode_id)
- `policy_id[uuid]`: Unique ID of policy. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/policy_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/policy_id)
- `provider_ids[array]`: Providers for whom this policy is applicable; empty arrays and 'null'/absent implies all Providers. See MDS provider list. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/provider_ids](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/provider_ids)
- `description[string]`: Description of policy. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/description](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/description)
- `currency[string]`: An ISO 4217 Alphabetic Currency Code representing the currency of all Rules with a 'rate_amount'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/currency](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/currency)
- `start_date[integer]`: Beginning date/time of policy enforcement. In order to give providers sufficient time to poll, 'start_date' must be at least 20 minutes after 'published_date'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/start_date](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/start_date)
- `end_date[integer]`: End date/time of policy enforcement. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/end_date](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/end_date)
- `published_date[integer]`: Timestamp that the policy was published. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/published_date](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/published_date)
- `prev_policies[array]`: Unique IDs of prior policies replaced by this one. Points to Policy entities (urn:ngsi-ld:Policy:&lt;MDS UUID&gt;). Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/prev_policies](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/prev_policies)
- `rules[array]`: List of applicable Rule objects. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/rules](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/rules)
- `external_references[array]`: One or more references impacting or related to this Policy. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/external_references](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/external_references)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `description`
- `id`
- `mode_id`
- `name`
- `policy_id`
- `published_date`
- `rules`
- `start_date`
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
Policy:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Policy:<policy_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Policy
      description: NGSI-LD Entity type. It must be equal to 'Policy'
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
    name:
      type: string
      description: Name of policy.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/name
    mode_id:
      type: string
      enum:
      - micromobility
      - passenger-services
      - car-share
      - delivery-robots
      description: Mode this rule should apply, see MDS mode list for options. Default 'micromobility' for backwards compatibility (this default will likely be removed in a subsequent MDS release)
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/mode_id
    policy_id:
      type: string
      format: uuid
      description: Unique ID of policy.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/policy_id
    provider_ids:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uuid
      description: Providers for whom this policy is applicable; empty arrays and 'null'/absent implies all Providers. See MDS provider list.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/provider_ids
    description:
      type: string
      description: Description of policy.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/description
    currency:
      type: string
      pattern: ^[A-Z]{3}$
      description: An ISO 4217 Alphabetic Currency Code representing the currency of all Rules with a 'rate_amount'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/currency
    start_date:
      type: integer
      minimum: 0
      description: Beginning date/time of policy enforcement. In order to give providers sufficient time to poll, 'start_date' must be at least 20 minutes after 'published_date'
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/start_date
        units: milliseconds since the Unix epoch (MDS Timestamp).
    end_date:
      type: integer
      minimum: 0
      description: End date/time of policy enforcement
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/end_date
        units: milliseconds since the Unix epoch (MDS Timestamp).
    published_date:
      type: integer
      minimum: 0
      description: Timestamp that the policy was published
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/published_date
        units: milliseconds since the Unix epoch (MDS Timestamp).
    prev_policies:
      type: array
      uniqueItems: true
      items:
        type: string
        format: uri
      description: Unique IDs of prior policies replaced by this one. Points to Policy entities (urn:ngsi-ld:Policy:<MDS UUID>).
      x-ngsi:
        type: Relationship
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/prev_policies
    rules:
      type: array
      minItems: 1
      items:
        type: object
        properties:
          name:
            type: string
            description: Name of rule.
          rule_id:
            type: string
            format: uuid
            description: Unique ID of the rule.
          rule_type:
            type: string
            enum:
            - count
            - time
            - distance
            - speed
            - user
            description: Type of policy (see Rule Types)
          geographies:
            type: array
            uniqueItems: true
            items:
              type: string
              format: uuid
            description: List of Geography UUIDs (non-overlapping) specifying the covered geography.
          states:
            type: object
            propertyNames:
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
            additionalProperties:
              type:
              - array
              - 'null'
              uniqueItems: true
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
            description: Vehicle state to which this rule applies. Optionally provide a list of specific vehicle events as a subset of a given status for the rule to apply to. An empty list or 'null'/absent defaults to all.
          rule_units:
            type: string
            enum:
            - seconds
            - minutes
            - hours
            - days
            - km
            - miles
            - mph
            - kph
            - devices
            description: Measured units of policy (see Rule Units) (Conditionally Required.)
          accessibility_options:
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
            description: Applicable vehicle accessibility options, default any (or none)
          vehicle_types:
            type: array
            uniqueItems: true
            items:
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
            description: Applicable vehicle types, default all.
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
            description: Applicable vehicle propulsion types, default all.
          minimum:
            type: integer
            description: Minimum value, if applicable (default 0)
          maximum:
            type: integer
            description: Maximum value, if applicable (default unlimited)
          inclusive_minimum:
            type: boolean
            description: Whether the rule 'minimum' is considered in-bounds (default 'true')
          inclusive_maximum:
            type: boolean
            description: Whether the rule 'maximum' is considered in-bounds (default 'true')
          rate_amount:
            type: integer
            description: Amount of the rate (see Rate Amounts)
          rate_recurrence:
            type: string
            enum:
            - once_on_match
            - once_on_unmatch
            - each_time_unit
            - per_complete_time_unit
            description: Recurrence of the rate (see Rate Recurrences)
          rate_applies_when:
            type: string
            enum:
            - in_bounds
            - out_of_bounds
            description: Specifies when a rate is applied to a rule (see Rate Applies When) (defaults to 'out_of_bounds')
          start_time:
            type: string
            pattern: ^([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]$
            description: Beginning time-of-day when the rule is in effect (default 00:00:00).
          end_time:
            type: string
            pattern: ^([01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]$
            description: Ending time-of-day when the rule is in effect (default 23:59:59).
          days:
            type: array
            uniqueItems: true
            items:
              type: string
              enum:
              - sun
              - mon
              - tue
              - wed
              - thu
              - fri
              - sat
            description: Days '[sun, mon, tue, wed, thu, fri, sat]' when the rule is in effect (default all)
          messages:
            type: object
            additionalProperties:
              type: string
            description: Message to rider user, if desired, in various languages, keyed by language tag (see Messages)
          value_url:
            type: string
            format: uri
            description: URL to an API endpoint that can provide dynamic information for the measured value (see Value URL)
        required:
        - name
        - rule_id
        - rule_type
        - geographies
        - states
      description: List of applicable Rule objects.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/rules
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
      description: One or more references impacting or related to this Policy.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/policy/README.md#policy/external_references
  type: object
  description: 'An MDS policy: rules published by a public agency for mobility providers (fleet caps, speed limits, time or distance limits, fees and incentives), each rule applying to geographies, vehicle states and vehicle types. (MDS 2.1.0, policy/README.md section ''Policy''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - name
  - mode_id
  - policy_id
  - description
  - start_date
  - published_date
  - rules
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Policy/schema.json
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

#### Policy NGSI-v2 key-values Example

Here is an example of a Policy in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Policy:ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa",
  "type": "Policy",
  "name": "Dockless vehicle fleet cap and speed limit",
  "mode_id": "micromobility",
  "policy_id": "ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa",
  "provider_ids": [
    "963aab9a-0e40-5e5e-a26c-e93af811d266"
  ],
  "description": "Each permitted provider may deploy at most 1,050 vehicles in the municipal boundary; standing scooters are limited to 15 mph.",
  "currency": "USD",
  "start_date": 1796101200000,
  "published_date": 1794582000000,
  "rules": [
    {
      "name": "Fleet cap",
      "rule_id": "62fa0a46-eaa1-544a-8d61-484b16d73070",
      "rule_type": "count",
      "rule_units": "devices",
      "geographies": [
        "e00535dd-d8ff-4b1b-920d-34e7404d0208"
      ],
      "states": {
        "available": [],
        "non_operational": [],
        "reserved": [],
        "on_trip": []
      },
      "vehicle_types": [
        "scooter_standing",
        "bicycle"
      ],
      "maximum": 1050
    },
    {
      "name": "Speed limit",
      "rule_id": "0cd55654-5bdb-5f72-8bda-92240b6a039a",
      "rule_type": "speed",
      "rule_units": "mph",
      "geographies": [
        "e00535dd-d8ff-4b1b-920d-34e7404d0208"
      ],
      "states": {
        "on_trip": []
      },
      "vehicle_types": [
        "scooter_standing"
      ],
      "maximum": 15,
      "messages": {
        "en-US": "Remember to stay under 15 MPH.",
        "es-US": "Recuerde permanecer por debajo de 15 MPH."
      }
    }
  ],
  "source": "Synthetic example modelled on the MDS Policy examples (fleet cap and speed limit rules); it refers to the real Louisville municipal-boundary Geography example of the MDS repository but is not a Louisville Metro policy. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
}
```

</details>

#### Policy NGSI-v2 normalized Example

Here is an example of a Policy in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Policy:ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa",
  "type": "Policy",
  "name": {
    "type": "Text",
    "value": "Dockless vehicle fleet cap and speed limit"
  },
  "mode_id": {
    "type": "Text",
    "value": "micromobility"
  },
  "policy_id": {
    "type": "Text",
    "value": "ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa"
  },
  "provider_ids": {
    "type": "StructuredValue",
    "value": [
      "963aab9a-0e40-5e5e-a26c-e93af811d266"
    ]
  },
  "description": {
    "type": "Text",
    "value": "Each permitted provider may deploy at most 1,050 vehicles in the municipal boundary; standing scooters are limited to 15 mph."
  },
  "currency": {
    "type": "Text",
    "value": "USD"
  },
  "start_date": {
    "type": "Number",
    "value": 1796101200000
  },
  "published_date": {
    "type": "Number",
    "value": 1794582000000
  },
  "rules": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "Fleet cap",
        "rule_id": "62fa0a46-eaa1-544a-8d61-484b16d73070",
        "rule_type": "count",
        "rule_units": "devices",
        "geographies": [
          "e00535dd-d8ff-4b1b-920d-34e7404d0208"
        ],
        "states": {
          "available": [],
          "non_operational": [],
          "reserved": [],
          "on_trip": []
        },
        "vehicle_types": [
          "scooter_standing",
          "bicycle"
        ],
        "maximum": 1050
      },
      {
        "name": "Speed limit",
        "rule_id": "0cd55654-5bdb-5f72-8bda-92240b6a039a",
        "rule_type": "speed",
        "rule_units": "mph",
        "geographies": [
          "e00535dd-d8ff-4b1b-920d-34e7404d0208"
        ],
        "states": {
          "on_trip": []
        },
        "vehicle_types": [
          "scooter_standing"
        ],
        "maximum": 15,
        "messages": {
          "en-US": "Remember to stay under 15 MPH.",
          "es-US": "Recuerde permanecer por debajo de 15 MPH."
        }
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example modelled on the MDS Policy examples (fleet cap and speed limit rules); it refers to the real Louisville municipal-boundary Geography example of the MDS repository but is not a Louisville Metro policy. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  }
}
```

</details>

#### Policy NGSI-LD key-values Example

Here is an example of a Policy in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Policy:ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa",
  "type": "Policy",
  "name": "Dockless vehicle fleet cap and speed limit",
  "mode_id": "micromobility",
  "policy_id": "ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa",
  "provider_ids": [
    "963aab9a-0e40-5e5e-a26c-e93af811d266"
  ],
  "description": "Each permitted provider may deploy at most 1,050 vehicles in the municipal boundary; standing scooters are limited to 15 mph.",
  "currency": "USD",
  "start_date": 1796101200000,
  "published_date": 1794582000000,
  "rules": [
    {
      "name": "Fleet cap",
      "rule_id": "62fa0a46-eaa1-544a-8d61-484b16d73070",
      "rule_type": "count",
      "rule_units": "devices",
      "geographies": [
        "e00535dd-d8ff-4b1b-920d-34e7404d0208"
      ],
      "states": {
        "available": [],
        "non_operational": [],
        "reserved": [],
        "on_trip": []
      },
      "vehicle_types": [
        "scooter_standing",
        "bicycle"
      ],
      "maximum": 1050
    },
    {
      "name": "Speed limit",
      "rule_id": "0cd55654-5bdb-5f72-8bda-92240b6a039a",
      "rule_type": "speed",
      "rule_units": "mph",
      "geographies": [
        "e00535dd-d8ff-4b1b-920d-34e7404d0208"
      ],
      "states": {
        "on_trip": []
      },
      "vehicle_types": [
        "scooter_standing"
      ],
      "maximum": 15,
      "messages": {
        "en-US": "Remember to stay under 15 MPH.",
        "es-US": "Recuerde permanecer por debajo de 15 MPH."
      }
    }
  ],
  "source": "Synthetic example modelled on the MDS Policy examples (fleet cap and speed limit rules); it refers to the real Louisville municipal-boundary Geography example of the MDS repository but is not a Louisville Metro policy. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Policy/context.jsonld"
  ]
}
```

</details>

#### Policy NGSI-LD normalized Example

Here is an example of a Policy in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Policy:ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa",
  "type": "Policy",
  "name": {
    "type": "Property",
    "value": "Dockless vehicle fleet cap and speed limit"
  },
  "mode_id": {
    "type": "Property",
    "value": "micromobility"
  },
  "policy_id": {
    "type": "Property",
    "value": "ed6c2dc2-7be5-520e-82df-dbeff2b9aeaa"
  },
  "provider_ids": {
    "type": "Property",
    "value": [
      "963aab9a-0e40-5e5e-a26c-e93af811d266"
    ]
  },
  "description": {
    "type": "Property",
    "value": "Each permitted provider may deploy at most 1,050 vehicles in the municipal boundary; standing scooters are limited to 15 mph."
  },
  "currency": {
    "type": "Property",
    "value": "USD"
  },
  "start_date": {
    "type": "Property",
    "value": 1796101200000
  },
  "published_date": {
    "type": "Property",
    "value": 1794582000000
  },
  "rules": {
    "type": "Property",
    "value": [
      {
        "name": "Fleet cap",
        "rule_id": "62fa0a46-eaa1-544a-8d61-484b16d73070",
        "rule_type": "count",
        "rule_units": "devices",
        "geographies": [
          "e00535dd-d8ff-4b1b-920d-34e7404d0208"
        ],
        "states": {
          "available": [],
          "non_operational": [],
          "reserved": [],
          "on_trip": []
        },
        "vehicle_types": [
          "scooter_standing",
          "bicycle"
        ],
        "maximum": 1050
      },
      {
        "name": "Speed limit",
        "rule_id": "0cd55654-5bdb-5f72-8bda-92240b6a039a",
        "rule_type": "speed",
        "rule_units": "mph",
        "geographies": [
          "e00535dd-d8ff-4b1b-920d-34e7404d0208"
        ],
        "states": {
          "on_trip": []
        },
        "vehicle_types": [
          "scooter_standing"
        ],
        "maximum": 15,
        "messages": {
          "en-US": "Remember to stay under 15 MPH.",
          "es-US": "Recuerde permanecer por debajo de 15 MPH."
        }
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example modelled on the MDS Policy examples (fleet cap and speed limit rules); it refers to the real Louisville municipal-boundary Geography example of the MDS repository but is not a Louisville Metro policy. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Policy/context.jsonld"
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
