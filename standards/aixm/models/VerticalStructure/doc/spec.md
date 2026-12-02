<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: VerticalStructure
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **All fixed and mobile objects, or parts thereof that extend above the surface of the Earth. Those objects are considered obstacles and are located on an area intended for the surface movement of aircraft or extend above a defined surface intended to protect aircraft in flight. (AIXM 5.2 feature VerticalStructure. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM &lt;&lt;object&gt;&gt; types keep their structure.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:VerticalStructure:&lt;gml:identifier UUID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'VerticalStructure'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `identifier[uuid]`: gml:identifier of the AIXM feature (codeSpace urn:uuid:): a UUID that stays the same in every TimeSlice of the feature. The NGSI-LD id is urn:ngsi-ld:&lt;feature&gt;:&lt;identifier&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeature.html#identifier](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeature.html#identifier)
- `validTime[object]`: gml:validTime of the TimeSlice whose properties are carried by this entity: the period during which these values are effective. The efffectivity of the TimeSlice. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#validTime](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#validTime)
  - `beginPosition[date-time]`: gml:beginPosition of the gml:TimePeriod.
  - `endPosition[date-time]`: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
- `interpretation[string]`: Property indicating how the timeslice is to be interpreted. See the AIXM Temporality model for details. Normally BASELINE (or SNAPSHOT) for an NGSI-LD entity, which carries the full state of the feature. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#interpretation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#interpretation)
- `sequenceNumber[integer]`: Used for the identification of the Time Slice concerned. See the AIXM Temporality model for details. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#sequenceNumber](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#sequenceNumber)
- `correctionNumber[integer]`: Used for indicating the order of the corrections of a Time Slice. See the AIXM Temporality model for details. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#correctionNumber](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#correctionNumber)
- `featureLifetime[object]`: The start and end of life of the feature. See the AIXM Temporality model for details. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#featureLifetime](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#featureLifetime)
  - `beginPosition[date-time]`: gml:beginPosition of the gml:TimePeriod.
  - `endPosition[date-time]`: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
- `name[string]`: The name of the vertical structure, if applicable. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#name](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#name)
- `aixmType[string]`: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). An indication of the type of vertical structure, such as building, tower, cable, etc. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#type](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#type)
- `lighted[string]`: A simple indication that the vertical surface is lighted, when no further details are available. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lighted](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lighted)
- `markingICAOStandard[string]`: An indication that vertical structure markings comply with the International Civil Aviation Organisation (ICAO) standard, as described in Annex 14. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#markingICAOStandard](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#markingICAOStandard)
- `group[string]`: An indication that the vertical structure consists of a number of closely situated similar objects. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#group](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#group)
- `length[object]`: The overall length of the vertical structure. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#length](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#length)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `width[object]`: The overall width of the obstruction. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#width](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#width)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `radius[object]`: The overall length of the radius of an obstacle that has a relatively circular shape Units: given by uom. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#radius](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#radius)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `lightingICAOStandard[string]`: An indication that the lighting of a vertical structure used as criteria the International Civil Aviation Organization (ICAO) standard as described in Annex 14. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lightingICAOStandard](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lightingICAOStandard)
- `synchronisedLighting[string]`: An Indication that the flashing light elements that compose the lighting of the vertical structure (could be a group) are synchronised (flash in unison). Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#synchronisedLighting](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#synchronisedLighting)
- `marker[uri]`: Identifies the Marker Beacon associated to the Vertical Structure. Reference to the AIXM feature MarkerBeacon: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#marker](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#marker)
- `part[array]`: Identifies a part(s) that makes up the Vertical Structure. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#part](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#part)
- `hostedPassengerService[array]`: Identifies the passenger service hosted by the vertical structure. Reference to the AIXM feature PassengerService: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedPassengerService](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedPassengerService)
- `supportedGroundLight[array]`: Identifies the ground light system supported by the vertical structure. Reference to the AIXM feature GroundLightSystem: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#supportedGroundLight](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#supportedGroundLight)
- `hostedNavaidEquipment[array]`: Identifies the Navigation Aid Equipment hosted by the Vertical Structure. Reference to the AIXM feature NavaidEquipment: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedNavaidEquipment](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedNavaidEquipment)
- `hostedSpecialNavStation[array]`: Identifies the Special Navigation Station hosted by the vertical structure. Reference to the AIXM feature SpecialNavigationStation: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedSpecialNavStation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedSpecialNavStation)
- `hostedUnit[array]`: Identifies the unit hosted by the vertical structure. Reference to the AIXM feature Unit: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedUnit](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedUnit)
- `hostedOrganisation[array]`: Identifies the OrganisationAuthority hosted by the vertical structure. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedOrganisation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedOrganisation)
- `supportedService[array]`: Identifies the service supported by the vertical structure. Reference to the AIXM feature Service: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#supportedService](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#supportedService)
- `annotation[array]`: . Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#annotation.](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#annotation.)
- `lightingAvailability[array]`: The operational status of the vertical structure lighting. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lightingAvailability](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lightingAvailability)
- `marked[string]`: A simple indication that the vertical structure is marked, when no further details are available. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#marked](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#marked)
- `designator[string]`: A coded identifier associated with the structure, taken from a national or local obstacle registry. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#designator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#designator)
- `placeName[string]`: A description of the geographical location where the vertical structure is situated. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#placeName](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#placeName)
- `dataAssessmentStatus[string]`: An indication if the data provided for the feature was not subject to the regular data quality assurance process. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#dataAssessmentStatus](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#dataAssessmentStatus)
- `arrestingDevice[array]`: The VerticalStructure is an arresting device. Reference to the AIXM feature ArrestingGear: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#arrestingDevice](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#arrestingDevice)
- `location[*]`: Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the horizontal projection (location, linearExtent or surfaceExtent) of the vertical structure parts, in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `identifier`
- `interpretation`
- `type`
- `validTime`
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
VerticalStructure:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:VerticalStructure:<gml:identifier UUID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - VerticalStructure
      description: NGSI-LD Entity type. It must be equal to 'VerticalStructure'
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
    identifier:
      type: string
      format: uuid
      description: 'gml:identifier of the AIXM feature (codeSpace urn:uuid:): a UUID that stays the same in every TimeSlice of the feature. The NGSI-LD id is urn:ngsi-ld:<feature>:<identifier>.'
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeature.html#identifier
    validTime:
      type: object
      properties:
        beginPosition:
          type: string
          format: date-time
          description: gml:beginPosition of the gml:TimePeriod.
        endPosition:
          type: string
          format: date-time
          description: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
      required:
      - beginPosition
      additionalProperties: false
      description: 'gml:validTime of the TimeSlice whose properties are carried by this entity: the period during which these values are effective. The efffectivity of the TimeSlice.'
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#validTime
    interpretation:
      type: string
      enum:
      - BASELINE
      - SNAPSHOT
      - TEMPDELTA
      - PERMDELTA
      description: Property indicating how the timeslice is to be interpreted. See the AIXM Temporality model for details. Normally BASELINE (or SNAPSHOT) for an NGSI-LD entity, which carries the full state of the feature.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#interpretation
    sequenceNumber:
      type: integer
      minimum: 0
      description: Used for the identification of the Time Slice concerned. See the AIXM Temporality model for details.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#sequenceNumber
    correctionNumber:
      type: integer
      minimum: 0
      description: Used for indicating the order of the corrections of a Time Slice. See the AIXM Temporality model for details.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#correctionNumber
    featureLifetime:
      type: object
      properties:
        beginPosition:
          type: string
          format: date-time
          description: gml:beginPosition of the gml:TimePeriod.
        endPosition:
          type: string
          format: date-time
          description: gml:endPosition of the gml:TimePeriod. Absent when the end is indeterminate (indeterminatePosition='unknown'), i.e. until further notice.
      required:
      - beginPosition
      additionalProperties: false
      description: The start and end of life of the feature. See the AIXM Temporality model for details.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Other_AIXMFeatureTimeSlice.html#featureLifetime
    name:
      type: string
      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: The name of the vertical structure, if applicable.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#name
    aixmType:
      type: string
      anyOf:
      - enum:
        - AG_EQUIP
        - ANTENNA
        - ARCH
        - BRIDGE
        - BUILDING
        - CABLE_CAR
        - CATENARY
        - COMPRESSED_AIR_SYSTEM
        - CONTROL_MONITORING_SYSTEM
        - CONTROL_TOWER
        - COOLING_TOWER
        - CRANE
        - DAM
        - DOME
        - ELECTRICAL_EXIT_LIGHT
        - ELECTRICAL_SYSTEM
        - ELEVATOR
        - FENCE
        - FUEL_SYSTEM
        - GATE
        - GENERAL_UTILITY
        - GRAIN_ELEVATOR
        - HEAT_COOL_SYSTEM
        - INDUSTRIAL_SYSTEM
        - LIGHTHOUSE
        - MONUMENT
        - NATURAL_GAS_SYSTEM
        - NAVAID
        - NUCLEAR_REACTOR
        - POLE
        - POWER_PLANT
        - REFINERY
        - RIG
        - SALTWATER_SYSTEM
        - SIGN
        - SPIRE
        - STACK
        - STADIUM
        - STORM_SYSTEM
        - TANK
        - TOWER
        - TRAMWAY
        - TRANSMISSION_LINE
        - TREE
        - URBAN
        - VEGETATION
        - WALL
        - WASTEWATER_SYSTEM
        - WATER_SYSTEM
        - WATER_TOWER
        - WINDMILL
        - WINDMILL_FARMS
        - AIRCRAFT
        - AIRPORT_BEACON
        - ANEMOMETER
        - BLAST_FENCE
        - BUSH
        - CAPTIVE_BALLOON_KITE
        - CHURCH
        - CITY
        - COAST_GUARD_STATION
        - CONIFEROUS_TREES
        - EARTHEN_WORKS
        - FIRE_STATION
        - FIXED_BASE_OPERATOR
        - FOREST
        - FORT
        - HANGAR
        - INDUSTRIAL_STRUCTURE
        - LIGHT_POLE
        - LIGHT_STANCHION
        - LOOKOUT_TOWER
        - MOSQUE
        - OIL_GAS_FIELD
        - PAGODA
        - PALM
        - PIPELINE
        - RAILROAD_BRIDGE
        - RECREATIONAL_STRUCTURE
        - ROAD_BRIDGE
        - RUINS
        - SHIP
        - SOLAR_PANELS
        - STORAGE_STRUCTURE
        - TELEPHONE_LINE
        - TELE_POLE
        - TEMPLE
        - TERMINAL_BUILDING
        - TOWN
        - TRAIN
        - TRANSMISSION_TOWER
        - VEHICLE
        - VILLAGE
        - WIND_INDICATOR
        - PEDESTRIAN_BRIDGE
        - TERRAIN_HIGHPOINT
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). An indication of the type of vertical structure, such as building, tower, cable, etc. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#type
    lighted:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: A simple indication that the vertical surface is lighted, when no further details are available. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lighted
    markingICAOStandard:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indication that vertical structure markings comply with the International Civil Aviation Organisation (ICAO) standard, as described in Annex 14. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#markingICAOStandard
    group:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indication that the vertical structure consists of a number of closely situated similar objects. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#group
    length:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The overall length of the vertical structure
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#length
        units: given by uom.
    width:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The overall width of the obstruction
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#width
        units: given by uom.
    radius:
      type: object
      properties:
        value:
          type: number
          minimum: 0
        uom:
          type: string
          anyOf:
          - enum:
            - NM
            - KM
            - M
            - FT
            - MI
            - CM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: 'The overall length of the radius of an obstacle that has a relatively circular shape Units: given by uom.'
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#radius
    lightingICAOStandard:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indication that the lighting of a vertical structure used as criteria the International Civil Aviation Organization (ICAO) standard as described in Annex 14. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lightingICAOStandard
    synchronisedLighting:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An Indication that the flashing light elements that compose the lighting of the vertical structure (could be a group) are synchronised (flash in unison). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#synchronisedLighting
    marker:
      type: string
      format: uri
      description: 'Identifies the Marker Beacon associated to the Vertical Structure. Reference to the AIXM feature MarkerBeacon: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#marker
    part:
      type: array
      items:
        type: object
        description: AIXM <<object>> VerticalStructurePart. A part of the vertical structure that can be represented as point, line or polygon with vertical extent.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructurePart.html
        properties:
          timeInterval:
            type: array
            items:
              type: object
              description: AIXM <<object>> Timesheet. The definition of a single time interval, that occurs repeatedly as part of a schedule.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Timesheet.html
              properties:
                timeReference:
                  type: string
                  anyOf:
                  - enum:
                    - UTC
                    - UTC-12
                    - UTC-11
                    - UTC-10
                    - UTC-9
                    - UTC-8
                    - UTC-7
                    - UTC-6
                    - UTC-5
                    - UTC-4
                    - UTC-3
                    - UTC-2
                    - UTC-1
                    - UTC+1
                    - UTC+2
                    - UTC+3
                    - UTC+4
                    - UTC+5
                    - UTC+6
                    - UTC+7
                    - UTC+8
                    - UTC+9
                    - UTC+10
                    - UTC+11
                    - UTC+12
                    - UTC+13
                    - UTC+14
                    - UTC-9:30
                    - UTC-3:30
                    - UTC-2:30
                    - UTC+4:30
                    - UTC+5:30
                    - UTC+5:45
                    - UTC+6:30
                    - UTC+8:45
                    - UTC:+9:30
                    - UTC+10:30
                    - UTC+12:45
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator of the time reference system or reference system offset (for example, Coordinated Universal Time (UTC), or UTC minus 7 hours), applied to the time, day and date values specified in the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                startDate:
                  type: string
                  pattern: ^(?:(((0[1-9])|(1[0-9])|(2[0-9]))\-((0[1-9])|10|11|12))|(30\-(01|03|04|05|06|07|08|09|10|11|12))|(31\-(01|03|05|07|08|10|12))|SDLST|EDLST)$
                  description: The start date of the validity of a timesheet. Used together with a timesheet's 'EndDate' to express repetitive time periods like 15 May to 15 November.
                endDate:
                  type: string
                  pattern: ^(?:(((0[1-9])|(1[0-9])|(2[0-9]))\-((0[1-9])|10|11|12))|(30\-(01|03|04|05|06|07|08|09|10|11|12))|(31\-(01|03|05|07|08|10|12))|SDLST|EDLST)$
                  description: The end date of the validity of a timesheet. Used together with a timesheet's 'StartDate' to express repetitive time periods like 15 May to 15 November.
                day:
                  type: string
                  anyOf:
                  - enum:
                    - MON
                    - TUE
                    - WED
                    - THU
                    - FRI
                    - SAT
                    - SUN
                    - WORK_DAY
                    - BEF_WORK_DAY
                    - AFT_WORK_DAY
                    - HOL
                    - BEF_HOL
                    - AFT_HOL
                    - ANY
                    - BUSY_FRI
                    - MON_FRI
                    - SUN_THU
                    - SAT_WED
                    - SAT_THU
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator of the day the timesheet is referring to. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                dayTil:
                  type: string
                  anyOf:
                  - enum:
                    - MON
                    - TUE
                    - WED
                    - THU
                    - FRI
                    - SAT
                    - SUN
                    - WORK_DAY
                    - BEF_WORK_DAY
                    - AFT_WORK_DAY
                    - HOL
                    - BEF_HOL
                    - AFT_HOL
                    - ANY
                    - BUSY_FRI
                    - MON_FRI
                    - SUN_THU
                    - SAT_WED
                    - SAT_THU
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: 'An indicator of the days affected by a timesheet, as follows: if the value of this attribute is left blank, the ''EndTime'', ''EndEvent'', ''EndTimeRelativeEvent'' and ''endEventInterpretation'' values of a timesheet must be considered as occurring on the day specified. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).'
                startTime:
                  type: string
                  pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
                  description: The time of the day (specified in the timesheet's 'day' attribute) when the period described in the timesheet starts.
                startEvent:
                  type: string
                  anyOf:
                  - enum:
                    - SR
                    - SS
                    - BMCT
                    - EECT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A reference to an event (like sunset or sunrise), the occurrence of which indicates when the period described in a timesheet starts. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                startTimeRelativeEvent:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for time. For example, seconds, minutes, hours'
                  required:
                  - value
                  additionalProperties: false
                  description: The number of minutes before or after the event referred to by the timesheet's 'StartEvent' when the period described in the timesheet starts
                  x-ngsi:
                    units: given by uom.
                startEventInterpretation:
                  type: string
                  anyOf:
                  - enum:
                    - EARLIEST
                    - LATEST
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: When both the 'StartTime' and 'StartEvent' values of a timesheet are not blank, this explains how the combination of the two values should be interpreted, i.e. which of the two moments in time is the beginning of the period described by the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                endTime:
                  type: string
                  pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
                  description: The time of the day when the period described in the timesheet ends.
                endEvent:
                  type: string
                  anyOf:
                  - enum:
                    - SR
                    - SS
                    - BMCT
                    - EECT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A reference to an event (like sunset or sunrise), the occurrence of which indicates when the period described in a timesheet ends. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                endTimeRelativeEvent:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for time. For example, seconds, minutes, hours'
                  required:
                  - value
                  additionalProperties: false
                  description: The number of minutes before or after an event, referred to by the timesheet's 'EndEvent', when the period described in the timesheet ends
                  x-ngsi:
                    units: given by uom.
                endEventInterpretation:
                  type: string
                  anyOf:
                  - enum:
                    - EARLIEST
                    - LATEST
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: When both the 'EndTime' and 'EndEvent' values of a timesheet are not blank, this attribute explains how the combination of the two attributes should be interpreted, i.e. which of the two moments in time is the end of the period described by the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                daylightSavingAdjust:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: Indicates that the 'StartTime' and 'EndTime' values of a timesheet have to be decreased by one hour when Daylight Saving is in force (summer time). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                excluded:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator that the time block indicated by a timesheet is excluded (subtracted) from the total time interval(s) defined by one or more additional timesheet(s). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
              additionalProperties: false
            description: A component of the schedule.
          annotation:
            type: array
            items:
              type: object
              description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
              properties:
                propertyName:
                  type: string
                  pattern: ^(?:[A-Za-z\-_]*)$
                  minLength: 1
                  maxLength: 60
                  description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                purpose:
                  type: string
                  anyOf:
                  - enum:
                    - DESCRIPTION
                    - REMARK
                    - WARNING
                    - DISCLAIMER
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                translatedNote:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
                    properties:
                      note:
                        type: object
                        properties:
                          value: {}
                          lang: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The text of the Note, in a specific language.
                    additionalProperties: false
                  description: The Note written linguistically.
              additionalProperties: false
            description: annotation
          specialDateAuthority:
            type: array
            items:
              type: string
              format: uri
            description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
          verticalExtent:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: The vertical extent of the vertical structure part
            x-ngsi:
              units: given by uom.
          type:
            type: string
            anyOf:
            - enum:
              - AG_EQUIP
              - ANTENNA
              - ARCH
              - BRIDGE
              - BUILDING
              - CABLE_CAR
              - CATENARY
              - COMPRESSED_AIR_SYSTEM
              - CONTROL_MONITORING_SYSTEM
              - CONTROL_TOWER
              - COOLING_TOWER
              - CRANE
              - DAM
              - DOME
              - ELECTRICAL_EXIT_LIGHT
              - ELECTRICAL_SYSTEM
              - ELEVATOR
              - FENCE
              - FUEL_SYSTEM
              - GATE
              - GENERAL_UTILITY
              - GRAIN_ELEVATOR
              - HEAT_COOL_SYSTEM
              - INDUSTRIAL_SYSTEM
              - LIGHTHOUSE
              - MONUMENT
              - NATURAL_GAS_SYSTEM
              - NAVAID
              - NUCLEAR_REACTOR
              - POLE
              - POWER_PLANT
              - REFINERY
              - RIG
              - SALTWATER_SYSTEM
              - SIGN
              - SPIRE
              - STACK
              - STADIUM
              - STORM_SYSTEM
              - TANK
              - TOWER
              - TRAMWAY
              - TRANSMISSION_LINE
              - TREE
              - URBAN
              - VEGETATION
              - WALL
              - WASTEWATER_SYSTEM
              - WATER_SYSTEM
              - WATER_TOWER
              - WINDMILL
              - WINDMILL_FARMS
              - AIRCRAFT
              - AIRPORT_BEACON
              - ANEMOMETER
              - BLAST_FENCE
              - BUSH
              - CAPTIVE_BALLOON_KITE
              - CHURCH
              - CITY
              - COAST_GUARD_STATION
              - CONIFEROUS_TREES
              - EARTHEN_WORKS
              - FIRE_STATION
              - FIXED_BASE_OPERATOR
              - FOREST
              - FORT
              - HANGAR
              - INDUSTRIAL_STRUCTURE
              - LIGHT_POLE
              - LIGHT_STANCHION
              - LOOKOUT_TOWER
              - MOSQUE
              - OIL_GAS_FIELD
              - PAGODA
              - PALM
              - PIPELINE
              - RAILROAD_BRIDGE
              - RECREATIONAL_STRUCTURE
              - ROAD_BRIDGE
              - RUINS
              - SHIP
              - SOLAR_PANELS
              - STORAGE_STRUCTURE
              - TELEPHONE_LINE
              - TELE_POLE
              - TEMPLE
              - TERMINAL_BUILDING
              - TOWN
              - TRAIN
              - TRANSMISSION_TOWER
              - VEHICLE
              - VILLAGE
              - WIND_INDICATOR
              - PEDESTRIAN_BRIDGE
              - TERRAIN_HIGHPOINT
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indicator of the type of vertical structure part, such as building, tower, cable, etc. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          constructionStatus:
            type: string
            anyOf:
            - enum:
              - IN_CONSTRUCTION
              - COMPLETED
              - DEMOLITION_PLANNED
              - IN_DEMOLITION
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The status of construction of the man-made object that constitutes the vertical structure part. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          markingPattern:
            type: string
            anyOf:
            - enum:
              - MONOCOLOUR
              - CHEQUERED
              - HBANDS
              - VBANDS
              - FLAG
              - MARKERS
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The general layout of the external paint or another marking element, intended to increase the visibility of the vertical structure part. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          markingFirstColour:
            type: string
            anyOf:
            - enum:
              - YELLOW
              - RED
              - WHITE
              - BLUE
              - GREEN
              - PURPLE
              - ORANGE
              - AMBER
              - BLACK
              - BROWN
              - GREY
              - LIGHT_GREY
              - MAGENTA
              - PINK
              - VIOLET
              - RED_WHITE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The principal colour of the marking of the vertical structure part. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          markingSecondColour:
            type: string
            anyOf:
            - enum:
              - YELLOW
              - RED
              - WHITE
              - BLUE
              - GREEN
              - PURPLE
              - ORANGE
              - AMBER
              - BLACK
              - BROWN
              - GREY
              - LIGHT_GREY
              - MAGENTA
              - PINK
              - VIOLET
              - RED_WHITE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The secondary colour for the marking of the vertical structure part. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          mobile:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indicator that the vertical structure part is expected to move around its nominal location. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          frangible:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indicator that the vertical structure part is easily broken. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          visibleMaterial:
            type: string
            anyOf:
            - enum:
              - ADOBE_BRICK
              - ALUMINIUM
              - BRICK
              - CONCRETE
              - FIBREGLASS
              - GLASS
              - IRON
              - MASONRY
              - METAL
              - MUD
              - PLANT
              - PRESTRESSED_CONCRETE
              - REINFORCED_CONCRETE
              - SOD
              - STEEL
              - STONE
              - TREATED_TIMBER
              - WOOD
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: 'An indicator of the type(s) of material that compose the load-bearing structure and/or exterior facing of a vertical construction (for example: a building or non-building structure). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).'
          designator:
            type: string
            pattern: ^(?:([A-Z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
            minLength: 1
            maxLength: 60
            description: A distinguishing label by which the vertical structure part is identified locally.
          horizontalProjection_surfaceExtent:
            type: object
            description: Indicates the horizontal projection of the VerticalStructurePart and the elevation of its top.
            properties:
              geometry:
                oneOf:
                - type:
                    enum:
                    - Polygon
                  coordinates:
                    type: array
                    items: {}
                - type:
                    enum:
                    - MultiPolygon
                  coordinates:
                    type: array
                    items: {}
                description: The GML geometry of the AIXM ElevatedSurface (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
              elevation:
                type: object
                properties:
                  value:
                    anyOf:
                    - type: number
                    - type: string
                      enum:
                      - UNL
                      - GND
                      - FLOOR
                      - CEILING
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - FT
                      - M
                      - FL
                      - SM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The vertical distance of the surface level measured from Mean Sea Level (MSL)
                x-ngsi:
                  units: given by uom.
              geoidUndulation:
                type: object
                properties:
                  value:
                    type: number
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - NM
                      - KM
                      - M
                      - FT
                      - MI
                      - CM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the surface
                x-ngsi:
                  units: given by uom.
              verticalDatum:
                type: string
                pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                minLength: 1
                maxLength: 60
                description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a surface, are made as basis for measuring elevations.
              horizontalAccuracy:
                type: object
                properties:
                  value:
                    type: number
                    minimum: 0
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - NM
                      - KM
                      - M
                      - FT
                      - MI
                      - CM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The difference between the recorded horizontal coordinates of a surface and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                x-ngsi:
                  units: given by uom.
              annotation:
                type: array
                items:
                  type: object
                  description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                  x-ngsi:
                    model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                  properties:
                    propertyName:
                      type: string
                      pattern: ^(?:[A-Za-z\-_]*)$
                      minLength: 1
                      maxLength: 60
                      description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                    purpose:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    translatedNote:
                      type: array
                      items: {}
                      description: The Note written linguistically.
                  additionalProperties: false
                description: annotation
            required:
            - geometry
            additionalProperties: false
          horizontalProjection_location:
            type: object
            description: Indicates the horizontal projection of the VerticalStructurePart and the elevation of its top.
            properties:
              geometry:
                type: object
                properties:
                  type:
                    enum:
                    - Point
                  coordinates:
                    type: array
                    minItems: 2
                    maxItems: 3
                    items:
                      type: number
                required:
                - type
                - coordinates
                description: The GML geometry of the AIXM ElevatedPoint (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
              elevation:
                type: object
                properties:
                  value:
                    anyOf:
                    - type: number
                    - type: string
                      enum:
                      - UNL
                      - GND
                      - FLOOR
                      - CEILING
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - FT
                      - M
                      - FL
                      - SM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The vertical distance of the point measured from Mean Sea Level (MSL)
                x-ngsi:
                  units: given by uom.
              geoidUndulation:
                type: object
                properties:
                  value:
                    type: number
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - NM
                      - KM
                      - M
                      - FT
                      - MI
                      - CM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the point
                x-ngsi:
                  units: given by uom.
              verticalDatum:
                type: string
                pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                minLength: 1
                maxLength: 60
                description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a point, are made as basis for measuring elevations.
              horizontalAccuracy:
                type: object
                properties:
                  value:
                    type: number
                    minimum: 0
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - NM
                      - KM
                      - M
                      - FT
                      - MI
                      - CM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The difference between the recorded horizontal coordinates of a point and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                x-ngsi:
                  units: given by uom.
              annotation:
                type: array
                items:
                  type: object
                  description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                  x-ngsi:
                    model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                  properties:
                    propertyName:
                      type: string
                      pattern: ^(?:[A-Za-z\-_]*)$
                      minLength: 1
                      maxLength: 60
                      description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                    purpose:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    translatedNote:
                      type: array
                      items: {}
                      description: The Note written linguistically.
                  additionalProperties: false
                description: annotation
            required:
            - geometry
            additionalProperties: false
          horizontalProjection_linearExtent:
            type: object
            description: Indicates the horizontal projection of the VerticalStructurePart and the elevation of its top.
            properties:
              geometry:
                oneOf:
                - type:
                    enum:
                    - LineString
                  coordinates:
                    type: array
                    minItems: 2
                    items: {}
                - type:
                    enum:
                    - MultiLineString
                  coordinates:
                    type: array
                    items: {}
                description: The GML geometry of the AIXM ElevatedCurve (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
              elevation:
                type: object
                properties:
                  value:
                    anyOf:
                    - type: number
                    - type: string
                      enum:
                      - UNL
                      - GND
                      - FLOOR
                      - CEILING
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - FT
                      - M
                      - FL
                      - SM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The vertical distance at the curve level, measured from Mean Sea Level (MSL)
                x-ngsi:
                  units: given by uom.
              geoidUndulation:
                type: object
                properties:
                  value:
                    type: number
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - NM
                      - KM
                      - M
                      - FT
                      - MI
                      - CM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the curve
                x-ngsi:
                  units: given by uom.
              verticalDatum:
                type: string
                pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                minLength: 1
                maxLength: 60
                description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a curve, are made as basis for measuring elevations.
              horizontalAccuracy:
                type: object
                properties:
                  value:
                    type: number
                    minimum: 0
                  uom:
                    type: string
                    anyOf:
                    - enum:
                      - NM
                      - KM
                      - M
                      - FT
                      - MI
                      - CM
                    - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                    description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                  accuracy:
                    type: number
                    minimum: 0
                    description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                required:
                - value
                additionalProperties: false
                description: The difference between the recorded horizontal coordinates of a curve and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                x-ngsi:
                  units: given by uom.
              annotation:
                type: array
                items:
                  type: object
                  description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                  x-ngsi:
                    model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                  properties:
                    propertyName:
                      type: string
                      pattern: ^(?:[A-Za-z\-_]*)$
                      minLength: 1
                      maxLength: 60
                      description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                    purpose:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    translatedNote:
                      type: array
                      items: {}
                      description: The Note written linguistically.
                  additionalProperties: false
                description: annotation
            required:
            - geometry
            additionalProperties: false
          lighting:
            type: array
            items:
              type: object
              description: AIXM <<object>> LightElement. An elementary light source, part of a lighting system.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LightElement.html
              properties:
                colour:
                  type: string
                  anyOf:
                  - enum:
                    - YELLOW
                    - RED
                    - WHITE
                    - BLUE
                    - GREEN
                    - PURPLE
                    - ORANGE
                    - AMBER
                    - BLACK
                    - BROWN
                    - GREY
                    - LIGHT_GREY
                    - MAGENTA
                    - PINK
                    - VIOLET
                    - RED_WHITE
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the colour of the lights in a light element group. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                intensityLevel:
                  type: string
                  anyOf:
                  - enum:
                    - LIL
                    - LIM
                    - LIH
                    - LIL_LIH
                    - PREDETERMINED
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the relative intensity of the lights in a light element group. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                intensity:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for light intensity.'
                  required:
                  - value
                  additionalProperties: false
                  description: The exact value of the intensity of the lights in a light element group
                  x-ngsi:
                    units: given by uom.
                type:
                  type: string
                  anyOf:
                  - enum:
                    - FLOOD
                    - STROBE
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the type of light source. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                location:
                  type: object
                  description: Identifies the geospatial location of the Light Element.
                  properties:
                    geometry:
                      type: object
                      properties:
                        type:
                          enum:
                          - Point
                        coordinates:
                          type: array
                          minItems: 2
                          maxItems: 3
                          items: {}
                      required:
                      - type
                      - coordinates
                      description: The GML geometry of the AIXM ElevatedPoint (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
                    elevation:
                      type: object
                      properties:
                        value:
                          anyOf:
                          - {}
                          - {}
                        uom:
                          type: string
                          anyOf:
                          - {}
                          - {}
                          description: 'XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.'
                        accuracy:
                          type: number
                          minimum: 0
                          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                      required:
                      - value
                      additionalProperties: false
                      description: The vertical distance of the point measured from Mean Sea Level (MSL)
                      x-ngsi:
                        units: given by uom.
                    geoidUndulation:
                      type: object
                      properties:
                        value:
                          type: number
                        uom:
                          type: string
                          anyOf:
                          - {}
                          - {}
                          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                        accuracy:
                          type: number
                          minimum: 0
                          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                      required:
                      - value
                      additionalProperties: false
                      description: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the point
                      x-ngsi:
                        units: given by uom.
                    verticalDatum:
                      type: string
                      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                      minLength: 1
                      maxLength: 60
                      description: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a point, are made as basis for measuring elevations.
                    horizontalAccuracy:
                      type: object
                      properties:
                        value:
                          type: number
                          minimum: 0
                        uom:
                          type: string
                          anyOf:
                          - {}
                          - {}
                          description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
                        accuracy:
                          type: number
                          minimum: 0
                          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                      required:
                      - value
                      additionalProperties: false
                      description: The difference between the recorded horizontal coordinates of a point and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                      x-ngsi:
                        units: given by uom.
                    annotation:
                      type: array
                      items: {}
                      description: annotation
                  required:
                  - geometry
                  additionalProperties: false
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
                availability:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> LightElementStatus. The description of the operational status of the Light Element.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LightElementStatus.html
                    properties:
                      timeInterval:
                        type: array
                        items:
                          $ref: '#/$defs/Timesheet'
                        description: A component of the schedule.
                      annotation:
                        type: array
                        items:
                          $ref: '#/$defs/Note'
                        description: annotation
                      specialDateAuthority:
                        type: array
                        items:
                          type: string
                          format: uri
                        description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                      status:
                        type: string
                        anyOf:
                        - enum:
                          - NORMAL
                          - DOWNGRADED
                          - UNSERVICEABLE
                          - WORK_IN_PROGRESS
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the operational status of the light element. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    additionalProperties: false
                  description: The operational status of the LightElement.
                direction:
                  type: string
                  anyOf:
                  - enum:
                    - UNIDIRECTIONAL
                    - BIDIRECTIONAL
                    - OMNIDIRECTIONAL
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the light emission direction. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                lightingTechnology:
                  type: string
                  anyOf:
                  - enum:
                    - FLUORESCENT
                    - HALOGEN
                    - INCANDESCENT
                    - LED
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the lighting technology used to emit light. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
              additionalProperties: false
            description: Identifies the Light Elements installed on the Vertical StructurePart.
          height:
            type: object
            properties:
              value:
                type: number
                minimum: 0
              uom:
                type: string
                anyOf:
                - enum:
                  - NM
                  - KM
                  - M
                  - FT
                  - MI
                  - CM
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement A unit of measurement for a horizontal distance. For example, metres, feet, nautical miles, kilometres, etc...'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: The maximum distance from the top of the vertical structure to the ground underneath (at the same position)
            x-ngsi:
              units: given by uom.
        additionalProperties: false
      description: Identifies a part(s) that makes up the Vertical Structure.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#part
    hostedPassengerService:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the passenger service hosted by the vertical structure. Reference to the AIXM feature PassengerService: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedPassengerService
    supportedGroundLight:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the ground light system supported by the vertical structure. Reference to the AIXM feature GroundLightSystem: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#supportedGroundLight
    hostedNavaidEquipment:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the Navigation Aid Equipment hosted by the Vertical Structure. Reference to the AIXM feature NavaidEquipment: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedNavaidEquipment
    hostedSpecialNavStation:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the Special Navigation Station hosted by the vertical structure. Reference to the AIXM feature SpecialNavigationStation: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedSpecialNavStation
    hostedUnit:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the unit hosted by the vertical structure. Reference to the AIXM feature Unit: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedUnit
    hostedOrganisation:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the OrganisationAuthority hosted by the vertical structure. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#hostedOrganisation
    supportedService:
      type: array
      items:
        type: string
        format: uri
      description: 'Identifies the service supported by the vertical structure. Reference to the AIXM feature Service: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#supportedService
    annotation:
      type: array
      items:
        type: object
        description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
        properties:
          propertyName:
            type: string
            pattern: ^(?:[A-Za-z\-_]*)$
            minLength: 1
            maxLength: 60
            description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
          purpose:
            type: string
            anyOf:
            - enum:
              - DESCRIPTION
              - REMARK
              - WARNING
              - DISCLAIMER
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          translatedNote:
            type: array
            items:
              type: object
              description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
              properties:
                note:
                  type: object
                  properties:
                    value:
                      type: string
                      minLength: 1
                      maxLength: 10000
                    lang:
                      type: string
                      description: XML attribute lang
                  required:
                  - value
                  additionalProperties: false
                  description: The text of the Note, in a specific language.
              additionalProperties: false
            description: The Note written linguistically.
        additionalProperties: false
      description: ''
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#annotation.
    lightingAvailability:
      type: array
      items:
        type: object
        description: AIXM <<object>> VerticalStructureLightingStatus. The description of the operational status of the Vertical Structure lighting.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructureLightingStatus.html
        properties:
          timeInterval:
            type: array
            items:
              type: object
              description: AIXM <<object>> Timesheet. The definition of a single time interval, that occurs repeatedly as part of a schedule.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Timesheet.html
              properties:
                timeReference:
                  type: string
                  anyOf:
                  - enum:
                    - UTC
                    - UTC-12
                    - UTC-11
                    - UTC-10
                    - UTC-9
                    - UTC-8
                    - UTC-7
                    - UTC-6
                    - UTC-5
                    - UTC-4
                    - UTC-3
                    - UTC-2
                    - UTC-1
                    - UTC+1
                    - UTC+2
                    - UTC+3
                    - UTC+4
                    - UTC+5
                    - UTC+6
                    - UTC+7
                    - UTC+8
                    - UTC+9
                    - UTC+10
                    - UTC+11
                    - UTC+12
                    - UTC+13
                    - UTC+14
                    - UTC-9:30
                    - UTC-3:30
                    - UTC-2:30
                    - UTC+4:30
                    - UTC+5:30
                    - UTC+5:45
                    - UTC+6:30
                    - UTC+8:45
                    - UTC:+9:30
                    - UTC+10:30
                    - UTC+12:45
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator of the time reference system or reference system offset (for example, Coordinated Universal Time (UTC), or UTC minus 7 hours), applied to the time, day and date values specified in the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                startDate:
                  type: string
                  pattern: ^(?:(((0[1-9])|(1[0-9])|(2[0-9]))\-((0[1-9])|10|11|12))|(30\-(01|03|04|05|06|07|08|09|10|11|12))|(31\-(01|03|05|07|08|10|12))|SDLST|EDLST)$
                  description: The start date of the validity of a timesheet. Used together with a timesheet's 'EndDate' to express repetitive time periods like 15 May to 15 November.
                endDate:
                  type: string
                  pattern: ^(?:(((0[1-9])|(1[0-9])|(2[0-9]))\-((0[1-9])|10|11|12))|(30\-(01|03|04|05|06|07|08|09|10|11|12))|(31\-(01|03|05|07|08|10|12))|SDLST|EDLST)$
                  description: The end date of the validity of a timesheet. Used together with a timesheet's 'StartDate' to express repetitive time periods like 15 May to 15 November.
                day:
                  type: string
                  anyOf:
                  - enum:
                    - MON
                    - TUE
                    - WED
                    - THU
                    - FRI
                    - SAT
                    - SUN
                    - WORK_DAY
                    - BEF_WORK_DAY
                    - AFT_WORK_DAY
                    - HOL
                    - BEF_HOL
                    - AFT_HOL
                    - ANY
                    - BUSY_FRI
                    - MON_FRI
                    - SUN_THU
                    - SAT_WED
                    - SAT_THU
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator of the day the timesheet is referring to. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                dayTil:
                  type: string
                  anyOf:
                  - enum:
                    - MON
                    - TUE
                    - WED
                    - THU
                    - FRI
                    - SAT
                    - SUN
                    - WORK_DAY
                    - BEF_WORK_DAY
                    - AFT_WORK_DAY
                    - HOL
                    - BEF_HOL
                    - AFT_HOL
                    - ANY
                    - BUSY_FRI
                    - MON_FRI
                    - SUN_THU
                    - SAT_WED
                    - SAT_THU
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: 'An indicator of the days affected by a timesheet, as follows: if the value of this attribute is left blank, the ''EndTime'', ''EndEvent'', ''EndTimeRelativeEvent'' and ''endEventInterpretation'' values of a timesheet must be considered as occurring on the day specified. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).'
                startTime:
                  type: string
                  pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
                  description: The time of the day (specified in the timesheet's 'day' attribute) when the period described in the timesheet starts.
                startEvent:
                  type: string
                  anyOf:
                  - enum:
                    - SR
                    - SS
                    - BMCT
                    - EECT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A reference to an event (like sunset or sunrise), the occurrence of which indicates when the period described in a timesheet starts. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                startTimeRelativeEvent:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for time. For example, seconds, minutes, hours'
                  required:
                  - value
                  additionalProperties: false
                  description: The number of minutes before or after the event referred to by the timesheet's 'StartEvent' when the period described in the timesheet starts
                  x-ngsi:
                    units: given by uom.
                startEventInterpretation:
                  type: string
                  anyOf:
                  - enum:
                    - EARLIEST
                    - LATEST
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: When both the 'StartTime' and 'StartEvent' values of a timesheet are not blank, this explains how the combination of the two values should be interpreted, i.e. which of the two moments in time is the beginning of the period described by the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                endTime:
                  type: string
                  pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
                  description: The time of the day when the period described in the timesheet ends.
                endEvent:
                  type: string
                  anyOf:
                  - enum:
                    - SR
                    - SS
                    - BMCT
                    - EECT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A reference to an event (like sunset or sunrise), the occurrence of which indicates when the period described in a timesheet ends. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                endTimeRelativeEvent:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement A unit of measurement for time. For example, seconds, minutes, hours'
                  required:
                  - value
                  additionalProperties: false
                  description: The number of minutes before or after an event, referred to by the timesheet's 'EndEvent', when the period described in the timesheet ends
                  x-ngsi:
                    units: given by uom.
                endEventInterpretation:
                  type: string
                  anyOf:
                  - enum:
                    - EARLIEST
                    - LATEST
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: When both the 'EndTime' and 'EndEvent' values of a timesheet are not blank, this attribute explains how the combination of the two attributes should be interpreted, i.e. which of the two moments in time is the end of the period described by the timesheet. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                daylightSavingAdjust:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: Indicates that the 'StartTime' and 'EndTime' values of a timesheet have to be decreased by one hour when Daylight Saving is in force (summer time). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                excluded:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indicator that the time block indicated by a timesheet is excluded (subtracted) from the total time interval(s) defined by one or more additional timesheet(s). Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                annotation:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
                    properties:
                      propertyName:
                        type: string
                        pattern: ^(?:[A-Za-z\-_]*)$
                        minLength: 1
                        maxLength: 60
                        description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                      purpose:
                        type: string
                        anyOf:
                        - enum:
                          - DESCRIPTION
                          - REMARK
                          - WARNING
                          - DISCLAIMER
                        - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                        description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                      translatedNote:
                        type: array
                        items:
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
              additionalProperties: false
            description: A component of the schedule.
          annotation:
            type: array
            items:
              type: object
              description: AIXM <<object>> Note. A general text note for a feature or for one of its properties.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Note.html
              properties:
                propertyName:
                  type: string
                  pattern: ^(?:[A-Za-z\-_]*)$
                  minLength: 1
                  maxLength: 60
                  description: The name of the feature property for which this note is relevant, if applicable. If no propertyName is specified, then the Note is relevant for the feature as a whole.
                purpose:
                  type: string
                  anyOf:
                  - enum:
                    - DESCRIPTION
                    - REMARK
                    - WARNING
                    - DISCLAIMER
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: An indication of the goal which led to the provision of the free text note. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                translatedNote:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> LinguisticNote. The note content expressed in a specific language. As a minimum, all Notes shall be expressed in English.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_LinguisticNote.html
                    properties:
                      note:
                        type: object
                        properties:
                          value: {}
                          lang: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The text of the Note, in a specific language.
                    additionalProperties: false
                  description: The Note written linguistically.
              additionalProperties: false
            description: annotation
          specialDateAuthority:
            type: array
            items:
              type: string
              format: uri
            description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
          status:
            type: string
            anyOf:
            - enum:
              - NORMAL
              - DOWNGRADED
              - UNSERVICEABLE
              - WORK_IN_PROGRESS
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication of the operational status of the lighting for a vertical structure. For example, serviceable, unserviceable, work in progress, etc. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
        additionalProperties: false
      description: The operational status of the vertical structure lighting.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#lightingAvailability
    marked:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: A simple indication that the vertical structure is marked, when no further details are available. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#marked
    designator:
      type: string
      pattern: ^(?:([A-Z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: A coded identifier associated with the structure, taken from a national or local obstacle registry.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#designator
    placeName:
      type: string
      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: A description of the geographical location where the vertical structure is situated.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#placeName
    dataAssessmentStatus:
      type: string
      anyOf:
      - enum:
        - VERIFIED
        - NOT_VERIFIED
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indication if the data provided for the feature was not subject to the regular data quality assurance process. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#dataAssessmentStatus
    arrestingDevice:
      type: array
      items:
        type: string
        format: uri
      description: 'The VerticalStructure is an arresting device. Reference to the AIXM feature ArrestingGear: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_VerticalStructure.html#arrestingDevice
    location:
      oneOf:
      - type:
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          maxItems: 3
          items:
            type: number
      - type:
          enum:
          - LineString
        coordinates:
          type: array
          minItems: 2
          items:
            type: array
            minItems: 2
            maxItems: 3
            items:
              type: number
      - type:
          enum:
          - Polygon
        coordinates:
          type: array
          items:
            type: array
            minItems: 4
            items:
              type: array
              minItems: 2
              maxItems: 3
              items:
                type: number
      - type:
          enum:
          - MultiPolygon
        coordinates:
          type: array
          items:
            type: array
            items:
              type: array
              minItems: 4
              items:
                type: array
                minItems: 2
                maxItems: 3
                items: {}
      - type:
          enum:
          - MultiLineString
        coordinates:
          type: array
          items:
            type: array
            minItems: 2
            items:
              type: array
              minItems: 2
              maxItems: 3
              items:
                type: number
      description: 'Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the horizontal projection (location, linearExtent or surfaceExtent) of the vertical structure parts, in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.'
      x-ngsi:
        type: GeoProperty
  type: object
  description: All fixed and mobile objects, or parts thereof that extend above the surface of the Earth. Those objects are considered obstacles and are located on an area intended for the surface movement of aircraft or extend above a defined surface intended to protect aircraft in flight. (AIXM 5.2 feature VerticalStructure. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM <<object>> types keep their structure.)
  required:
  - id
  - type
  - identifier
  - validTime
  - interpretation
  x-version: 0.0.1
  x-model-tags: AIXM,Aviation,AeronauticalInformation,Obstacle
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/VerticalStructure/schema.json
  x-license-url: https://spdx.org/licenses/BSD-3-Clause.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### VerticalStructure NGSI-v2 key-values Example

Here is an example of a VerticalStructure in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VerticalStructure:558fefd0-5749-4b8e-9f5a-930dc6c00e68",
  "type": "VerticalStructure",
  "identifier": "558fefd0-5749-4b8e-9f5a-930dc6c00e68",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2019-12-05T00:00:00Z"
  },
  "name": "OBST-EADD-1015",
  "aixmType": "NAVAID",
  "lighted": "YES",
  "markingICAOStandard": "YES",
  "group": "NO",
  "radius": {
    "value": 5,
    "uom": "M"
  },
  "lightingICAOStandard": "YES",
  "part": [
    {
      "verticalExtent": {
        "value": 7.0,
        "uom": "M",
        "accuracy": 0.5
      },
      "type": "NAVAID",
      "constructionStatus": "COMPLETED",
      "markingPattern": "HBANDS",
      "markingFirstColour": "RED",
      "markingSecondColour": "WHITE",
      "mobile": "NO",
      "frangible": "YES",
      "horizontalProjection_location": {
        "geometry": {
          "type": "Point",
          "coordinates": [
            -31.9594606889,
            52.3762998038
          ]
        },
        "horizontalAccuracy": {
          "value": 0.5,
          "uom": "M"
        },
        "elevation": {
          "value": 35.0,
          "uom": "M",
          "accuracy": 0.5
        },
        "geoidUndulation": {
          "value": 11.5,
          "uom": "M"
        },
        "verticalDatum": "EGM_96"
      },
      "lighting": [
        {
          "colour": "RED",
          "type": "OTHER:FLASHING",
          "location": {
            "geometry": {
              "type": "Point",
              "coordinates": [
                -31.9594606889,
                52.3762998038
              ]
            },
            "horizontalAccuracy": {
              "value": 0.5,
              "uom": "M"
            },
            "elevation": {
              "value": 35.0,
              "uom": "M",
              "accuracy": 0.5
            },
            "geoidUndulation": {
              "value": 11.5,
              "uom": "M"
            },
            "verticalDatum": "EGM_96"
          }
        }
      ]
    }
  ],
  "hostedNavaidEquipment": [
    "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
  ],
  "annotation": [
    {
      "propertyName": "horizontalProjection_location",
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "GP 09L",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "markingICAOStandard",
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "marked=YES",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "Obstacle Owner: DONLON MINISTRY OF TRANSPORTATION, 1 Donlon, Phone: 0123 607 1111, email: admin@ministryoftransportation.dl",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "Horizontal resolution is 1/10 sec",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "Vertical resolution is 0.1 m",
            "lang": "ENG"
          }
        }
      ]
    }
  ],
  "lightingAvailability": [
    {
      "timeInterval": [
        {
          "timeReference": "UTC",
          "day": "ANY",
          "dayTil": "ANY",
          "startTime": "00:00",
          "endTime": "00:00",
          "daylightSavingAdjust": "NO",
          "excluded": "NO"
        }
      ],
      "specialDateAuthority": [
        "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
      ],
      "status": "NORMAL"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -31.9594606889,
      52.3762998038
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', VerticalStructure 558fefd0-5749-4b8e-9f5a-930dc6c00e68, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
}
```

</details>

#### VerticalStructure NGSI-v2 normalized Example

Here is an example of a VerticalStructure in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VerticalStructure:558fefd0-5749-4b8e-9f5a-930dc6c00e68",
  "type": "VerticalStructure",
  "identifier": {
    "type": "Text",
    "value": "558fefd0-5749-4b8e-9f5a-930dc6c00e68"
  },
  "validTime": {
    "type": "StructuredValue",
    "value": {
      "beginPosition": "2025-11-01T00:00:00Z"
    }
  },
  "interpretation": {
    "type": "Text",
    "value": "BASELINE"
  },
  "sequenceNumber": {
    "type": "Number",
    "value": 1
  },
  "correctionNumber": {
    "type": "Number",
    "value": 0
  },
  "featureLifetime": {
    "type": "StructuredValue",
    "value": {
      "beginPosition": "2019-12-05T00:00:00Z"
    }
  },
  "name": {
    "type": "Text",
    "value": "OBST-EADD-1015"
  },
  "aixmType": {
    "type": "Text",
    "value": "NAVAID"
  },
  "lighted": {
    "type": "Text",
    "value": "YES"
  },
  "markingICAOStandard": {
    "type": "Text",
    "value": "YES"
  },
  "group": {
    "type": "Text",
    "value": "NO"
  },
  "radius": {
    "type": "StructuredValue",
    "value": {
      "value": 5,
      "uom": "M"
    }
  },
  "lightingICAOStandard": {
    "type": "Text",
    "value": "YES"
  },
  "part": {
    "type": "StructuredValue",
    "value": [
      {
        "verticalExtent": {
          "value": 7.0,
          "uom": "M",
          "accuracy": 0.5
        },
        "type": "NAVAID",
        "constructionStatus": "COMPLETED",
        "markingPattern": "HBANDS",
        "markingFirstColour": "RED",
        "markingSecondColour": "WHITE",
        "mobile": "NO",
        "frangible": "YES",
        "horizontalProjection_location": {
          "geometry": {
            "type": "Point",
            "coordinates": [
              -31.9594606889,
              52.3762998038
            ]
          },
          "horizontalAccuracy": {
            "value": 0.5,
            "uom": "M"
          },
          "elevation": {
            "value": 35.0,
            "uom": "M",
            "accuracy": 0.5
          },
          "geoidUndulation": {
            "value": 11.5,
            "uom": "M"
          },
          "verticalDatum": "EGM_96"
        },
        "lighting": [
          {
            "colour": "RED",
            "type": "OTHER:FLASHING",
            "location": {
              "geometry": {
                "type": "Point",
                "coordinates": [
                  -31.9594606889,
                  52.3762998038
                ]
              },
              "horizontalAccuracy": {
                "value": 0.5,
                "uom": "M"
              },
              "elevation": {
                "value": 35.0,
                "uom": "M",
                "accuracy": 0.5
              },
              "geoidUndulation": {
                "value": 11.5,
                "uom": "M"
              },
              "verticalDatum": "EGM_96"
            }
          }
        ]
      }
    ]
  },
  "hostedNavaidEquipment": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
    ]
  },
  "annotation": {
    "type": "StructuredValue",
    "value": [
      {
        "propertyName": "horizontalProjection_location",
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "GP 09L",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "markingICAOStandard",
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "marked=YES",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "Obstacle Owner: DONLON MINISTRY OF TRANSPORTATION, 1 Donlon, Phone: 0123 607 1111, email: admin@ministryoftransportation.dl",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "Horizontal resolution is 1/10 sec",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "Vertical resolution is 0.1 m",
              "lang": "ENG"
            }
          }
        ]
      }
    ]
  },
  "lightingAvailability": {
    "type": "StructuredValue",
    "value": [
      {
        "timeInterval": [
          {
            "timeReference": "UTC",
            "day": "ANY",
            "dayTil": "ANY",
            "startTime": "00:00",
            "endTime": "00:00",
            "daylightSavingAdjust": "NO",
            "excluded": "NO"
          }
        ],
        "specialDateAuthority": [
          "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
        ],
        "status": "NORMAL"
      }
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -31.9594606889,
        52.3762998038
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', VerticalStructure 558fefd0-5749-4b8e-9f5a-930dc6c00e68, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  }
}
```

</details>

#### VerticalStructure NGSI-LD key-values Example

Here is an example of a VerticalStructure in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VerticalStructure:558fefd0-5749-4b8e-9f5a-930dc6c00e68",
  "type": "VerticalStructure",
  "identifier": "558fefd0-5749-4b8e-9f5a-930dc6c00e68",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2019-12-05T00:00:00Z"
  },
  "name": "OBST-EADD-1015",
  "aixmType": "NAVAID",
  "lighted": "YES",
  "markingICAOStandard": "YES",
  "group": "NO",
  "radius": {
    "value": 5,
    "uom": "M"
  },
  "lightingICAOStandard": "YES",
  "part": [
    {
      "verticalExtent": {
        "value": 7.0,
        "uom": "M",
        "accuracy": 0.5
      },
      "type": "NAVAID",
      "constructionStatus": "COMPLETED",
      "markingPattern": "HBANDS",
      "markingFirstColour": "RED",
      "markingSecondColour": "WHITE",
      "mobile": "NO",
      "frangible": "YES",
      "horizontalProjection_location": {
        "geometry": {
          "type": "Point",
          "coordinates": [
            -31.9594606889,
            52.3762998038
          ]
        },
        "horizontalAccuracy": {
          "value": 0.5,
          "uom": "M"
        },
        "elevation": {
          "value": 35.0,
          "uom": "M",
          "accuracy": 0.5
        },
        "geoidUndulation": {
          "value": 11.5,
          "uom": "M"
        },
        "verticalDatum": "EGM_96"
      },
      "lighting": [
        {
          "colour": "RED",
          "type": "OTHER:FLASHING",
          "location": {
            "geometry": {
              "type": "Point",
              "coordinates": [
                -31.9594606889,
                52.3762998038
              ]
            },
            "horizontalAccuracy": {
              "value": 0.5,
              "uom": "M"
            },
            "elevation": {
              "value": 35.0,
              "uom": "M",
              "accuracy": 0.5
            },
            "geoidUndulation": {
              "value": 11.5,
              "uom": "M"
            },
            "verticalDatum": "EGM_96"
          }
        }
      ]
    }
  ],
  "hostedNavaidEquipment": [
    "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
  ],
  "annotation": [
    {
      "propertyName": "horizontalProjection_location",
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "GP 09L",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "markingICAOStandard",
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "marked=YES",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "Obstacle Owner: DONLON MINISTRY OF TRANSPORTATION, 1 Donlon, Phone: 0123 607 1111, email: admin@ministryoftransportation.dl",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "Horizontal resolution is 1/10 sec",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "Vertical resolution is 0.1 m",
            "lang": "ENG"
          }
        }
      ]
    }
  ],
  "lightingAvailability": [
    {
      "timeInterval": [
        {
          "timeReference": "UTC",
          "day": "ANY",
          "dayTil": "ANY",
          "startTime": "00:00",
          "endTime": "00:00",
          "daylightSavingAdjust": "NO",
          "excluded": "NO"
        }
      ],
      "specialDateAuthority": [
        "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
      ],
      "status": "NORMAL"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -31.9594606889,
      52.3762998038
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', VerticalStructure 558fefd0-5749-4b8e-9f5a-930dc6c00e68, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/VerticalStructure/context.jsonld"
  ]
}
```

</details>

#### VerticalStructure NGSI-LD normalized Example

Here is an example of a VerticalStructure in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:VerticalStructure:558fefd0-5749-4b8e-9f5a-930dc6c00e68",
  "type": "VerticalStructure",
  "identifier": {
    "type": "Property",
    "value": "558fefd0-5749-4b8e-9f5a-930dc6c00e68"
  },
  "validTime": {
    "type": "Property",
    "value": {
      "beginPosition": "2025-11-01T00:00:00Z"
    }
  },
  "interpretation": {
    "type": "Property",
    "value": "BASELINE"
  },
  "sequenceNumber": {
    "type": "Property",
    "value": 1
  },
  "correctionNumber": {
    "type": "Property",
    "value": 0
  },
  "featureLifetime": {
    "type": "Property",
    "value": {
      "beginPosition": "2019-12-05T00:00:00Z"
    }
  },
  "name": {
    "type": "Property",
    "value": "OBST-EADD-1015"
  },
  "aixmType": {
    "type": "Property",
    "value": "NAVAID"
  },
  "lighted": {
    "type": "Property",
    "value": "YES"
  },
  "markingICAOStandard": {
    "type": "Property",
    "value": "YES"
  },
  "group": {
    "type": "Property",
    "value": "NO"
  },
  "radius": {
    "type": "Property",
    "value": {
      "value": 5,
      "uom": "M"
    }
  },
  "lightingICAOStandard": {
    "type": "Property",
    "value": "YES"
  },
  "part": {
    "type": "Property",
    "value": [
      {
        "verticalExtent": {
          "value": 7.0,
          "uom": "M",
          "accuracy": 0.5
        },
        "type": "NAVAID",
        "constructionStatus": "COMPLETED",
        "markingPattern": "HBANDS",
        "markingFirstColour": "RED",
        "markingSecondColour": "WHITE",
        "mobile": "NO",
        "frangible": "YES",
        "horizontalProjection_location": {
          "geometry": {
            "type": "Point",
            "coordinates": [
              -31.9594606889,
              52.3762998038
            ]
          },
          "horizontalAccuracy": {
            "value": 0.5,
            "uom": "M"
          },
          "elevation": {
            "value": 35.0,
            "uom": "M",
            "accuracy": 0.5
          },
          "geoidUndulation": {
            "value": 11.5,
            "uom": "M"
          },
          "verticalDatum": "EGM_96"
        },
        "lighting": [
          {
            "colour": "RED",
            "type": "OTHER:FLASHING",
            "location": {
              "geometry": {
                "type": "Point",
                "coordinates": [
                  -31.9594606889,
                  52.3762998038
                ]
              },
              "horizontalAccuracy": {
                "value": 0.5,
                "uom": "M"
              },
              "elevation": {
                "value": 35.0,
                "uom": "M",
                "accuracy": 0.5
              },
              "geoidUndulation": {
                "value": 11.5,
                "uom": "M"
              },
              "verticalDatum": "EGM_96"
            }
          }
        ]
      }
    ]
  },
  "hostedNavaidEquipment": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Glidepath:5cf6c6ef-f7db-4c63-9f7b-c442529bed0d"
    ]
  },
  "annotation": {
    "type": "Property",
    "value": [
      {
        "propertyName": "horizontalProjection_location",
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "GP 09L",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "markingICAOStandard",
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "marked=YES",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "Obstacle Owner: DONLON MINISTRY OF TRANSPORTATION, 1 Donlon, Phone: 0123 607 1111, email: admin@ministryoftransportation.dl",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "Horizontal resolution is 1/10 sec",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "Vertical resolution is 0.1 m",
              "lang": "ENG"
            }
          }
        ]
      }
    ]
  },
  "lightingAvailability": {
    "type": "Property",
    "value": [
      {
        "timeInterval": [
          {
            "timeReference": "UTC",
            "day": "ANY",
            "dayTil": "ANY",
            "startTime": "00:00",
            "endTime": "00:00",
            "daylightSavingAdjust": "NO",
            "excluded": "NO"
          }
        ],
        "specialDateAuthority": [
          "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
        ],
        "status": "NORMAL"
      }
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -31.9594606889,
        52.3762998038
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', VerticalStructure 558fefd0-5749-4b8e-9f5a-930dc6c00e68, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/VerticalStructure/context.jsonld"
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
