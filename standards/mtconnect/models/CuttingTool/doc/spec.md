<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: CuttingTool
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Asset that physically removes the material from the workpiece by shear deformation. (MTConnect 2.8, SysML model class CuttingTool; JSON Schema MTConnectAssets_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity, urn:ngsi-ld:CuttingTool:&lt;...&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'CuttingTool'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `assetId[string]`: Unique identifier for an Asset. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#assetId](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#assetId)
- `deviceUuid[string]`: Associated piece of equipment's UUID that supplied the Asset's data. It references to Device::uuid defined in Device Information Model. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#deviceUuid](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#deviceUuid)
- `removed[boolean]`: Indicator that the Asset has been removed from the piece of equipment. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#removed](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#removed)
- `timestamp[date-time]`: Time the Asset data was last modified. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#timestamp](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#timestamp)
- `hash[string]`: Condensed message digest from a secure one-way hash function. FIPS PUB 180-4. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hash](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hash)
- `Description[string]`: Textual description for Asset. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#Description](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#Description)
- `model[string]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#model.](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#model.)
- `serialNumber[string]`: Unique identifier for this assembly. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#serialNumber](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#serialNumber)
- `station[string]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#station.](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#station.)
- `toolId[string]`: Identifier for a class of cutting tools. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#toolId](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#toolId)
- `CuttingToolLifeCycle[object]`: Data regarding the application or use of the tool. This data is provided by various pieces of equipment (i.e. machine tool, presetter) and statistical process control applications. Life cycle data will not remain static, but will change periodically when a tool is used or measured. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolLifeCycle](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolLifeCycle)
  - `CutterStatus[object]`
  - `CuttingItems[object]`: CuttingItems groups one or more CuttingItem entities. See CuttingItem and Cutting Item for more detail.
  - `ConnectionCodeMachineSide[string]`: Identifier for the capability to connect any component of the cutting tool together, except Assembly Items, on the machine side. Code: CCMS
  - `ProgramToolGroup[string]`: Tool group this tool is assigned in the part program.
  - `ProgramToolNumber[string]`: Number of the tool as referenced in the part program.
  - `ProcessFeedRate[object]`: Constrained process feed rate for the tool in mm/s. The ProcessFeedRate::value MAY contain the nominal process target feed rate if available. If ProcessFeedRate is provided, at least one value of ProcessFeedRate::maximum, ProcessFeedRate::nominal, or ProcessFeedRate::minimum MUST be specified.
  - `ToolLife[array]`
  - `ProcessSpindleSpeed[object]`: Constrained process spindle speed for the tool in revolutions/minute. The ProcessSpindleSpeed::value MAY contain the nominal process target spindle speed if available. If ProcessSpindleSpeed is provided, at least one value of ProcessSpindleSpeed::maximum, ProcessSpindleSpeed::nominal, or ProcessSpindleSpeed::minimum MUST be specified.
  - `ReconditionCount[object]`: Number of times the cutter has been reconditioned.
  - `Location[object]`: Location of the pot or spindle the cutting tool currently resides in. If Location::negativeOverlap or Location::positiveOverlap is provided, the tool reserves additional locations on either side, otherwise if they are not given, no additional locations are required for this tool. If the pot occupies the first or last location, a rollover to the beginning or the end of the indexable values may occur. For example, if there are 64 pots and the tool is in pot 64 with a Location::positiveOverlap of 1, the first pot MAY be occupied as well.
  - `Measurements[object]`
- `CuttingToolArchetypeReference[object]`: Reference information about the Asset::assetId and/or the URL of the data source of CuttingToolArchetype. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolArchetypeReference](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolArchetypeReference)
  - `source[string]`: URL of the CuttingToolArchetype information model.
  - `value[string]`: AssetId of the related CuttingToolArchetype.
- `CuttingToolDefinition[object]`: Detailed structure of the cutting tool which is static during its lifecycle. ISO 13399. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolDefinition](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolDefinition)
  - `format[*]`: Identifies the expected representation of the enclosed data.
  - `value[array]`
- `manufacturers[array]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#manufacturers.](https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#manufacturers.)
- `isAssetOf[uri]`: Device that supplied the data of this Asset (the Device whose uuid is deviceUuid). Reference to a Device entity. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Asset/#isAssetOf](https://model.mtconnect.org/Version2.8/AssetInformationModel/Asset/#isAssetOf)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `assetId`
- `id`
- `serialNumber`
- `timestamp`
- `toolId`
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
CuttingTool:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity, urn:ngsi-ld:CuttingTool:<...>.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - CuttingTool
      description: NGSI-LD Entity type. It must be equal to 'CuttingTool'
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
    assetId:
      description: Unique identifier for an Asset.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#assetId
      type: string
    deviceUuid:
      description: Associated piece of equipment's UUID that supplied the Asset's data. It references to Device::uuid defined in Device Information Model.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#deviceUuid
      type: string
    removed:
      description: Indicator that the Asset has been removed from the piece of equipment.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#removed
      type: boolean
    timestamp:
      description: Time the Asset data was last modified.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#timestamp
      type: string
      format: date-time
    hash:
      description: Condensed message digest from a secure one-way hash function. FIPS PUB 180-4
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hash
      type: string
    Description:
      description: Textual description for Asset.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#Description
      type: string
    model:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#model.
      type: string
    serialNumber:
      description: Unique identifier for this assembly.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#serialNumber
      type: string
    station:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#station.
      type: string
    toolId:
      description: Identifier for a class of cutting tools.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#toolId
      type: string
    CuttingToolLifeCycle:
      type: object
      description: Data regarding the application or use of the tool. This data is provided by various pieces of equipment (i.e. machine tool, presetter) and statistical process control applications. Life cycle data will not remain static, but will change periodically when a tool is used or measured.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolLifeCycle
      properties:
        CutterStatus:
          type: object
          properties:
            Status:
              type: array
              items:
                type: object
                description: Status of the cutting tool.
                properties:
                  value:
                    oneOf:
                    - type: string
                      description: Enumeration for CutterStatus values.
                      enum:
                      - NEW
                      - AVAILABLE
                      - UNAVAILABLE
                      - ALLOCATED
                      - UNALLOCATED
                      - MEASURED
                      - RECONDITIONED
                      - USED
                      - EXPIRED
                      - BROKEN
                      - NOT_REGISTERED
                      - UNKNOWN
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Status value of the cutting tool.
                required:
                - value
                additionalProperties: false
          additionalProperties: false
        CuttingItems:
          type: object
          description: CuttingItems groups one or more CuttingItem entities. See CuttingItem and Cutting Item for more detail.
          properties:
            CuttingItem:
              type: array
              items:
                type: object
                description: Part of of the tool that physically removes the material from the workpiece by shear deformation.
                properties:
                  CutterStatus:
                    type: object
                    properties:
                      Status: {}
                    additionalProperties: false
                  Description:
                    type: string
                    description: Free-form description of the cutting item.
                  grade:
                    type: string
                    description: Material composition for this cutting item.
                  indices:
                    type: string
                  itemId:
                    type: string
                    description: Manufacturer identifier of this cutting item.
                  Locus:
                    type: string
                    description: 'Free form description of the location on the cutting tool. For clarity, the words FLUTE, INSERT, and CARTRIDGE SHOULD be used to assist in noting the location of a CuttingItem. CuttingItem::Locus MAY be any free form string, but SHOULD adhere to the following rules: The location numbering SHOULD start at the furthest CuttingItem and work it’s way back to the CuttingItem closest to the gauge line. Flutes SHOULD be identified as such using the word FLUTE:. For example: FLUTE: 1, INSERT: 2 - would indicate the first flute and the second furthest insert from the end of the tool on that flute. * Other designations such as CARTRIDGE MAY be included, but should be identified using upper case and followed by a colon (:).'
                  ProgramToolGroup:
                    type: string
                    description: Tool group this item is assigned in the part program.
                  ItemLife:
                    type: array
                    items:
                      $ref: '#/$defs/ItemLife'
                    description: The tool life measured in tool wear.
                  Measurements:
                    type: object
                    properties:
                      FunctionalLength: {}
                      CuttingReferencePoint: {}
                      CuttingEdgeLength: {}
                      DriveAngle: {}
                      FlangeDiameter: {}
                      FunctionalWidth: {}
                      IncribedCircleDiameter: {}
                      PointAngle: {}
                      ToolCuttingEdgeAngle: {}
                      ToolLeadAngle: {}
                      ToolOrientation: {}
                      StepDiameterLength: {}
                      StepIncludedAngle: {}
                      WiperEdgeLength: {}
                      CuttingDiameter: {}
                      CuttingHeight: {}
                      CornerRadius: {}
                      Weight: {}
                      ChamferFlatLength: {}
                      ChamferWidth: {}
                      InsertWidth: {}
                      BodyDiameterMax: {}
                      BodyLengthMax: {}
                      DepthOfCutMax: {}
                      CuttingDiameterMax: {}
                      FlangeDiameterMax: {}
                      OverallToolLength: {}
                      ShankDiameter: {}
                      ShankHeight: {}
                      ShankLength: {}
                      UsableLengthMax: {}
                      ProtrudingLength: {}
                    patternProperties:
                      ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
                        type: array
                        items:
                          $ref: '#/$defs/ToolingMeasurement'
                    additionalProperties: false
                  manufacturers:
                    type: array
                    items:
                      type: string
                additionalProperties: false
            count:
              type: integer
              description: Number of CuttingItem organized by CuttingItems.
          required:
          - count
          additionalProperties: false
        ConnectionCodeMachineSide:
          type: string
          description: 'Identifier for the capability to connect any component of the cutting tool together, except Assembly Items, on the machine side. Code: CCMS'
        ProgramToolGroup:
          type: string
          description: Tool group this tool is assigned in the part program.
        ProgramToolNumber:
          type: string
          description: Number of the tool as referenced in the part program.
        ProcessFeedRate:
          type: object
          description: Constrained process feed rate for the tool in mm/s. The ProcessFeedRate::value MAY contain the nominal process target feed rate if available. If ProcessFeedRate is provided, at least one value of ProcessFeedRate::maximum, ProcessFeedRate::nominal, or ProcessFeedRate::minimum MUST be specified.
          properties:
            maximum:
              type: number
              description: Upper bound for the tool’s process target feedrate.
            minimum:
              type: number
              description: Lower bound for the tool's feedrate.
            nominal:
              type: number
              description: Nominal feedrate the tool is designed to operate at.
            value:
              type: number
          additionalProperties: false
        ToolLife:
          type: array
          items:
            type: object
            description: Cutting tool life as related to the assembly.
            properties:
              countDirection:
                oneOf:
                - type: string
                  description: Enumeration for countDirection types.
                  enum:
                  - UP
                  - DOWN
                - type: string
                  pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                description: Indicates if the tool life counts from zero to maximum or maximum to zero.
              initial:
                type: number
                description: Initial life of the tool when it is new.
              limit:
                type: number
                description: End of life limit for the tool.
              type:
                oneOf:
                - type: string
                  enum:
                  - MINUTES
                  - PART_COUNT
                  - WEAR
                - type: string
                  pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                description: Type of tool life being accumulated.
              warning:
                type: number
                description: Point at which a tool life warning will be raised.
              value:
                type: number
                description: Value of ToolLife.
            required:
            - countDirection
            - type
            - value
            additionalProperties: false
        ProcessSpindleSpeed:
          type: object
          description: Constrained process spindle speed for the tool in revolutions/minute. The ProcessSpindleSpeed::value MAY contain the nominal process target spindle speed if available. If ProcessSpindleSpeed is provided, at least one value of ProcessSpindleSpeed::maximum, ProcessSpindleSpeed::nominal, or ProcessSpindleSpeed::minimum MUST be specified.
          properties:
            maximum:
              type: number
              description: Upper bound for the tool’s target spindle speed.
            minimum:
              type: number
              description: Lower bound for the tools spindle speed.
            nominal:
              type: number
              description: Nominal speed the tool is designed to operate at.
            value:
              type: number
          additionalProperties: false
        ReconditionCount:
          type: object
          description: Number of times the cutter has been reconditioned.
          properties:
            maximumCount:
              type: integer
              description: Maximum number of times the tool may be reconditioned.
            value:
              type: integer
              description: ReconditionCount::value MUST be provided for CuttingTool::CuttingToolLifeCycle and MUST NOT be provided for the CuttingToolArchetype::CuttingToolLifeCycle.
          additionalProperties: false
        Location:
          type: object
          description: Location of the pot or spindle the cutting tool currently resides in. If Location::negativeOverlap or Location::positiveOverlap is provided, the tool reserves additional locations on either side, otherwise if they are not given, no additional locations are required for this tool. If the pot occupies the first or last location, a rollover to the beginning or the end of the indexable values may occur. For example, if there are 64 pots and the tool is in pot 64 with a Location::positiveOverlap of 1, the first pot MAY be occupied as well.
          properties:
            negativeOverlap:
              type: integer
              description: Number of locations at lower index values from this location.
            positiveOverlap:
              type: integer
              description: Number of locations at higher index value from this location.
            type:
              oneOf:
              - type: string
                description: Enumeration for Location types
                enum:
                - POT
                - STATION
                - CRIB
                - SPINDLE
                - TRANSFER_POT
                - RETURN_POT
                - STAGING_POT
                - REMOVAL_POT
                - EXPIRED_POT
                - END_EFFECTOR
              - type: string
                pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
              description: Type of location being identified. When a POT or STATION type is used, Location::valueMUST be a numeric value.
            turret:
              type: string
              description: Turret associated with a tool.
            toolMagazine:
              type: string
              description: Tool magazine associated with a tool.
            toolBar:
              type: string
              description: Tool bar associated with a tool.
            toolRack:
              type: string
              description: Tool rack associated with a tool.
            automaticToolChanger:
              type: string
              description: Automatic tool changer associated with a tool.
            value:
              type: string
          required:
          - type
          additionalProperties: false
        Measurements:
          type: object
          properties:
            FunctionalLength:
              type: array
              items:
                type: object
                description: Distance from the gauge plane or from the end of the shank of the cutting tool, if a gauge plane does not exist, to the cutting reference point determined by the main function of the tool. This measurement will be with reference to the cutting tool and MUST NOT exist without a cutting tool.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: LFx
                additionalProperties: false
            CuttingReferencePoint:
              type: array
              items:
                type: object
                description: Theoretical sharp point of the cutting tool from which the major functional dimensions are taken.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: CRP
                additionalProperties: false
            CuttingEdgeLength:
              type: array
              items:
                type: object
                description: Theoretical length of the cutting edge of a cutting item over sharp corners.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: L
                additionalProperties: false
            DriveAngle:
              type: array
              items:
                type: object
                description: Angle between the driving mechanism locator on a tool item and the main cutting edge.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: DEGREE
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: DRVA
                additionalProperties: false
            FlangeDiameter:
              type: array
              items:
                type: object
                description: Dimension between two parallel tangents on the outside edge of a flange.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: DF
                additionalProperties: false
            FunctionalWidth:
              type: array
              items:
                type: object
                description: Distance between the cutting reference point and the rear backing surface of a turning tool or the axis of a boring bar.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: WF
                additionalProperties: false
            IncribedCircleDiameter:
              type: array
              items:
                type: object
                description: Diameter of a circle to which all edges of a equilateral and round regular insert are tangential.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: IC
                additionalProperties: false
            PointAngle:
              type: array
              items:
                type: object
                description: Angle between the major cutting edge and the same cutting edge rotated by 180 degrees about the tool axis.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: DEGREE
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: SIG
                additionalProperties: false
            ToolCuttingEdgeAngle:
              type: array
              items:
                type: object
                description: Angle between the tool cutting edge plane and the tool feed plane measured in a plane parallel the xy-plane.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: DEGREE
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: KAPR
                additionalProperties: false
            ToolLeadAngle:
              type: array
              items:
                type: object
                description: Angle between the tool cutting edge plane and a plane perpendicular to the tool feed plane measured in a plane parallel the xy-plane.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: DEGREE
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: PSIR
                additionalProperties: false
            ToolOrientation:
              type: array
              items:
                type: object
                description: Angle of the tool with respect to the workpiece for a given process. The value is application specific.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: DEGREE
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: N/A
                additionalProperties: false
            StepDiameterLength:
              type: array
              items:
                type: object
                description: Length of a portion of a stepped tool that is related to a corresponding cutting diameter measured from the cutting reference point of that cutting diameter to the point on the next cutting edge at which the diameter starts to change.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: SDLx
                additionalProperties: false
            StepIncludedAngle:
              type: array
              items:
                type: object
                description: Angle between a major edge on a step of a stepped tool and the same cutting edge rotated 180 degrees about its tool axis.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: DEGREE
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: STAx
                additionalProperties: false
            WiperEdgeLength:
              type: array
              items:
                type: object
                description: Measure of the length of a wiper edge of a cutting item.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: BS
                additionalProperties: false
            CuttingDiameter:
              type: array
              items:
                type: object
                description: Diameter of a circle on which the defined point Pk located on this cutting tool. The normal of the machined peripheral surface points towards the axis of the cutting tool.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: DCx
                additionalProperties: false
            CuttingHeight:
              type: array
              items:
                type: object
                description: Distance from the basal plane of the tool item to the cutting point.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: HF
                additionalProperties: false
            CornerRadius:
              type: array
              items:
                type: object
                description: Nominal radius of a rounded corner measured in the X Y-plane.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: RE
                additionalProperties: false
            Weight:
              type: array
              items:
                type: object
                description: Total weight of the cutting tool in grams. The force exerted by the mass of the cutting tool.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: GRAM
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: WT
                additionalProperties: false
            ChamferFlatLength:
              type: array
              items:
                type: object
                description: Flat length of a chamfer.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: BCH
                additionalProperties: false
            ChamferWidth:
              type: array
              items:
                type: object
                description: Width of the chamfer.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: CHW
                additionalProperties: false
            InsertWidth:
              type: array
              items:
                type: object
                description: W1 is used for the insert width when an inscribed circle diameter is not practical.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: W1
                additionalProperties: false
            BodyDiameterMax:
              type: array
              items:
                type: object
                description: Largest diameter of the body of a tool item.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: BDX
                additionalProperties: false
            BodyLengthMax:
              type: array
              items:
                type: object
                description: Distance measured along the X axis from that point of the item closest to the workpiece, including the cutting item for a tool item but excluding a protruding locking mechanism for an adaptive item, to either the front of the flange on a flanged body or the beginning of the connection interface feature on the machine side for cylindrical or prismatic shanks.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: LBX
                additionalProperties: false
            DepthOfCutMax:
              type: array
              items:
                type: object
                description: Maximum engagement of the cutting edge or edges with the workpiece measured perpendicular to the feed motion.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: APMX
                additionalProperties: false
            CuttingDiameterMax:
              type: array
              items:
                type: object
                description: Maximum diameter of a circle on which the defined point Pk of each of the master inserts is located on a tool item. The normal of the machined peripheral surface points towards the axis of the cutting tool.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: DC
                additionalProperties: false
            FlangeDiameterMax:
              type: array
              items:
                type: object
                description: Dimension between two parallel tangents on the outside edge of a flange.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: DF
                additionalProperties: false
            OverallToolLength:
              type: array
              items:
                type: object
                description: Largest length dimension of the cutting tool including the master insert where applicable.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: OAL
                additionalProperties: false
            ShankDiameter:
              type: array
              items:
                type: object
                description: Dimension of the diameter of a cylindrical portion of a tool item or an adaptive item that can participate in a connection.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: DMM
                additionalProperties: false
            ShankHeight:
              type: array
              items:
                type: object
                description: Dimension of the height of the shank.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: H
                additionalProperties: false
            ShankLength:
              type: array
              items:
                type: object
                description: Dimension of the length of the shank.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: LS
                additionalProperties: false
            UsableLengthMax:
              type: array
              items:
                type: object
                description: Maximum length of a cutting tool that can be used in a particular cutting operation including the non-cutting portions of the tool.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: LUX
                additionalProperties: false
            ProtrudingLength:
              type: array
              items:
                type: object
                description: Dimension from the yz-plane to the furthest point of the tool item or adaptive item measured in the -X direction.
                properties:
                  maximum:
                    type: number
                    description: Maximum value for the measurement.
                  minimum:
                    type: number
                    description: Minimum value for the measurement.
                  nativeUnits:
                    oneOf:
                    - type: string
                      enum:
                      - CENTIPOISE
                      - DEGREE/MINUTE
                      - FAHRENHEIT
                      - FOOT
                      - FOOT/MINUTE
                      - FOOT/SECOND
                      - FOOT/SECOND^2
                      - FOOT_3D
                      - GALLON/MINUTE
                      - HOUR
                      - INCH
                      - INCH/MINUTE
                      - INCH/SECOND
                      - INCH/SECOND^2
                      - INCH_POUND
                      - INCH_3D
                      - KELVIN
                      - KILOWATT
                      - KILOWATT_HOUR
                      - LITER/MINUTE
                      - MILLIMETER/MINUTE
                      - MINUTE
                      - OTHER
                      - POUND
                      - POUND/INCH^2
                      - RADIAN
                      - RADIAN/MINUTE
                      - RADIAN/SECOND
                      - RADIAN/SECOND^2
                      - BAR
                      - TORR
                      - MILLIMETER_MERCURY
                      - PASCAL/MINUTE
                      - GRAVITATIONAL_FORCE
                      - GRAVITATIONAL_ACCELERATION
                      - AMPERE_HOUR
                      - CUBIC_FOOT/HOUR
                      - CUBIC_FOOT/MINUTE
                      - SQUARE_INCH
                      - CUBIC_FOOT
                      - INCH/REVOLUTION
                      - MICROMETER
                      - RANKINE
                      - MICROTORR
                      - COUNT/MILLION
                      - COUNT/TRILLION
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                  nominal:
                    type: number
                    description: As advertised value for the measurement.
                  significantDigits:
                    type: integer
                    description: Number of significant digits in the reported value.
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
                    default: MILLIMETER
                  value:
                    type: number
                  code:
                    oneOf:
                    - type: string
                      enum:
                      - BDX
                      - LBX
                      - APMX
                      - DC
                      - DF
                      - OAL
                      - DMM
                      - H
                      - LS
                      - LUX
                      - LPR
                      - WT
                      - LF
                      - CRP
                      - L
                      - DRVA
                      - WF
                      - IC
                      - SIG
                      - KAPR
                      - PSIR
                      - N/A
                      - BS
                      - SDLx
                      - STAx
                      - DCx
                      - HF
                      - RE
                      - LFx
                      - BCH
                      - CHW
                      - W1
                    - type: string
                      pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                    default: LPR
                additionalProperties: false
          patternProperties:
            ^[a-ln-zA-LN-Z]:[A-Za-z_][A-Za-z0-9_]*$:
              type: array
              items:
                allOf:
                - type: object
                  description: Constrained scalar value associated with an Asset
                  properties:
                    maximum:
                      type: number
                      description: Maximum value for the measurement.
                    minimum:
                      type: number
                      description: Minimum value for the measurement.
                    nativeUnits:
                      $ref: '#/$defs/NativeUnitEnum'
                      description: Units the measurement was originally recorded in. See Device Information Model for the complete list of DataItem::nativeUnits.
                    nominal:
                      type: number
                      description: As advertised value for the measurement.
                    significantDigits:
                      type: integer
                      description: Number of significant digits in the reported value.
                    units:
                      $ref: '#/$defs/UnitEnum'
                      description: Units for the measurements. See Device Information Model for the complete list of DataItem::units.
                    value:
                      type: number
                - type: object
                  description: Constrained scalar value associated with a cutting tool.
                  properties:
                    code:
                      oneOf:
                      - type: string
                        enum:
                        - BDX
                        - LBX
                        - APMX
                        - DC
                        - DF
                        - OAL
                        - DMM
                        - H
                        - LS
                        - LUX
                        - LPR
                        - WT
                        - LF
                        - CRP
                        - L
                        - DRVA
                        - WF
                        - IC
                        - SIG
                        - KAPR
                        - PSIR
                        - N/A
                        - BS
                        - SDLx
                        - STAx
                        - DCx
                        - HF
                        - RE
                        - LFx
                        - BCH
                        - CHW
                        - W1
                      - type: string
                        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
                      description: Shop specific code for the measurement. ISO 13399 codes MAY be used for these codes as well. See Cutting Tool Measurement Subtypes and Cutting Item Measurement Subtypes for details on Measurement types and their respective Measurement::code values.
          additionalProperties: false
      additionalProperties: false
    CuttingToolArchetypeReference:
      type: object
      description: Reference information about the Asset::assetId and/or the URL of the data source of CuttingToolArchetype.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolArchetypeReference
      properties:
        source:
          type: string
          description: URL of the CuttingToolArchetype information model.
        value:
          type: string
          description: AssetId of the related CuttingToolArchetype.
      additionalProperties: false
    CuttingToolDefinition:
      type: object
      description: Detailed structure of the cutting tool which is static during its lifecycle. ISO 13399.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#hasCuttingToolDefinition
      properties:
        format:
          oneOf:
          - type: string
            description: Enumeration for CuttingToolDefinition format values.
            enum:
            - EXPRESS
            - TEXT
            - UNDEFINED
            - XML
          - type: string
            pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
          description: Identifies the expected representation of the enclosed data.
          default: XML
        value:
          type: array
          items:
            type: string
      additionalProperties: false
    manufacturers:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/CuttingTool/CuttingTool/#manufacturers.
      type: array
      items:
        type: string
    isAssetOf:
      type: string
      format: uri
      description: Device that supplied the data of this Asset (the Device whose uuid is deviceUuid). Reference to a Device entity.
      x-ngsi:
        type: Relationship
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Asset/#isAssetOf
  type: object
  description: Asset that physically removes the material from the workpiece by shear deformation. (MTConnect 2.8, SysML model class CuttingTool; JSON Schema MTConnectAssets_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)
  required:
  - id
  - type
  - assetId
  - timestamp
  - serialNumber
  - toolId
  x-version: 0.0.1
  x-model-tags: MTConnect,Manufacturing,MachineTool,Industry40,Asset,CuttingTool
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/CuttingTool/schema.json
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

#### CuttingTool NGSI-v2 key-values Example

Here is an example of a CuttingTool in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CuttingTool:EM10-4F-0007",
  "type": "CuttingTool",
  "assetId": "EM10-4F-0007",
  "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "serialNumber": "0007",
  "toolId": "EM10-4F",
  "timestamp": "2026-11-13T07:58:02Z",
  "removed": false,
  "manufacturers": [
    "Example Tooling"
  ],
  "Description": "10 mm 4-flute carbide end mill",
  "CuttingToolLifeCycle": {
    "CutterStatus": {
      "Status": [
        {
          "value": "USED"
        },
        {
          "value": "AVAILABLE"
        }
      ]
    },
    "ProgramToolNumber": "12",
    "Location": {
      "type": "POT",
      "value": "12"
    },
    "ToolLife": [
      {
        "type": "MINUTES",
        "countDirection": "UP",
        "limit": 240,
        "value": 37.5
      }
    ],
    "ProcessSpindleSpeed": {
      "maximum": 12000,
      "nominal": 8000,
      "value": 8000
    },
    "ProcessFeedRate": {
      "nominal": 1200,
      "value": 1200
    },
    "Measurements": {
      "FunctionalLength": [
        {
          "code": "LF",
          "nominal": 75,
          "units": "MILLIMETER",
          "value": 75.012
        }
      ],
      "CuttingDiameterMax": [
        {
          "code": "DC",
          "nominal": 10,
          "units": "MILLIMETER",
          "value": 9.998
        }
      ]
    }
  },
  "isAssetOf": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
}
```

</details>

#### CuttingTool NGSI-v2 normalized Example

Here is an example of a CuttingTool in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CuttingTool:EM10-4F-0007",
  "type": "CuttingTool",
  "assetId": {
    "type": "Text",
    "value": "EM10-4F-0007"
  },
  "deviceUuid": {
    "type": "Text",
    "value": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "serialNumber": {
    "type": "Text",
    "value": "0007"
  },
  "toolId": {
    "type": "Text",
    "value": "EM10-4F"
  },
  "timestamp": {
    "type": "DateTime",
    "value": "2026-11-13T07:58:02Z"
  },
  "removed": {
    "type": "Boolean",
    "value": false
  },
  "manufacturers": {
    "type": "StructuredValue",
    "value": [
      "Example Tooling"
    ]
  },
  "Description": {
    "type": "Text",
    "value": "10 mm 4-flute carbide end mill"
  },
  "CuttingToolLifeCycle": {
    "type": "StructuredValue",
    "value": {
      "CutterStatus": {
        "Status": [
          {
            "value": "USED"
          },
          {
            "value": "AVAILABLE"
          }
        ]
      },
      "ProgramToolNumber": "12",
      "Location": {
        "type": "POT",
        "value": "12"
      },
      "ToolLife": [
        {
          "type": "MINUTES",
          "countDirection": "UP",
          "limit": 240,
          "value": 37.5
        }
      ],
      "ProcessSpindleSpeed": {
        "maximum": 12000,
        "nominal": 8000,
        "value": 8000
      },
      "ProcessFeedRate": {
        "nominal": 1200,
        "value": 1200
      },
      "Measurements": {
        "FunctionalLength": [
          {
            "code": "LF",
            "nominal": 75,
            "units": "MILLIMETER",
            "value": 75.012
          }
        ],
        "CuttingDiameterMax": [
          {
            "code": "DC",
            "nominal": 10,
            "units": "MILLIMETER",
            "value": 9.998
          }
        ]
      }
    }
  },
  "isAssetOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  }
}
```

</details>

#### CuttingTool NGSI-LD key-values Example

Here is an example of a CuttingTool in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CuttingTool:EM10-4F-0007",
  "type": "CuttingTool",
  "assetId": "EM10-4F-0007",
  "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "serialNumber": "0007",
  "toolId": "EM10-4F",
  "timestamp": "2026-11-13T07:58:02Z",
  "removed": false,
  "manufacturers": [
    "Example Tooling"
  ],
  "Description": "10 mm 4-flute carbide end mill",
  "CuttingToolLifeCycle": {
    "CutterStatus": {
      "Status": [
        {
          "value": "USED"
        },
        {
          "value": "AVAILABLE"
        }
      ]
    },
    "ProgramToolNumber": "12",
    "Location": {
      "type": "POT",
      "value": "12"
    },
    "ToolLife": [
      {
        "type": "MINUTES",
        "countDirection": "UP",
        "limit": 240,
        "value": 37.5
      }
    ],
    "ProcessSpindleSpeed": {
      "maximum": 12000,
      "nominal": 8000,
      "value": 8000
    },
    "ProcessFeedRate": {
      "nominal": 1200,
      "value": 1200
    },
    "Measurements": {
      "FunctionalLength": [
        {
          "code": "LF",
          "nominal": 75,
          "units": "MILLIMETER",
          "value": 75.012
        }
      ],
      "CuttingDiameterMax": [
        {
          "code": "DC",
          "nominal": 10,
          "units": "MILLIMETER",
          "value": 9.998
        }
      ]
    }
  },
  "isAssetOf": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/CuttingTool/context.jsonld"
  ]
}
```

</details>

#### CuttingTool NGSI-LD normalized Example

Here is an example of a CuttingTool in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:CuttingTool:EM10-4F-0007",
  "type": "CuttingTool",
  "assetId": {
    "type": "Property",
    "value": "EM10-4F-0007"
  },
  "deviceUuid": {
    "type": "Property",
    "value": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "serialNumber": {
    "type": "Property",
    "value": "0007"
  },
  "toolId": {
    "type": "Property",
    "value": "EM10-4F"
  },
  "timestamp": {
    "type": "Property",
    "value": "2026-11-13T07:58:02Z"
  },
  "removed": {
    "type": "Property",
    "value": false
  },
  "manufacturers": {
    "type": "Property",
    "value": [
      "Example Tooling"
    ]
  },
  "Description": {
    "type": "Property",
    "value": "10 mm 4-flute carbide end mill"
  },
  "CuttingToolLifeCycle": {
    "type": "Property",
    "value": {
      "CutterStatus": {
        "Status": [
          {
            "value": "USED"
          },
          {
            "value": "AVAILABLE"
          }
        ]
      },
      "ProgramToolNumber": "12",
      "Location": {
        "type": "POT",
        "value": "12"
      },
      "ToolLife": [
        {
          "type": "MINUTES",
          "countDirection": "UP",
          "limit": 240,
          "value": 37.5
        }
      ],
      "ProcessSpindleSpeed": {
        "maximum": 12000,
        "nominal": 8000,
        "value": 8000
      },
      "ProcessFeedRate": {
        "nominal": 1200,
        "value": 1200
      },
      "Measurements": {
        "FunctionalLength": [
          {
            "code": "LF",
            "nominal": 75,
            "units": "MILLIMETER",
            "value": 75.012
          }
        ],
        "CuttingDiameterMax": [
          {
            "code": "DC",
            "nominal": 10,
            "units": "MILLIMETER",
            "value": 9.998
          }
        ]
      }
    }
  },
  "isAssetOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/CuttingTool/context.jsonld"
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
