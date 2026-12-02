<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataItem
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Information reported about a piece of equipment. (MTConnect 2.8, SysML model class DataItem; JSON Schema MTConnectDevices_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity, urn:ngsi-ld:DataItem:&lt;...&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataItem'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `category[string]`: Specifies the kind of information provided by a data item. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#category](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#category)
- `compositionId[string]`: Identifier attribute of the Composition that the reported data is most closely associated. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#compositionId](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#compositionId)
- `discrete[boolean]`: Indication signifying whether each value reported for the Observation is significant and whether duplicate values are to be suppressed. If a value is not defined for DataItem::discrete, the default value MUST be false. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#discrete](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#discrete)
- `mtconnectId[string]`: MTConnect 'id' (renamed because 'id' is reserved in NGSI-LD). Unique identifier for this data item. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#id](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#id)
- `name[string]`: Name of the data item. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#name](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#name)
- `nativeScale[integer]`: Used to convert the reported value to represent the original measured value. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#nativeScale](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#nativeScale)
- `nativeUnits[string]`: Native units of measurement for the reported value of the data item. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#nativeUnits](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#nativeUnits)
- `sampleRate[number]`: Rate at which successive samples of a data item are recorded by a piece of equipment. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#sampleRate](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#sampleRate)
- `significantDigits[integer]`: Number of significant digits in the reported value. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#significantDigits](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#significantDigits)
- `statistic[string]`: Type of statistical calculation performed on a series of data samples to provide the reported data value. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#statistic](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#statistic)
- `subType[string]`: Sub-categorization of the DataItem::type. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#subType](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#subType)
- `dataItemType[string]`: MTConnect 'type' (renamed because 'type' is reserved in NGSI-LD). Type of data being measured. See DataItem Types. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#type](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#type)
- `units[string]`: Unit of measurement for the reported value of the data item. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#units](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#units)
- `representation[string]`: Description of a means to interpret data consisting of multiple data points or samples reported as a single value. If DataItem::representation is not specified, it MUST be determined to be VALUE. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#representation](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#representation)
- `Source[object]`: Identifies the Component, DataItem, or Composition from which a measured value originates. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasSource](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasSource)
  - `componentId[string]`: Identifier of the Component that represents the physical part of a piece of equipment where the data represented by the DataItem originated.
  - `compositionId[string]`: Identifier of the Composition that represents the physical part of a piece of equipment where the data represented by the DataItem originated.
  - `dataItemId[string]`: Identifier of the DataItem that represents the originally measured value of the data referenced by this DataItem.
  - `value[string]`: Identifier of the source entity.
- `Constraints[object]`: Organizes a set of expected values that can be reported for a DataItem. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasConstraint](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasConstraint)
  - `Maximum[number]`: Numeric upper constraint. If the data reported for a data item is a range of numeric values, the expected value reported MAY be described with an upper limit defined by this constraint.
  - `Minimum[number]`: Numeric lower constraint. If the data reported for a data item is a range of numeric values, the expected value reported MAY be described with a lower limit defined by this constraint.
  - `Nominal[number]`: Numeric target or expected value.
  - `Value[array]`
  - `Filter[object]`: Leaf Component through which liquids or gases are passed to remove suspended impurities or to recover solids.
- `InitialValue[object]`: Starting value for a DataItem as well as the value to be set for the DataItem after a reset event. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasInitialValue](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasInitialValue)
  - `value[string]`
- `ResetTrigger[object]`: Type of event that may cause a reset to occur. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasResetTrigger](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasResetTrigger)
  - `value[*]`: Type of ResetTrigger.
- `Definition[object]`: Defines the meaning of Entry and Cell entities when the associated DataItem::representation is either DATA_SET or TABLE. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasDefinition](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasDefinition)
  - `Description[string]`: Textual description for Definition.
  - `CellDefinitions[object]`
  - `EntryDefinitions[object]`
- `coordinateSystemIdRef[string]`: Associated CoordinateSystem context for the DataItem. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#coordinateSystemIdRef](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#coordinateSystemIdRef)
- `Filters[object]`: . Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasFilter.](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasFilter.)
  - `Filter[array]`
- `Relationships[object]`: . Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasRelationship.](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasRelationship.)
- `isDataItemOf[uri]`: Component or Device that this DataItem belongs to (in MTConnect documents, the element that contains it in its DataItems). Reference to a Component or Device entity. Model: [https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#isDataItemOf](https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#isDataItemOf)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `category`
- `dataItemType`
- `id`
- `mtconnectId`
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
DataItem:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity, urn:ngsi-ld:DataItem:<...>.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DataItem
      description: NGSI-LD Entity type. It must be equal to 'DataItem'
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
    category:
      description: Specifies the kind of information provided by a data item.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#category
      type: string
      oneOf:
      - type: string
        enum:
        - SAMPLE
        - EVENT
        - CONDITION
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    compositionId:
      description: Identifier attribute of the Composition that the reported data is most closely associated.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#compositionId
      type: string
    discrete:
      description: Indication signifying whether each value reported for the Observation is significant and whether duplicate values are to be suppressed. If a value is not defined for DataItem::discrete, the default value MUST be false.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#discrete
      type: boolean
      default: false
    mtconnectId:
      description: MTConnect 'id' (renamed because 'id' is reserved in NGSI-LD). Unique identifier for this data item.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#id
      type: string
    name:
      description: Name of the data item.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#name
      type: string
    nativeScale:
      description: Used to convert the reported value to represent the original measured value.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#nativeScale
      type: integer
    nativeUnits:
      description: Native units of measurement for the reported value of the data item.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#nativeUnits
      type: string
    sampleRate:
      description: Rate at which successive samples of a data item are recorded by a piece of equipment.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#sampleRate
      type: number
    significantDigits:
      description: Number of significant digits in the reported value.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#significantDigits
      type: integer
    statistic:
      description: Type of statistical calculation performed on a series of data samples to provide the reported data value.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#statistic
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
    subType:
      description: Sub-categorization of the DataItem::type.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#subType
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
    dataItemType:
      description: MTConnect 'type' (renamed because 'type' is reserved in NGSI-LD). Type of data being measured. See DataItem Types.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#type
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
      description: Unit of measurement for the reported value of the data item.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#units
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
    representation:
      description: Description of a means to interpret data consisting of multiple data points or samples reported as a single value. If DataItem::representation is not specified, it MUST be determined to be VALUE.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#representation
      type: string
      oneOf:
      - type: string
        enum:
        - TIME_SERIES
        - VALUE
        - DATA_SET
        - TABLE
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    Source:
      type: object
      description: Identifies the Component, DataItem, or Composition from which a measured value originates.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasSource
      properties:
        componentId:
          type: string
          description: Identifier of the Component that represents the physical part of a piece of equipment where the data represented by the DataItem originated.
        compositionId:
          type: string
          description: Identifier of the Composition that represents the physical part of a piece of equipment where the data represented by the DataItem originated.
        dataItemId:
          type: string
          description: Identifier of the DataItem that represents the originally measured value of the data referenced by this DataItem.
        value:
          type: string
          description: Identifier of the source entity.
      additionalProperties: false
    Constraints:
      type: object
      description: Organizes a set of expected values that can be reported for a DataItem.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasConstraint
      properties:
        Maximum:
          type: number
          description: Numeric upper constraint. If the data reported for a data item is a range of numeric values, the expected value reported MAY be described with an upper limit defined by this constraint.
        Minimum:
          type: number
          description: Numeric lower constraint. If the data reported for a data item is a range of numeric values, the expected value reported MAY be described with a lower limit defined by this constraint.
        Nominal:
          type: number
          description: Numeric target or expected value.
        Value:
          type: array
          items:
            type: object
            properties:
              value:
                type: string
        Filter:
          type: object
          description: Leaf Component through which liquids or gases are passed to remove suspended impurities or to recover solids.
          properties:
            hash:
              type: string
            id:
              type: string
              description: Unique identifier for the Component.
            name:
              type: string
              description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
            nativeName:
              type: string
              description: Common name associated with Component.
            sampleInterval:
              type: number
              description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
            uuid:
              type: string
              description: Universally unique identifier for the Component.
            Description:
              type: object
              description: Descriptive content.
              properties:
                manufacturer:
                  type: string
                  description: Name of the manufacturer of the physical or logical part of a piece of equipment represented by this element.
                model:
                  type: string
                  description: Model description of the physical part or logical function of a piece of equipment represented by this element.
                serialNumber:
                  type: string
                  description: Serial number associated with a piece of equipment.
                station:
                  type: string
                  description: Identifier where a manufacturing function takes place.
                value:
                  type: string
                  description: Description of the element.
              additionalProperties: false
            Configuration:
              type: object
              description: Technical information about an entity describing its physical layout, functional characteristics, and relationships with other entities.
              properties:
                SolidModel:
                  $ref: '#/$defs/SolidModel'
                SensorConfiguration:
                  $ref: '#/$defs/SensorConfiguration'
                Motion:
                  $ref: '#/$defs/Motion'
                Relationships:
                  type: object
                  additionalProperties:
                    type: array
                    items:
                      $ref: '#/$defs/ConfigurationRelationship'
                CoordinateSystems:
                  type: object
                  properties:
                    CoordinateSystem:
                      type: array
                      items: {}
                  additionalProperties: false
                Specifications:
                  type: object
                  properties:
                    Specification:
                      type: array
                      items: {}
                    ProcessSpecification:
                      type: array
                      items: {}
                  patternProperties:
                    ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                      type: array
                      items:
                        $ref: '#/$defs/Specification'
                  additionalProperties: false
              additionalProperties: false
            coordinateSystemIdRef:
              type: string
              description: Specifies the CoordinateSystem for this Component and its children.
            Compositions:
              type: object
              properties:
                Composition:
                  type: array
                  items:
                    type: object
                    description: Functional part of a piece of equipment contained within a Component.
                    properties:
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      id:
                        type: string
                        description: Unique identifier for the Composition element.
                      type:
                        $ref: '#/$defs/CompositionTypeEnum'
                        description: Type of Composition.
                      name:
                        type: string
                        description: Name of the Composition element.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Composition.
                    required:
                    - id
                    - type
                    additionalProperties: false
              additionalProperties: false
            Components:
              type: object
              properties:
                Interface:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component that coordinates actions and activities between pieces of equipment.
                Device:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - uuid:
                        type: string
                        description: Universally unique identifier for the element.
                      mtconnectVersion:
                        type: string
                        description: MTConnect version of the Device Information Model used to configure the information to be published for a piece of equipment in an MTConnect Response Document.
                      name:
                        type: string
                        description: Name of an element or a piece of equipment.
                      hash:
                        type: string
                        description: Condensed message digest from a secure one-way hash function. FIPS PUB 180-4
                      Components:
                        type: object
                        properties: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                Auxiliary:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component composed of removable part(s) of a piece of equipment that provides supplementary or extended functionality.
                Axis:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component composed of a motion system that provides linear or rotational motion for a piece of equipment.
                Door:
                  type: array
                  items:
                    type: object
                    description: Component composed of a mechanical mechanism or closure that can cover a physical access portal into a piece of equipment allowing or restricting access to other parts of the equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Environmental:
                  type: array
                  items:
                    type: object
                    description: 'Component that observes the surroundings of another Component. Note: Environmental SHOULD be organized by Auxillaries, Systems or Parts depending on the relationship to the Component.'
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Path:
                  type: array
                  items:
                    type: object
                    description: Component that organizes an independent operation or function within a Controller.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Power:
                  type: array
                  items:
                    type: object
                    description: Power was DEPRECATED in MTConnect Version 1.1 and was replaced by Availability data item type.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Resource:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component composed of material or personnel involved in a manufacturing process.
                Sensor:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Component that responds to a physical stimulus and transmits a resulting impulse or value from a sensing unit.
                System:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component that is permanently integrated into the piece of equipment.
                Structure:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Component composed of part(s) comprising the rigid bodies of the piece of equipment.
                Process:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component composed of a manufacturing process being executed on a piece of equipment.
                Adapter:
                  type: array
                  items:
                    type: object
                    description: Component that provides information about the data source for an MTConnect Agent.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Part:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - type: object
                      description: Abstract Component composed of a part being processed by a piece of equipment.
                Lock:
                  type: array
                  items:
                    type: object
                    description: Component that physically prohibits a Device or Component from opening or operating.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Chuck:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a mechanism that holds a part or stock material in place.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Fan:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that produces a current of air.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Spreader:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that flattens or spreading materials.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Pulley:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a mechanism or wheel that turns in a frame or block and serves to change the direction of or to transmit force.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                TransferPot:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that is a Pot for a tool that is awaiting transfer from a ToolMagazine to spindle or Turret.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                PowerSupply:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that provides power to electric mechanisms.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Drain:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that allows material to flow for the purpose of drainage from, for example, a vessel or tank.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Ballscrew:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a mechanical structure that transforms rotary motion into linear motion.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Compressor:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a pump or other mechanism that reduces volume and increases pressure of gases in order to condense the gases to drive pneumatically powered pieces of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Chute:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of an inclined channel that conveys material.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Switch:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that turns on or off an electric current or makes or breaks a circuit.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Tensioner:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that provides or applies a stretch or strain to another mechanism.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Water:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of H_2 O.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Wire:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a string like piece or filament of relatively rigid or flexible material provided in a variety of diameters.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                SensingElement:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that provides a signal or measured value.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                CoolingTower:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a heat exchange system that uses a fluid to transfer heat to the atmosphere.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                RemovalPot:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that is a Pot for a tool that has to be removed from a ToolMagazine or Turret to a location outside of the piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Gripper:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that holds a part, stock material, or any other item in place.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                StagingPot:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that is a Pot for a tool that is awaiting transfer to a ToolMagazine or Turret from outside of the piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Brake:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that slows or stops a moving object by the absorption or transfer of the energy of momentum, usually by means of friction, electrical force, or magnetic force.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Station:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a storage or mounting location for a tool associated with a Turret, GangToolBar, or ToolRack.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Hopper:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a chamber or bin in which materials are stored temporarily, typically being filled through the top and dispensed through the bottom.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Belt:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of an endless flexible band that transmits motion for a piece of equipment or conveys materials and objects.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                TransferArm:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that physically moves a tool from one location to another.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Reel:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a rotary storage unit for material.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Filter:
                  type: array
                  items:
                    $ref: '#/$defs/Filter'
                ReturnPot:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that is a Pot for a tool that has been removed from spindle or Turret and awaiting for return to a ToolMagazine.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Chain:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of interconnected series of objects that band together and are used to transmit motion for a piece of equipment or to convey materials and objects.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Amplifier:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of an electronic component or circuit that amplifies power, electric current, or voltage.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Vat:
                  type: array
                  items:
                    type: object
                    description: Leaf Component generally composed of an open container.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                ExpiredPot:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that is a Pot for a tool that is no longer usable for removal from a ToolMagazine or Turret.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Oil:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a viscous liquid.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Table:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a surface for holding an object or material.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Chopper:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that breaks material into smaller pieces.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Valve:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that halts or controls the flow of a liquid, gas, or other material through a passage, pipe, inlet, or outlet.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Pot:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of a tool storage location associated with a ToolMagazine or AutomaticToolChanger.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Transformer:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that transforms electric energy from a source to a secondary circuit.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                ExposureUnit:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that emits a type of radiation.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Tank:
                  type: array
                  items:
                    type: object
                    description: Leaf Component generally composed of an enclosed container.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Encoder:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that measures position.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                StorageBattery:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of one or more cells in which chemical energy is converted into electricity and used as a source of power.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                CircuitBreaker:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that interrupts an electric circuit.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Motor:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that converts electrical, pneumatic, or hydraulic energy into mechanical energy.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                ExtrusionUnit:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that dispenses liquid or powered materials.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Galvanomotor:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of an electromechanical actuator that produces deflection of a beam of light or energy in response to electric current through its coil in a magnetic field.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Pump:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that raises, drives, exhausts, or compresses fluids or gases by means of a piston, plunger, or set of rotating vanes.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Clamp:
                  type: array
                  items:
                    type: object
                    description: Leaf Component that strengthens, support, or fastens objects in place.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                LinearPositionFeedback:
                  type: array
                  items:
                    type: object
                    description: 'Leaf Component that measures linear motion or position. DEPRECATION WARNING : May be deprecated in the future. Recommend using Encoder.'
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Workpiece:
                  type: array
                  items:
                    type: object
                    description: Leaf Component composed of an object or material on which a form of work is performed.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      hasComposition:
                        $ref: '#/$defs/Composition'
                      hasComponent:
                        $ref: '#/$defs/Component'
                    required:
                    - id
                    additionalProperties: false
                Structures:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Structure types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Interfaces:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Interface types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Auxiliaries:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Auxiliary types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Systems:
                  type: array
                  items:
                    type: object
                    description: Component that organizes System types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Adapters:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Adapter types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Resources:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Component'
                    - Components:
                        type: object
                        properties: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                Axes:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Axis types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Processes:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Process types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Parts:
                  type: array
                  items:
                    type: object
                    description: Component that organizes Part types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Requester:
                  type: array
                  items:
                    type: object
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Responder:
                  type: array
                  items:
                    type: object
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                BarFeederInterface:
                  type: array
                  items:
                    type: object
                    description: Interface that coordinates the operations between a bar feeder and another piece of equipment. Bar feeder is a piece of equipment that pushes bar stock (i.e., long pieces of material of various shapes) into an associated piece of equipment – most typically a lathe or turning center.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                MaterialHandlerInterface:
                  type: array
                  items:
                    type: object
                    description: 'Interface that coordinates the operations between a piece of equipment and another associated piece of equipment used to automatically handle various types of materials or services associated with the original piece of equipment. A material handler is a piece of equipment capable of providing any one, or more, of a variety of support services for another piece of equipment or a process like: Loading/unloading material or tooling Part inspection Testing Cleaning A robot is a common example of a material handler.'
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                DoorInterface:
                  type: array
                  items:
                    type: object
                    description: Interface that coordinates the operations between two pieces of equipment, one of which controls the operation of a door. The piece of equipment that is controlling the door MUST provide data item DoorState as part of the set of information provided.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                ChuckInterface:
                  type: array
                  items:
                    type: object
                    description: Interface that coordinates the operations between two pieces of equipment, one of which controls the operation of a chuck. The piece of equipment that is controlling the chuck MUST provide the data item ChuckState as part of the set of information provided.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Agent:
                  type: array
                  items:
                    type: object
                    description: Device composed of an MTConnect Agent and all its connected data sources.
                    properties:
                      hash:
                        type: string
                        description: Condensed message digest from a secure one-way hash function. FIPS PUB 180-4
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of an element or a piece of equipment.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the element.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                      mtconnectVersion:
                        type: string
                    required:
                    - id
                    - name
                    - uuid
                    additionalProperties: false
                Deposition:
                  type: array
                  items:
                    type: object
                    description: Auxiliary that manages the addition of material or state change of material being performed in an additive manufacturing process.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Loader:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Auxiliary'
                    - type: object
                      description: Auxiliary that provides movement and distribution of materials, parts, tooling, and other items to or from a piece of equipment.
                ToolingDelivery:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Auxiliary'
                    - type: object
                      description: Auxiliary that manages, positions, stores, and delivers tooling within a piece of equipment.
                WasteDisposal:
                  type: array
                  items:
                    type: object
                    description: Auxiliary that removes manufacturing byproducts from a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Electrode:
                  type: array
                  items:
                    type: object
                    description: Auxiliary that is used for many electrical discharge manufacturing processes like welding.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                CuttingTorch:
                  type: array
                  items:
                    type: object
                    description: Auxiliary that employs a concentrated flame to both sever materials through cutting and fuse them together in joining processes.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Linear:
                  type: array
                  items:
                    type: object
                    description: Axis that provides prismatic motion along a fixed axis.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Rotary:
                  type: array
                  items:
                    type: object
                    description: Axis that provides rotation about a fixed axis.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Spindle:
                  type: array
                  items:
                    type: object
                    description: Component that provides an axis of rotation for the purpose of rapidly rotating a part or a tool to provide sufficient surface speed for cutting operations. Spindle was DEPRECATED in MTConnect Version 1.1 and was replaced by RotaryMode.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Material:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Resource'
                    - type: object
                      description: Resource composed of material that is consumed or used by the piece of equipment for production of parts, materials, or other types of goods.
                Personnel:
                  type: array
                  items:
                    type: object
                    description: Resource composed of an individual or individuals who either control, support, or otherwise interface with a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Thermostat:
                  type: array
                  items:
                    type: object
                    description: Component composed of a sensor or an instrument that measures temperature. Thermostat was DEPRECATED in MTConnect Version 1.2 and was replaced by Temperature.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Vibration:
                  type: array
                  items:
                    type: object
                    description: Component composed of a sensor or an instrument that measures the amount and/or frequency of vibration within a system. Vibration was DEPRECATED in MTConnect Version 1.2 and was replaced by Displacement, Frequency etc.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Actuator:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/System'
                    - type: object
                      description: Component composed of a physical apparatus that moves or controls a mechanism or system.
                Controller:
                  type: array
                  items:
                    type: object
                    description: System that provides regulation or management of a system or component. ISO 16484-5:2017
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Coolant:
                  type: array
                  items:
                    type: object
                    description: System that provides distribution and management of fluids that remove heat from a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Dielectric:
                  type: array
                  items:
                    type: object
                    description: System that manages a chemical mixture used in a manufacturing process being performed at that piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Electric:
                  type: array
                  items:
                    type: object
                    description: System composed of the main power supply for the piece of equipment that provides distribution of that power throughout the equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Enclosure:
                  type: array
                  items:
                    type: object
                    description: System composed of a structure that is used to contain or isolate a piece of equipment or area.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                EndEffector:
                  type: array
                  items:
                    type: object
                    description: System composed of functions that form the last link segment of a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Feeder:
                  type: array
                  items:
                    type: object
                    description: System that manages the delivery of materials within a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Lubrication:
                  type: array
                  items:
                    type: object
                    description: System that provides distribution and management of fluids used to lubricate portions of the piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                ProcessPower:
                  type: array
                  items:
                    type: object
                    description: System composed of a power source associated with a piece of equipment that supplies energy to the manufacturing process separate from the Electric system.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Protective:
                  type: array
                  items:
                    type: object
                    description: System that provides functions used to detect or prevent harm or damage to equipment or personnel.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Heating:
                  type: array
                  items:
                    type: object
                    description: System that delivers controlled amounts of heat to achieve a target temperature at a specified heating rate.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Vacuum:
                  type: array
                  items:
                    type: object
                    description: System that evacuates gases and liquids from an enclosed and sealed space to a controlled negative pressure or a molecular density below the prevailing atmospheric level.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Cooling:
                  type: array
                  items:
                    type: object
                    description: System that extracts controlled amounts of heat to achieve a target temperature at a specified cooling rate.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Pressure:
                  type: array
                  items:
                    type: object
                    description: System that delivers compressed gas or fluid and controls the pressure and rate of pressure change to a desired target set-point.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                WorkEnvelope:
                  type: array
                  items:
                    type: object
                    description: System composed of the physical process execution space within a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                AirHandler:
                  type: array
                  items:
                    type: object
                    description: System that circulates air or regulates airflow without altering temperature or humidity.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                ToolHolder:
                  type: array
                  items:
                    type: object
                    description: System that securely interfaces a Component with a Device
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                PinTool:
                  type: array
                  items:
                    type: object
                    description: System composed of a tool that performs the work for a Friction Stir Welding process
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Link:
                  type: array
                  items:
                    type: object
                    description: Structure that provides a connection between Component entities.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                ProcessOccurrence:
                  type: array
                  items:
                    type: object
                    description: Process that takes place at a specific place and time, such as a specific instance of part-milling occurring at a specific timestamp.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                PartOccurrence:
                  type: array
                  items:
                    allOf:
                    - $ref: '#/$defs/Part'
                    - type: object
                      description: Part that exists at a specific place and time, such as a specific instance of a bracket at a specific timestamp.
                Materials:
                  type: array
                  items:
                    type: object
                    description: Resources that organizes Material types.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                BarFeeder:
                  type: array
                  items:
                    type: object
                    description: Loader that delivers bar stock to a piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                GangToolBar:
                  type: array
                  items:
                    type: object
                    description: ToolingDelivery composed of a tool mounting mechanism that holds any number of tools.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                AutomaticToolChanger:
                  type: array
                  items:
                    type: object
                    description: ToolingDelivery composed of a tool delivery mechanism that moves tools between a ToolMagazine and a spindle a Turret.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                ToolMagazine:
                  type: array
                  items:
                    type: object
                    description: ToolingDelivery composed of a tool storage mechanism that holds any number of tools.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                ToolRack:
                  type: array
                  items:
                    type: object
                    description: ToolingDelivery composed of a linear or matrixed tool storage mechanism that holds any number of tools.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Turret:
                  type: array
                  items:
                    type: object
                    description: ToolingDelivery composed of a tool mounting mechanism that holds any number of tools.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Stock:
                  type: array
                  items:
                    type: object
                    description: Material that is used in a manufacturing process and to which work is applied in a machine or piece of equipment to produce parts.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Hydraulic:
                  type: array
                  items:
                    type: object
                    description: System that provides movement and distribution of pressurized liquid throughout the piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                Pneumatic:
                  type: array
                  items:
                    type: object
                    description: System that uses compressed gasses to actuate components or do work within the piece of equipment.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
                FeatureOccurrence:
                  type: array
                  items:
                    type: object
                    description: Component that provides information related to an individual feature.
                    properties:
                      hash:
                        type: string
                      id:
                        type: string
                        description: Unique identifier for the Component.
                      name:
                        type: string
                        description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                      nativeName:
                        type: string
                        description: Common name associated with Component.
                      sampleInterval:
                        type: number
                        description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                      uuid:
                        type: string
                        description: Universally unique identifier for the Component.
                      Description:
                        $ref: '#/$defs/Description'
                      Configuration:
                        $ref: '#/$defs/Configuration'
                      coordinateSystemIdRef:
                        type: string
                        description: Specifies the CoordinateSystem for this Component and its children.
                      Compositions:
                        type: object
                        properties:
                          Composition: {}
                        additionalProperties: false
                      Components:
                        type: object
                        properties:
                          Interface: {}
                          Device: {}
                          Auxiliary: {}
                          Axis: {}
                          Door: {}
                          Environmental: {}
                          Path: {}
                          Power: {}
                          Resource: {}
                          Sensor: {}
                          System: {}
                          Structure: {}
                          Process: {}
                          Adapter: {}
                          Part: {}
                          Lock: {}
                          Chuck: {}
                          Fan: {}
                          Spreader: {}
                          Pulley: {}
                          TransferPot: {}
                          PowerSupply: {}
                          Drain: {}
                          Ballscrew: {}
                          Compressor: {}
                          Chute: {}
                          Switch: {}
                          Tensioner: {}
                          Water: {}
                          Wire: {}
                          SensingElement: {}
                          CoolingTower: {}
                          RemovalPot: {}
                          Gripper: {}
                          StagingPot: {}
                          Brake: {}
                          Station: {}
                          Hopper: {}
                          Belt: {}
                          TransferArm: {}
                          Reel: {}
                          Filter: {}
                          ReturnPot: {}
                          Chain: {}
                          Amplifier: {}
                          Vat: {}
                          ExpiredPot: {}
                          Oil: {}
                          Table: {}
                          Chopper: {}
                          Valve: {}
                          Pot: {}
                          Transformer: {}
                          ExposureUnit: {}
                          Tank: {}
                          Encoder: {}
                          StorageBattery: {}
                          CircuitBreaker: {}
                          Motor: {}
                          ExtrusionUnit: {}
                          Galvanomotor: {}
                          Pump: {}
                          Clamp: {}
                          LinearPositionFeedback: {}
                          Workpiece: {}
                          Structures: {}
                          Interfaces: {}
                          Auxiliaries: {}
                          Systems: {}
                          Adapters: {}
                          Resources: {}
                          Axes: {}
                          Processes: {}
                          Parts: {}
                          Requester: {}
                          Responder: {}
                          BarFeederInterface: {}
                          MaterialHandlerInterface: {}
                          DoorInterface: {}
                          ChuckInterface: {}
                          Agent: {}
                          Deposition: {}
                          Loader: {}
                          ToolingDelivery: {}
                          WasteDisposal: {}
                          Electrode: {}
                          CuttingTorch: {}
                          Linear: {}
                          Rotary: {}
                          Spindle: {}
                          Material: {}
                          Personnel: {}
                          Thermostat: {}
                          Vibration: {}
                          Actuator: {}
                          Controller: {}
                          Coolant: {}
                          Dielectric: {}
                          Electric: {}
                          Enclosure: {}
                          EndEffector: {}
                          Feeder: {}
                          Lubrication: {}
                          ProcessPower: {}
                          Protective: {}
                          Heating: {}
                          Vacuum: {}
                          Cooling: {}
                          Pressure: {}
                          WorkEnvelope: {}
                          AirHandler: {}
                          ToolHolder: {}
                          PinTool: {}
                          Link: {}
                          ProcessOccurrence: {}
                          PartOccurrence: {}
                          Materials: {}
                          BarFeeder: {}
                          GangToolBar: {}
                          AutomaticToolChanger: {}
                          ToolMagazine: {}
                          ToolRack: {}
                          Turret: {}
                          Stock: {}
                          Hydraulic: {}
                          Pneumatic: {}
                          FeatureOccurrence: {}
                        patternProperties:
                          ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                            type: array
                            items:
                              $ref: '#/$defs/Component'
                        additionalProperties: false
                      DataItems:
                        type: object
                        properties:
                          DataItem: {}
                        additionalProperties: false
                    required:
                    - id
                    additionalProperties: false
              patternProperties:
                ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                  type: array
                  items: {}
              additionalProperties: false
            DataItems:
              type: object
              properties:
                DataItem:
                  type: array
                  items:
                    type: object
                    description: Information reported about a piece of equipment.
                    properties:
                      category:
                        $ref: '#/$defs/CategoryEnum'
                        description: Specifies the kind of information provided by a data item.
                      compositionId:
                        type: string
                        description: Identifier attribute of the Composition that the reported data is most closely associated.
                      discrete:
                        type: boolean
                        description: Indication signifying whether each value reported for the Observation is significant and whether duplicate values are to be suppressed. If a value is not defined for DataItem::discrete, the default value MUST be false.
                        default: false
                      id:
                        type: string
                        description: Unique identifier for this data item.
                      name:
                        type: string
                        description: Name of the data item.
                      nativeScale:
                        type: integer
                        description: Used to convert the reported value to represent the original measured value.
                      nativeUnits:
                        type: string
                        description: Native units of measurement for the reported value of the data item.
                      sampleRate:
                        type: number
                        description: Rate at which successive samples of a data item are recorded by a piece of equipment.
                      significantDigits:
                        type: integer
                        description: Number of significant digits in the reported value.
                      statistic:
                        $ref: '#/$defs/StatisticEnum'
                        description: Type of statistical calculation performed on a series of data samples to provide the reported data value.
                      subType:
                        $ref: '#/$defs/DataItemSubTypeEnum'
                        description: Sub-categorization of the DataItem::type.
                      type:
                        $ref: '#/$defs/DataItemTypeEnum'
                        description: Type of data being measured. See DataItem Types.
                      units:
                        $ref: '#/$defs/UnitEnum'
                        description: Unit of measurement for the reported value of the data item.
                      representation:
                        $ref: '#/$defs/RepresentationEnum'
                        description: Description of a means to interpret data consisting of multiple data points or samples reported as a single value. If DataItem::representation is not specified, it MUST be determined to be VALUE.
                      Source:
                        $ref: '#/$defs/Source'
                      Constraints:
                        $ref: '#/$defs/Constraints'
                      InitialValue:
                        $ref: '#/$defs/InitialValue'
                      ResetTrigger:
                        $ref: '#/$defs/ResetTrigger'
                      Definition:
                        $ref: '#/$defs/Definition'
                      coordinateSystemIdRef:
                        type: string
                        description: Associated CoordinateSystem context for the DataItem.
                      Filters:
                        type: object
                        properties:
                          Filter: {}
                        additionalProperties: false
                      Relationships:
                        type: object
                        additionalProperties:
                          type: array
                          items:
                            $ref: '#/$defs/AbstractDataItemRelationship'
                    required:
                    - category
                    - id
                    - type
              additionalProperties: false
            hasComposition:
              type: object
              description: Functional part of a piece of equipment contained within a Component.
              properties:
                Description:
                  $ref: '#/$defs/Description'
                Configuration:
                  $ref: '#/$defs/Configuration'
                id:
                  type: string
                  description: Unique identifier for the Composition element.
                type:
                  $ref: '#/$defs/CompositionTypeEnum'
                  description: Type of Composition.
                name:
                  type: string
                  description: Name of the Composition element.
                uuid:
                  type: string
                  description: Universally unique identifier for the Composition.
              required:
              - id
              - type
              additionalProperties: false
            hasComponent:
              type: object
              description: Logical or physical entity that provides a capability.
              properties:
                hash:
                  type: string
                id:
                  type: string
                  description: Unique identifier for the Component.
                name:
                  type: string
                  description: Name of the Component. When provided, Component::name MUST be unique for all child Component entities of a parent Component.
                nativeName:
                  type: string
                  description: Common name associated with Component.
                sampleInterval:
                  type: number
                  description: Interval in milliseconds between the completion of the reading of the data associated with the Component until the beginning of the next sampling of that data. This information may be used by client software applications to understand how often information from a Component is expected to be refreshed. The refresh rate for data from all child Component entities will be the same as for the parent Component element unless specifically overridden by another Component::sampleInterval provided for the child Component.
                uuid:
                  type: string
                  description: Universally unique identifier for the Component.
                Description:
                  $ref: '#/$defs/Description'
                Configuration:
                  $ref: '#/$defs/Configuration'
                coordinateSystemIdRef:
                  type: string
                  description: Specifies the CoordinateSystem for this Component and its children.
                Compositions:
                  type: object
                  properties:
                    Composition:
                      type: array
                      items: {}
                  additionalProperties: false
                Components:
                  type: object
                  properties:
                    Interface:
                      type: array
                      items: {}
                    Device:
                      type: array
                      items: {}
                    Auxiliary:
                      type: array
                      items: {}
                    Axis:
                      type: array
                      items: {}
                    Door:
                      type: array
                      items: {}
                    Environmental:
                      type: array
                      items: {}
                    Path:
                      type: array
                      items: {}
                    Power:
                      type: array
                      items: {}
                    Resource:
                      type: array
                      items: {}
                    Sensor:
                      type: array
                      items: {}
                    System:
                      type: array
                      items: {}
                    Structure:
                      type: array
                      items: {}
                    Process:
                      type: array
                      items: {}
                    Adapter:
                      type: array
                      items: {}
                    Part:
                      type: array
                      items: {}
                    Lock:
                      type: array
                      items: {}
                    Chuck:
                      type: array
                      items: {}
                    Fan:
                      type: array
                      items: {}
                    Spreader:
                      type: array
                      items: {}
                    Pulley:
                      type: array
                      items: {}
                    TransferPot:
                      type: array
                      items: {}
                    PowerSupply:
                      type: array
                      items: {}
                    Drain:
                      type: array
                      items: {}
                    Ballscrew:
                      type: array
                      items: {}
                    Compressor:
                      type: array
                      items: {}
                    Chute:
                      type: array
                      items: {}
                    Switch:
                      type: array
                      items: {}
                    Tensioner:
                      type: array
                      items: {}
                    Water:
                      type: array
                      items: {}
                    Wire:
                      type: array
                      items: {}
                    SensingElement:
                      type: array
                      items: {}
                    CoolingTower:
                      type: array
                      items: {}
                    RemovalPot:
                      type: array
                      items: {}
                    Gripper:
                      type: array
                      items: {}
                    StagingPot:
                      type: array
                      items: {}
                    Brake:
                      type: array
                      items: {}
                    Station:
                      type: array
                      items: {}
                    Hopper:
                      type: array
                      items: {}
                    Belt:
                      type: array
                      items: {}
                    TransferArm:
                      type: array
                      items: {}
                    Reel:
                      type: array
                      items: {}
                    Filter:
                      type: array
                      items: {}
                    ReturnPot:
                      type: array
                      items: {}
                    Chain:
                      type: array
                      items: {}
                    Amplifier:
                      type: array
                      items: {}
                    Vat:
                      type: array
                      items: {}
                    ExpiredPot:
                      type: array
                      items: {}
                    Oil:
                      type: array
                      items: {}
                    Table:
                      type: array
                      items: {}
                    Chopper:
                      type: array
                      items: {}
                    Valve:
                      type: array
                      items: {}
                    Pot:
                      type: array
                      items: {}
                    Transformer:
                      type: array
                      items: {}
                    ExposureUnit:
                      type: array
                      items: {}
                    Tank:
                      type: array
                      items: {}
                    Encoder:
                      type: array
                      items: {}
                    StorageBattery:
                      type: array
                      items: {}
                    CircuitBreaker:
                      type: array
                      items: {}
                    Motor:
                      type: array
                      items: {}
                    ExtrusionUnit:
                      type: array
                      items: {}
                    Galvanomotor:
                      type: array
                      items: {}
                    Pump:
                      type: array
                      items: {}
                    Clamp:
                      type: array
                      items: {}
                    LinearPositionFeedback:
                      type: array
                      items: {}
                    Workpiece:
                      type: array
                      items: {}
                    Structures:
                      type: array
                      items: {}
                    Interfaces:
                      type: array
                      items: {}
                    Auxiliaries:
                      type: array
                      items: {}
                    Systems:
                      type: array
                      items: {}
                    Adapters:
                      type: array
                      items: {}
                    Resources:
                      type: array
                      items: {}
                    Axes:
                      type: array
                      items: {}
                    Processes:
                      type: array
                      items: {}
                    Parts:
                      type: array
                      items: {}
                    Requester:
                      type: array
                      items: {}
                    Responder:
                      type: array
                      items: {}
                    BarFeederInterface:
                      type: array
                      items: {}
                    MaterialHandlerInterface:
                      type: array
                      items: {}
                    DoorInterface:
                      type: array
                      items: {}
                    ChuckInterface:
                      type: array
                      items: {}
                    Agent:
                      type: array
                      items: {}
                    Deposition:
                      type: array
                      items: {}
                    Loader:
                      type: array
                      items: {}
                    ToolingDelivery:
                      type: array
                      items: {}
                    WasteDisposal:
                      type: array
                      items: {}
                    Electrode:
                      type: array
                      items: {}
                    CuttingTorch:
                      type: array
                      items: {}
                    Linear:
                      type: array
                      items: {}
                    Rotary:
                      type: array
                      items: {}
                    Spindle:
                      type: array
                      items: {}
                    Material:
                      type: array
                      items: {}
                    Personnel:
                      type: array
                      items: {}
                    Thermostat:
                      type: array
                      items: {}
                    Vibration:
                      type: array
                      items: {}
                    Actuator:
                      type: array
                      items: {}
                    Controller:
                      type: array
                      items: {}
                    Coolant:
                      type: array
                      items: {}
                    Dielectric:
                      type: array
                      items: {}
                    Electric:
                      type: array
                      items: {}
                    Enclosure:
                      type: array
                      items: {}
                    EndEffector:
                      type: array
                      items: {}
                    Feeder:
                      type: array
                      items: {}
                    Lubrication:
                      type: array
                      items: {}
                    ProcessPower:
                      type: array
                      items: {}
                    Protective:
                      type: array
                      items: {}
                    Heating:
                      type: array
                      items: {}
                    Vacuum:
                      type: array
                      items: {}
                    Cooling:
                      type: array
                      items: {}
                    Pressure:
                      type: array
                      items: {}
                    WorkEnvelope:
                      type: array
                      items: {}
                    AirHandler:
                      type: array
                      items: {}
                    ToolHolder:
                      type: array
                      items: {}
                    PinTool:
                      type: array
                      items: {}
                    Link:
                      type: array
                      items: {}
                    ProcessOccurrence:
                      type: array
                      items: {}
                    PartOccurrence:
                      type: array
                      items: {}
                    Materials:
                      type: array
                      items: {}
                    BarFeeder:
                      type: array
                      items: {}
                    GangToolBar:
                      type: array
                      items: {}
                    AutomaticToolChanger:
                      type: array
                      items: {}
                    ToolMagazine:
                      type: array
                      items: {}
                    ToolRack:
                      type: array
                      items: {}
                    Turret:
                      type: array
                      items: {}
                    Stock:
                      type: array
                      items: {}
                    Hydraulic:
                      type: array
                      items: {}
                    Pneumatic:
                      type: array
                      items: {}
                    FeatureOccurrence:
                      type: array
                      items: {}
                  patternProperties:
                    ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                      type: array
                      items:
                        $ref: '#/$defs/Component'
                  additionalProperties: false
                DataItems:
                  type: object
                  properties:
                    DataItem:
                      type: array
                      items: {}
                  additionalProperties: false
              required:
              - id
          required:
          - id
          additionalProperties: false
      additionalProperties: false
    InitialValue:
      type: object
      description: Starting value for a DataItem as well as the value to be set for the DataItem after a reset event.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasInitialValue
      properties:
        value:
          type: string
      required:
      - value
      additionalProperties: false
    ResetTrigger:
      type: object
      description: Type of event that may cause a reset to occur.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasResetTrigger
      properties:
        value:
          oneOf:
          - type: string
            enum:
            - ACTION_COMPLETE
            - ANNUAL
            - DAY
            - LIFE
            - MAINTENANCE
            - MONTH
            - POWER_ON
            - SHIFT
            - WEEK
          - type: string
            pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
          description: Type of ResetTrigger.
      required:
      - value
      additionalProperties: false
    Definition:
      type: object
      description: Defines the meaning of Entry and Cell entities when the associated DataItem::representation is either DATA_SET or TABLE.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasDefinition
      properties:
        Description:
          type: string
          description: Textual description for Definition.
        CellDefinitions:
          type: object
          properties:
            CellDefinition:
              type: array
              items:
                type: object
                description: Semantic definition of a Cell.
                properties:
                  units:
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
                    description: Same as DataItem::units. See Value Properties of DataItem.
                  key:
                    type: string
                    description: Unique identification of the Cell in the Definition. The description applies to all Cell observations having this CellDefinition::key.
                  type:
                    type: string
                    description: Same as DataItem::type. See DataItem Types.
                  subType:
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
                    description: Same as DataItem::subType. See DataItem.
                  keyType:
                    type: string
                    description: DataItem::type that defines the meaning of CellDefinition::key.
                  Description:
                    type: string
                    description: Textual description for CellDefinition.
                additionalProperties: false
          additionalProperties: false
        EntryDefinitions:
          type: object
          properties:
            EntryDefinition:
              type: array
              items:
                type: object
                description: Semantic definition of an Entry.
                properties:
                  key:
                    type: string
                    description: Unique identification of the Entry in the Definition. The description applies to all Entry observations having this EntryDefinition::key.
                  units:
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
                    description: Same as DataItem::units. See Value Properties of DataItem.
                  type:
                    type: string
                    description: Same as DataItem::type. See DataItem Types.
                  subType:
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
                    description: Same as DataItem::subType. See DataItem.
                  keyType:
                    type: string
                    description: DataItem::type that defines the meaning of EntryDefinition::key.
                  Description:
                    type: string
                    description: Textual description for EntryDefinition.
                  CellDefinitions:
                    type: object
                    properties:
                      CellDefinition: {}
                    additionalProperties: false
                additionalProperties: false
          additionalProperties: false
      additionalProperties: false
    coordinateSystemIdRef:
      description: Associated CoordinateSystem context for the DataItem.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#coordinateSystemIdRef
      type: string
    Filters:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasFilter.
      type: object
      properties:
        Filter:
          type: array
          items:
            type: object
            properties:
              value: {}
              type:
                oneOf:
                - type: string
                  enum:
                  - MINIMUM_DELTA
                  - PERIOD
                - type: string
                  pattern: ^x:[A-Z_][A-Z0-9_]*$
            unevaluatedProperties: false
      additionalProperties: false
    Relationships:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#hasRelationship.
      type: object
      additionalProperties:
        type: array
        items:
          type: object
          description: Association between a DataItem and another entity.
          properties:
            idRef:
              type: string
              description: Reference to the related entity's id.
            name:
              type: string
              description: Descriptive name associated with this AbstractDataItemRelationship.
          required:
          - idRef
    isDataItemOf:
      type: string
      format: uri
      description: Component or Device that this DataItem belongs to (in MTConnect documents, the element that contains it in its DataItems). Reference to a Component or Device entity.
      x-ngsi:
        type: Relationship
        model: https://model.mtconnect.org/Version2.8/DeviceInformationModel/DataItems/DataItem/#isDataItemOf
  type: object
  description: Information reported about a piece of equipment. (MTConnect 2.8, SysML model class DataItem; JSON Schema MTConnectDevices_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)
  required:
  - id
  - type
  - category
  - mtconnectId
  - dataItemType
  x-version: 0.0.1
  x-model-tags: MTConnect,Manufacturing,MachineTool,Industry40,DataItem
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/DataItem/schema.json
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

#### DataItem NGSI-v2 key-values Example

Here is an example of a DataItem in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "DataItem",
  "mtconnectId": "Xact",
  "name": "Xact",
  "category": "SAMPLE",
  "dataItemType": "POSITION",
  "subType": "ACTUAL",
  "units": "MILLIMETER",
  "nativeUnits": "MILLIMETER",
  "significantDigits": 4,
  "representation": "VALUE",
  "coordinateSystemIdRef": "machine",
  "Filters": {
    "Filter": [
      {
        "type": "MINIMUM_DELTA",
        "value": 0.001
      }
    ]
  },
  "isDataItemOf": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
}
```

</details>

#### DataItem NGSI-v2 normalized Example

Here is an example of a DataItem in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "DataItem",
  "mtconnectId": {
    "type": "Text",
    "value": "Xact"
  },
  "name": {
    "type": "Text",
    "value": "Xact"
  },
  "category": {
    "type": "Text",
    "value": "SAMPLE"
  },
  "dataItemType": {
    "type": "Text",
    "value": "POSITION"
  },
  "subType": {
    "type": "Text",
    "value": "ACTUAL"
  },
  "units": {
    "type": "Text",
    "value": "MILLIMETER"
  },
  "nativeUnits": {
    "type": "Text",
    "value": "MILLIMETER"
  },
  "significantDigits": {
    "type": "Number",
    "value": 4
  },
  "representation": {
    "type": "Text",
    "value": "VALUE"
  },
  "coordinateSystemIdRef": {
    "type": "Text",
    "value": "machine"
  },
  "Filters": {
    "type": "StructuredValue",
    "value": {
      "Filter": [
        {
          "type": "MINIMUM_DELTA",
          "value": 0.001
        }
      ]
    }
  },
  "isDataItemOf": {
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

#### DataItem NGSI-LD key-values Example

Here is an example of a DataItem in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "DataItem",
  "mtconnectId": "Xact",
  "name": "Xact",
  "category": "SAMPLE",
  "dataItemType": "POSITION",
  "subType": "ACTUAL",
  "units": "MILLIMETER",
  "nativeUnits": "MILLIMETER",
  "significantDigits": 4,
  "representation": "VALUE",
  "coordinateSystemIdRef": "machine",
  "Filters": {
    "Filter": [
      {
        "type": "MINIMUM_DELTA",
        "value": 0.001
      }
    ]
  },
  "isDataItemOf": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/DataItem/context.jsonld"
  ]
}
```

</details>

#### DataItem NGSI-LD normalized Example

Here is an example of a DataItem in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataItem:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:Xact",
  "type": "DataItem",
  "mtconnectId": {
    "type": "Property",
    "value": "Xact"
  },
  "name": {
    "type": "Property",
    "value": "Xact"
  },
  "category": {
    "type": "Property",
    "value": "SAMPLE"
  },
  "dataItemType": {
    "type": "Property",
    "value": "POSITION"
  },
  "subType": {
    "type": "Property",
    "value": "ACTUAL"
  },
  "units": {
    "type": "Property",
    "value": "MILLIMETER"
  },
  "nativeUnits": {
    "type": "Property",
    "value": "MILLIMETER"
  },
  "significantDigits": {
    "type": "Property",
    "value": 4
  },
  "representation": {
    "type": "Property",
    "value": "VALUE"
  },
  "coordinateSystemIdRef": {
    "type": "Property",
    "value": "machine"
  },
  "Filters": {
    "type": "Property",
    "value": {
      "Filter": [
        {
          "type": "MINIMUM_DELTA",
          "value": 0.001
        }
      ]
    }
  },
  "isDataItemOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Component:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701:x"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/DataItem/context.jsonld"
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
