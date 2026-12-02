<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Observation
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Abstract entity that provides telemetry data for a DataItem at a point in time. (MTConnect 2.8, SysML model class Observation / Sample / Event / Condition; JSON Schema MTConnectStreams_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity, urn:ngsi-ld:Observation:&lt;...&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Observation'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `result[*]`: MTConnect 'value' (renamed because 'value' is reserved in NGSI-LD). Observation of the Observation entity. The default value type for Observation::result is string. Note 1 to entry: in XML the Observation::result is the CDATA of the Observation element. Note 2 to entry: in JSON the Observation::result is the member value of the Observation object. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#result](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#result)
- `assetType[string]`: . Model: [https://raw.githubusercontent.com/mtconnect/schema/master/MTConnectStreams_2.8.schema.json#/$defs/Observation/properties/assetType.](https://raw.githubusercontent.com/mtconnect/schema/master/MTConnectStreams_2.8.schema.json#/$defs/Observation/properties/assetType.)
- `count[integer]`: . Model: [https://raw.githubusercontent.com/mtconnect/schema/master/MTConnectStreams_2.8.schema.json#/$defs/Observation/properties/count.](https://raw.githubusercontent.com/mtconnect/schema/master/MTConnectStreams_2.8.schema.json#/$defs/Observation/properties/count.)
- `compositionId[string]`: Identifier of the Composition entity defined in the MTConnectDevices Response Document associated with the data reported for the Observation. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#compositionId](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#compositionId)
- `dataItemId[string]`: Unique identifier of the DataItem associated with this Observation. Observation::dataItemId MUST match the associated DataItem::id defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#dataItemId](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#dataItemId)
- `name[string]`: Name of the DataItem associated with this Observation. Observation::name MUST match the associated DataItem::name defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#name](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#name)
- `sequence[integer]`: Number representing the sequential position of an occurrence of an observation in the data buffer of an agent. Observation::sequence MUST have a value represented as an unsigned 64-bit value from 1 to 2^{64}-1. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#sequence](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#sequence)
- `subType[string]`: Subtype of the DataItem associated with this Observation. Observation::subType MUST match the associated DataItem::subType defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#subType](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#subType)
- `timestamp[date-time]`: Most accurate time available to a piece of equipment that represents the point in time that the data reported was measured. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#timestamp](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#timestamp)
- `observationType[string]`: MTConnect 'type' (renamed because 'type' is reserved in NGSI-LD). Type of the DataItem associated with this Observation. Observation::type MUST match the associated DataItem::type defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#type](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#type)
- `units[string]`: Units of the DataItem associated with this Observation. Observation::units MUST match the associated DataItem::units defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#units](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#units)
- `isUnavailable[boolean]`: When true, Observation::result is indeterminate. Note 1 to entry: In XML, when isUnavailable is true, the XML CDATA of the Observation MUST be UNAVAILABLE. xml &lt;Execution dataItemId=... ...&gt;UNAVAILABLE&lt;/Execution&gt; Note 2 to entry: In JSON, when isUnavailable is true, the JSON value of the Observation MUST be UNAVAILABLE. json Execution : [ { dataItemId: ... ..., value: UNAVAILABLE } ]. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#isUnavailable](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#isUnavailable)
- `quality[string]`: Indicates if the Observation is verifiable and is in accordance with the normative definitions within the MTConnect Standard. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#quality](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#quality)
- `deprecated[boolean]`: Indicates if the Observation has any property or controlled vocabulary that has been deprecated in the MTConnect Standard. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#deprecated](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#deprecated)
- `extended[boolean]`: Indicates if the Observation has any property or controlled vocabulary that has been extended and cannot be validated. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#extended](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#extended)
- `duration[number]`: Time-period over which the data was collected. Sample::duration MUST be provided when the DataItem::statistic is defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#duration](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#duration)
- `resetTriggered[string]`: Identifies when a reported value has been reset and what has caused that reset to occur for those DataItem entities that may be periodically reset to an initial value. resetTriggered MUST only be provided for the specific occurrence of a DataItem reported in the MTConnectStreams Response Document when the reset occurred. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#resetTriggered](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#resetTriggered)
- `sampleRate[number]`: Rate at which successive samples of the value are recorded. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#sampleRate](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#sampleRate)
- `statistic[string]`: Condition::statistic provides additional information describing the meaning of the Condition entity. Condition::statistic MUST match the DataItem::statistic defined in the MTConnectDevices Response Document. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#statistic](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#statistic)
- `nativeCode[string]`: Native code is the proprietary identifier designating a specific alarm, fault or warning code provided by the piece of equipment. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#nativeCode](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#nativeCode)
- `nativeSeverity[string]`: Severity information to a client software application if the piece of equipment designates a severity level to a fault. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#nativeSeverity](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#nativeSeverity)
- `qualifier[string]`: Additional information regarding a condition state associated with the measured value of a process variable. Condition::qualifier defines whether the condition state represented indicates a measured value that is above or below an expected value of a process variable. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#qualifier](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#qualifier)
- `xsLang[string]`: MTConnect 'xs:lang' (renamed because 'xs:lang' is reserved in NGSI-LD). Specifies the language of the Observation::result returned for the Condition. See IETF RFC 4646 (http://www.ietf.org/rfc/rfc4646.txt). Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#xs:lang](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#xs:lang)
- `state[string]`: Condition state of the piece of equipment or Component. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#state](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#state)
- `conditionId[string]`: Identifier of an individual condition activation provided by a piece of equipment. Condition::conditionId MUST be unique for all concurrent condition activations. Condition::conditionId MUST be maintained for all state transitions related to the same condition activation. Multiple Condition::conditionIds MAY exist for the same nativeCode. If Condition::conditionId is not given, the value is the Condition::nativeCode. If Condition::nativeCode and Condition::conditionId are not given, Condition::conditionId MUST be generated. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#conditionId](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#conditionId)
- `category[string]`: Smart Data Models addition: kind of Observation (Sample, Event or Condition, i.e. the category of its DataItem). In MTConnect documents this is given by the Samples / Events / Condition container of the Observation. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#category](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#category)
- `madeForDataItem[uri]`: DataItem this Observation is reported for (the one whose id is dataItemId). Reference to a DataItem entity. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#madeForDataItem](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#madeForDataItem)
- `madeByComponent[uri]`: Component or Device that made this Observation. Reference to a Component or Device entity. Model: [https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#madeByComponent](https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#madeByComponent)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `category`
- `dataItemId`
- `id`
- `sequence`
- `timestamp`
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
Observation:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity, urn:ngsi-ld:Observation:<...>.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Observation
      description: NGSI-LD Entity type. It must be equal to 'Observation'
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
    result:
      description: 'MTConnect ''value'' (renamed because ''value'' is reserved in NGSI-LD). Observation of the Observation entity. The default value type for Observation::result is string. Note 1 to entry: in XML the Observation::result is the CDATA of the Observation element. Note 2 to entry: in JSON the Observation::result is the member value of the Observation object.'
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#result
      anyOf:
      - type: string
      - type: number
      - type: array
      - type: object
    assetType:
      description: ''
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/mtconnect/schema/master/MTConnectStreams_2.8.schema.json#/$defs/Observation/properties/assetType.
      type: string
    count:
      description: ''
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/mtconnect/schema/master/MTConnectStreams_2.8.schema.json#/$defs/Observation/properties/count.
      type: integer
    compositionId:
      description: Identifier of the Composition entity defined in the MTConnectDevices Response Document associated with the data reported for the Observation.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#compositionId
      type: string
    dataItemId:
      description: Unique identifier of the DataItem associated with this Observation. Observation::dataItemId MUST match the associated DataItem::id defined in the MTConnectDevices Response Document.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#dataItemId
      type: string
    name:
      description: Name of the DataItem associated with this Observation. Observation::name MUST match the associated DataItem::name defined in the MTConnectDevices Response Document.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#name
      type: string
    sequence:
      description: Number representing the sequential position of an occurrence of an observation in the data buffer of an agent. Observation::sequence MUST have a value represented as an unsigned 64-bit value from 1 to 2^{64}-1 .
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#sequence
      type: integer
    subType:
      description: Subtype of the DataItem associated with this Observation. Observation::subType MUST match the associated DataItem::subType defined in the MTConnectDevices Response Document.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#subType
      type: string
      oneOf:
      - type: string
        enum:
        - ABSOLUTE
        - ACTION
        - ACTUAL
        - ALL
        - A_SCALE
        - AUXILIARY
        - BAD
        - BRINELL
        - B_SCALE
        - COMMANDED
        - CONSUMED
        - CONTROL
        - C_SCALE
        - DELAY
        - DRY_RUN
        - D_SCALE
        - EXPIRATION
        - FIRST_USE
        - GOOD
        - INCREMENTAL
        - JOG
        - LATERAL
        - LEEB
        - LENGTH
        - LINEAR
        - LOADED
        - MACHINE_AXIS_LOCK
        - MAIN
        - MAINTENANCE
        - MANUAL_UNCLAMP
        - MANUFACTURE
        - MAXIMUM
        - MINIMUM
        - MOHS
        - MOTION
        - NO_SCALE
        - OPERATING
        - OPERATOR
        - OPTIONAL_STOP
        - OVERRIDE
        - POWERED
        - PRIMARY
        - PROBE
        - PROCESS
        - PROGRAMMED
        - RADIAL
        - RAPID
        - REMAINING
        - ROCKWELL
        - ROTARY
        - SCHEDULE
        - SET_UP
        - SHORE
        - SINGLE_BLOCK
        - STANDARD
        - START
        - SWITCHED
        - TARGET
        - TARGET_COMPLETION
        - TOOL_CHANGE_STOP
        - USEABLE
        - VERTICAL
        - VICKERS
        - WORKING
        - IPV4_ADDRESS
        - IPV6_ADDRESS
        - GATEWAY
        - SUBNET_MASK
        - VLAN_ID
        - MAC_ADDRESS
        - WIRELESS
        - LICENSE
        - VERSION
        - RELEASE_DATE
        - INSTALL_DATE
        - MANUFACTURER
        - UUID
        - SERIAL_NUMBER
        - RAW_MATERIAL
        - LOT
        - BATCH
        - HEAT_TREAT
        - PART_FAMILY
        - PART_NAME
        - PROCESS_STEP
        - PROCESS_PLAN
        - ORDER_NUMBER
        - PROCESS_NAME
        - ISO_STEP_EXECUTABLE
        - COMPLETE
        - ACTIVE
        - FAILED
        - ABORTED
        - ENDED
        - WASTE
        - PART
        - REQUEST
        - RESPONSE
        - ACTIVITY
        - SEGMENT
        - RECIPE
        - OPERATION
        - BINARY
        - BOOLEAN
        - ENUMERATED
        - DETECT
        - MODEL
        - MEASURED
        - GAS
        - LIQUID
        - SOLID
        - ELECTRODE
        - FILLER
        - PLUNGE
        - PECK
        - CUT
        - LAYER
        - MEAN_SEA_LEVEL
        - GROUND_LEVEL
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    timestamp:
      description: Most accurate time available to a piece of equipment that represents the point in time that the data reported was measured.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#timestamp
      type: string
      format: date-time
    observationType:
      description: MTConnect 'type' (renamed because 'type' is reserved in NGSI-LD). Type of the DataItem associated with this Observation. Observation::type MUST match the associated DataItem::type defined in the MTConnectDevices Response Document.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#type
      type: string
      oneOf:
      - type: string
        enum:
        - ACCELERATION
        - ACCUMULATED_TIME
        - ANGLE
        - ANGULAR_ACCELERATION
        - ANGULAR_VELOCITY
        - AXIS_FEEDRATE
        - CAPACITY_FLUID
        - CAPACITY_SPATIAL
        - CONCENTRATION
        - CONDUCTIVITY
        - CUTTING_SPEED
        - DENSITY
        - DEPOSITION_ACCELERATION_VOLUMETRIC
        - DEPOSITION_DENSITY
        - DEPOSITION_MASS
        - DEPOSITION_RATE_VOLUMETRIC
        - DEPOSITION_VOLUME
        - DISPLACEMENT
        - ELECTRICAL_ENERGY
        - EQUIPMENT_TIMER
        - FILL_LEVEL
        - FLOW
        - FREQUENCY
        - LENGTH
        - LINEAR_FORCE
        - LOAD
        - MASS
        - PATH_FEEDRATE
        - PATH_FEEDRATE_PER_REVOLUTION
        - PATH_POSITION
        - PH
        - POSITION
        - POWER_FACTOR
        - PRESSURE
        - PROCESS_TIMER
        - RESISTANCE
        - ROTARY_VELOCITY
        - SOUND_LEVEL
        - STRAIN
        - TEMPERATURE
        - TENSION
        - TILT
        - TORQUE
        - VELOCITY
        - VISCOSITY
        - VOLT_AMPERE
        - VOLT_AMPERE_REACTIVE
        - VOLUME_FLUID
        - VOLUME_SPATIAL
        - WATTAGE
        - AMPERAGE_AC
        - AMPERAGE_DC
        - VOLTAGE_AC
        - VOLTAGE_DC
        - X_DIMENSION
        - Y_DIMENSION
        - Z_DIMENSION
        - DIAMETER
        - ORIENTATION
        - HUMIDITY_RELATIVE
        - HUMIDITY_ABSOLUTE
        - HUMIDITY_SPECIFIC
        - OBSERVATION_UPDATE_RATE
        - ASSET_UPDATE_RATE
        - PRESSURIZATION_RATE
        - DECELERATION
        - ANGULAR_DECELERATION
        - PRESSURE_ABSOLUTE
        - OPENNESS
        - DEW_POINT
        - GRAVITATIONAL_FORCE
        - GRAVITATIONAL_ACCELERATION
        - BATTERY_CAPACITY
        - DISCHARGE_RATE
        - CHARGE_RATE
        - BATTERY_CHARGE
        - SETTLING_ERROR
        - FOLLOWING_ERROR
        - SETTLING_ERROR_LINEAR
        - SETTLING_ERROR_ANGULAR
        - FOLLOWING_ERROR_LINEAR
        - FOLLOWING_ERROR_ANGULAR
        - DISPLACEMENT_LINEAR
        - DISPLACEMENT_ANGULAR
        - POSITION_CARTESIAN
        - RESISTIVITY
        - FILL_HEIGHT
        - PARTICLE_COUNT
        - PARTICLE_SIZE
        - WATER_HARDNESS
        - ELEVATION
        - ACTIVE_AXES
        - ACTUATOR_STATE
        - ASSET_CHANGED
        - ASSET_REMOVED
        - AVAILABILITY
        - AXIS_COUPLING
        - AXIS_FEEDRATE_OVERRIDE
        - AXIS_INTERLOCK
        - AXIS_STATE
        - BLOCK
        - BLOCK_COUNT
        - CHUCK_INTERLOCK
        - CHUCK_STATE
        - COMPOSITION_STATE
        - CONTROLLER_MODE
        - CONTROLLER_MODE_OVERRIDE
        - COUPLED_AXES
        - DATE_CODE
        - DEVICE_UUID
        - DIRECTION
        - DOOR_STATE
        - EMERGENCY_STOP
        - END_OF_BAR
        - EQUIPMENT_MODE
        - EXECUTION
        - FUNCTIONAL_MODE
        - HARDNESS
        - LINE_LABEL
        - LINE_NUMBER
        - MATERIAL
        - MATERIAL_LAYER
        - MESSAGE
        - OPERATOR_ID
        - PALLET_ID
        - PART_COUNT
        - PART_DETECT
        - PART_ID
        - PATH_FEEDRATE_OVERRIDE
        - PATH_MODE
        - POWER_STATE
        - PROCESS_TIME
        - PROGRAM
        - PROGRAM_COMMENT
        - PROGRAM_EDIT
        - PROGRAM_EDIT_NAME
        - PROGRAM_HEADER
        - PROGRAM_LOCATION
        - PROGRAM_LOCATION_TYPE
        - PROGRAM_NEST_LEVEL
        - ROTARY_MODE
        - ROTARY_VELOCITY_OVERRIDE
        - SERIAL_NUMBER
        - SPINDLE_INTERLOCK
        - TOOL_ASSET_ID
        - TOOL_GROUP
        - TOOL_NUMBER
        - TOOL_OFFSET
        - USER
        - VARIABLE
        - WAIT_STATE
        - WIRE
        - WORKHOLDING_ID
        - WORK_OFFSET
        - OPERATING_SYSTEM
        - FIRMWARE
        - APPLICATION
        - LIBRARY
        - HARDWARE
        - NETWORK
        - ROTATION
        - TRANSLATION
        - DEVICE_ADDED
        - DEVICE_REMOVED
        - DEVICE_CHANGED
        - CONNECTION_STATUS
        - ADAPTER_SOFTWARE_VERSION
        - ADAPTER_URI
        - MTCONNECT_VERSION
        - SENSOR_ATTACHMENT
        - PART_STATUS
        - PROCESS_OCCURRENCE_ID
        - PROCESS_AGGREGATE_ID
        - PROCESS_KIND_ID
        - PART_GROUP_ID
        - PART_KIND_ID
        - PART_UNIQUE_ID
        - LOAD_COUNT
        - UNLOAD_COUNT
        - TRANSFER_COUNT
        - ACTIVATION_COUNT
        - DEACTIVATION_COUNT
        - CYCLE_COUNT
        - VALVE_STATE
        - LOCK_STATE
        - PROCESS_STATE
        - PART_PROCESSING_STATE
        - OPERATING_MODE
        - ASSET_COUNT
        - MAINTENANCE_LIST
        - FIXTURE_ID
        - PART_COUNT_TYPE
        - CLOCK_TIME
        - HOST_NAME
        - NETWORK_PORT
        - LEAK_DETECT
        - BATTERY_STATE
        - FEATURE_PERSISTENT_ID
        - SENSOR_STATE
        - COMPONENT_DATA
        - WORK_OFFSETS
        - TOOL_OFFSETS
        - FEATURE_MEASUREMENT
        - CHARACTERISTIC_PERSISTENT_ID
        - MEASUREMENT_TYPE
        - MEASUREMENT_VALUE
        - MEASUREMENT_UNITS
        - CHARACTERISTIC_STATUS
        - UNCERTAINTY_TYPE
        - UNCERTAINTY
        - SPECIFICATION_LIMITS
        - CONTROL_LIMITS
        - ALARM_LIMITS
        - TOOL_CUTTING_ITEM
        - LOCATION_ADDRESS
        - ACTIVE_POWER_SOURCE
        - LOCATION_NARRATIVE
        - THICKNESS
        - LOCATION_SPATIAL_GEOGRAPHIC
        - PART_INDEX
        - ASSOCIATED_ASSET_ID
        - ASSET_ADDED
        - TASK_ASSET_ID
        - BINDING_STATE
        - SWING_ANGLE
        - SWING_RADIUS
        - SWING_DIAMETER
        - DEPTH
        - FIXTURE_ASSET_ID
        - COMMUNICATIONS
        - DATA_RANGE
        - LOGIC_PROGRAM
        - MOTION_PROGRAM
        - SYSTEM
        - ACTUATOR
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    units:
      description: Units of the DataItem associated with this Observation. Observation::units MUST match the associated DataItem::units defined in the MTConnectDevices Response Document.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#units
      type: string
      oneOf:
      - type: string
        enum:
        - AMPERE
        - CELSIUS
        - COUNT
        - DECIBEL
        - DEGREE
        - DEGREE_3D
        - DEGREE/SECOND
        - DEGREE/SECOND^2
        - HERTZ
        - JOULE
        - KILOGRAM
        - LITER
        - LITER/SECOND
        - MICRO_RADIAN
        - MILLIMETER
        - MILLIMETER_3D
        - MILLIMETER/REVOLUTION
        - MILLIMETER/SECOND
        - MILLIMETER/SECOND^2
        - NEWTON
        - NEWTON_METER
        - OHM
        - PASCAL
        - PASCAL_SECOND
        - PERCENT
        - PH
        - REVOLUTION/MINUTE
        - SECOND
        - SIEMENS/METER
        - VOLT
        - VOLT_AMPERE
        - VOLT_AMPERE_REACTIVE
        - WATT
        - WATT_SECOND
        - GRAM/CUBIC_METER
        - CUBIC_MILLIMETER
        - CUBIC_MILLIMETER/SECOND
        - CUBIC_MILLIMETER/SECOND^2
        - MILLIGRAM
        - MILLIGRAM/CUBIC_MILLIMETER
        - MILLILITER
        - COUNT/SECOND
        - PASCAL/SECOND
        - UNIT_VECTOR_3D
        - REVOLUTION/SECOND^2
        - REVOLUTION/SECOND
        - GRAM
        - METER/SECOND^2
        - COULOMB
        - CUBIC_METER
        - SQUARE_MILLIMETER
        - OHM_METER
        - MILLIGRAM/LITER
        - METER
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    isUnavailable:
      description: 'When true, Observation::result is indeterminate. Note 1 to entry: In XML, when isUnavailable is true, the XML CDATA of the Observation MUST be UNAVAILABLE. xml <Execution dataItemId=... ...>UNAVAILABLE</Execution> Note 2 to entry: In JSON, when isUnavailable is true, the JSON value of the Observation MUST be UNAVAILABLE. json Execution : [ { dataItemId: ... ..., value: UNAVAILABLE } ]'
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#isUnavailable
      type: boolean
      default: true
    quality:
      description: Indicates if the Observation is verifiable and is in accordance with the normative definitions within the MTConnect Standard.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#quality
      type: string
      oneOf:
      - type: string
        enum:
        - VALID
        - UNVERIFIABLE
        - INVALID
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    deprecated:
      description: Indicates if the Observation has any property or controlled vocabulary that has been deprecated in the MTConnect Standard.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#deprecated
      type: boolean
      default: false
    extended:
      description: Indicates if the Observation has any property or controlled vocabulary that has been extended and cannot be validated.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#extended
      type: boolean
      default: false
    duration:
      description: Time-period over which the data was collected. Sample::duration MUST be provided when the DataItem::statistic is defined in the MTConnectDevices Response Document
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#duration
        units: second
      type: number
    resetTriggered:
      description: Identifies when a reported value has been reset and what has caused that reset to occur for those DataItem entities that may be periodically reset to an initial value. resetTriggered MUST only be provided for the specific occurrence of a DataItem reported in the MTConnectStreams Response Document when the reset occurred.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#resetTriggered
      type: string
      oneOf:
      - type: string
        enum:
        - ACTION_COMPLETE
        - ANNUAL
        - DAY
        - MAINTENANCE
        - MANUAL
        - MONTH
        - POWER_ON
        - SHIFT
        - WEEK
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    sampleRate:
      description: Rate at which successive samples of the value are recorded.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#sampleRate
      type: number
    statistic:
      description: Condition::statistic provides additional information describing the meaning of the Condition entity. Condition::statistic MUST match the DataItem::statistic defined in the MTConnectDevices Response Document.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Sample/#statistic
      type: string
      oneOf:
      - type: string
        enum:
        - AVERAGE
        - MAXIMUM
        - MEDIAN
        - MINIMUM
        - MODE
        - RANGE
        - ROOT_MEAN_SQUARE
        - STANDARD_DEVIATION
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    nativeCode:
      description: Native code is the proprietary identifier designating a specific alarm, fault or warning code provided by the piece of equipment.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#nativeCode
      type: string
    nativeSeverity:
      description: Severity information to a client software application if the piece of equipment designates a severity level to a fault.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#nativeSeverity
      type: string
    qualifier:
      description: Additional information regarding a condition state associated with the measured value of a process variable. Condition::qualifier defines whether the condition state represented indicates a measured value that is above or below an expected value of a process variable.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#qualifier
      type: string
      oneOf:
      - type: string
        enum:
        - HIGH
        - LOW
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    xsLang:
      description: MTConnect 'xs:lang' (renamed because 'xs:lang' is reserved in NGSI-LD). Specifies the language of the Observation::result returned for the Condition. See IETF RFC 4646 (http://www.ietf.org/rfc/rfc4646.txt).
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#xs:lang
      type: string
    state:
      description: Condition state of the piece of equipment or Component.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#state
      type: string
      oneOf:
      - type: string
        enum:
        - Normal
        - Warning
        - Fault
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    conditionId:
      description: Identifier of an individual condition activation provided by a piece of equipment. Condition::conditionId MUST be unique for all concurrent condition activations. Condition::conditionId MUST be maintained for all state transitions related to the same condition activation. Multiple Condition::conditionIds MAY exist for the same nativeCode. If Condition::conditionId is not given, the value is the Condition::nativeCode. If Condition::nativeCode and Condition::conditionId are not given, Condition::conditionId MUST be generated.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Condition/#conditionId
      type: string
    category:
      type: string
      enum:
      - SAMPLE
      - EVENT
      - CONDITION
      description: 'Smart Data Models addition: kind of Observation (Sample, Event or Condition, i.e. the category of its DataItem). In MTConnect documents this is given by the Samples / Events / Condition container of the Observation.'
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#category
    madeForDataItem:
      type: string
      format: uri
      description: DataItem this Observation is reported for (the one whose id is dataItemId). Reference to a DataItem entity.
      x-ngsi:
        type: Relationship
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#madeForDataItem
    madeByComponent:
      type: string
      format: uri
      description: Component or Device that made this Observation. Reference to a Component or Device entity.
      x-ngsi:
        type: Relationship
        model: https://model.mtconnect.org/Version2.8/ObservationInformationModel/Observation/#madeByComponent
  type: object
  description: Abstract entity that provides telemetry data for a DataItem at a point in time. (MTConnect 2.8, SysML model class Observation / Sample / Event / Condition; JSON Schema MTConnectStreams_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)
  required:
  - id
  - type
  - dataItemId
  - sequence
  - timestamp
  - category
  x-version: 0.0.1
  x-model-tags: MTConnect,Manufacturing,MachineTool,Industry40,Observation,Telemetry
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/Observation/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Observation NGSI-v2 key-values Example

Here is an example of a Observation in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Observation:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "Observation",
  "category": "SAMPLE",
  "observationType": "POSITION",
  "subType": "ACTUAL",
  "dataItemId": "Xact",
  "name": "Xact",
  "sequence": 1048577,
  "timestamp": "2026-11-13T09:41:27.153Z",
  "result": 212.4371,
  "units": "MILLIMETER",
  "quality": "VALID",
  "madeForDataItem": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "madeByComponent": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
}
```

</details>

#### Observation NGSI-v2 normalized Example

Here is an example of a Observation in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Observation:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "Observation",
  "category": {
    "type": "Text",
    "value": "SAMPLE"
  },
  "observationType": {
    "type": "Text",
    "value": "POSITION"
  },
  "subType": {
    "type": "Text",
    "value": "ACTUAL"
  },
  "dataItemId": {
    "type": "Text",
    "value": "Xact"
  },
  "name": {
    "type": "Text",
    "value": "Xact"
  },
  "sequence": {
    "type": "Number",
    "value": 1048577
  },
  "timestamp": {
    "type": "DateTime",
    "value": "2026-11-13T09:41:27.153Z"
  },
  "result": {
    "type": "Number",
    "value": 212.4371
  },
  "units": {
    "type": "Text",
    "value": "MILLIMETER"
  },
  "quality": {
    "type": "Text",
    "value": "VALID"
  },
  "madeForDataItem": {
    "type": "URL",
    "value": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact"
  },
  "madeByComponent": {
    "type": "URL",
    "value": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  }
}
```

</details>

#### Observation NGSI-LD key-values Example

Here is an example of a Observation in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Observation:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "Observation",
  "category": "SAMPLE",
  "observationType": "POSITION",
  "subType": "ACTUAL",
  "dataItemId": "Xact",
  "name": "Xact",
  "sequence": 1048577,
  "timestamp": "2026-11-13T09:41:27.153Z",
  "result": 212.4371,
  "units": "MILLIMETER",
  "quality": "VALID",
  "madeForDataItem": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "madeByComponent": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/Observation/context.jsonld"
  ]
}
```

</details>

#### Observation NGSI-LD normalized Example

Here is an example of a Observation in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Observation:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "Observation",
  "category": {
    "type": "Property",
    "value": "SAMPLE"
  },
  "observationType": {
    "type": "Property",
    "value": "POSITION"
  },
  "subType": {
    "type": "Property",
    "value": "ACTUAL"
  },
  "dataItemId": {
    "type": "Property",
    "value": "Xact"
  },
  "name": {
    "type": "Property",
    "value": "Xact"
  },
  "sequence": {
    "type": "Property",
    "value": 1048577
  },
  "timestamp": {
    "type": "Property",
    "value": "2026-11-13T09:41:27.153Z"
  },
  "result": {
    "type": "Property",
    "value": 212.4371
  },
  "units": {
    "type": "Property",
    "value": "MILLIMETER"
  },
  "quality": {
    "type": "Property",
    "value": "VALID"
  },
  "madeForDataItem": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact"
  },
  "madeByComponent": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/Observation/context.jsonld"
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
