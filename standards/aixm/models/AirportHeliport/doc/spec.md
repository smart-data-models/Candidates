<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AirportHeliport
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A defined area on land or water (including any buildings, installations and equipment) intended to be used either wholly or in part for the arrival, departure and surface movement of aircraft/helicopters. (AIXM 5.2 feature AirportHeliport. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM &lt;&lt;object&gt;&gt; types keep their structure.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:AirportHeliport:&lt;gml:identifier UUID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AirportHeliport'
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
- `designator[string]`: A designator for an airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#designator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#designator)
- `name[string]`: The primary official name of an airport/heliport as designated by an appropriate authority. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#name](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#name)
- `locationIndicatorICAO[string]`: The International Civil Aviation Organization (ICAO) location indicator of the airport/heliport, as listed in ICAO DOC 7910. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#locationIndicatorICAO](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#locationIndicatorICAO)
- `designatorIATA[string]`: The identifier that is assigned to a location in accordance with rules (resolution 767) governed by the International Air Transport Association (IATA). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#designatorIATA](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#designatorIATA)
- `aixmType[string]`: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). The type of airport/heliport. For example, aerodrome only, combined aerodrome/heliport or simple landing site. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#type](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#type)
- `certifiedICAO[string]`: The airport/heliport conformity to applicable ICAO safety regulatory requirements. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certifiedICAO](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certifiedICAO)
- `privateUse[string]`: An airport or heliport not open for the public. Only for the use of the owners. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#privateUse](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#privateUse)
- `controlType[string]`: The primary organization type in terms of civil or military, which controls the airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#controlType](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#controlType)
- `fieldElevation[object]`: The vertical distance above Mean Sea Level (MSL) of the highest point of the landing area. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#fieldElevation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#fieldElevation)
  - `value[*]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `verticalDatum[string]`: A reference surface with respect to which elevations and/or depths are specified at the airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#verticalDatum](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#verticalDatum)
- `magneticVariation[object]`: The angular difference between True North and Magnetic North measured at a given position and date. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#magneticVariation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#magneticVariation)
  - `value[number]`
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `dateMagneticVariation[string]`: The date on which an associated magnetic variation was measured at the airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#dateMagneticVariation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#dateMagneticVariation)
- `magneticVariationChange[object]`: The annual rate of change of the magnetic variation at a specified airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#magneticVariationChange](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#magneticVariationChange)
  - `value[number]`
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `referenceTemperature[object]`: The monthly mean of the daily maximum temperatures for the hottest month of the year at an airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#referenceTemperature](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#referenceTemperature)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for temperature.
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `altimeterCheckLocation[string]`: The availability of a point or area designated at an airport/heliport where the checking of an altimeter system can be accomplished. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#altimeterCheckLocation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#altimeterCheckLocation)
- `secondaryPowerSupply[string]`: The availability of emergency power supply for the airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#secondaryPowerSupply](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#secondaryPowerSupply)
- `windDirectionIndicator[string]`: The availability of a device, at the airport/heliport, that indicates the direction and the intensity of the wind. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#windDirectionIndicator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#windDirectionIndicator)
- `landingDirectionIndicator[string]`: The availability of a device that indicates visually the direction currently designated for landing and for take-off. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#landingDirectionIndicator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#landingDirectionIndicator)
- `transitionAltitude[object]`: The altitude at or below which the vertical position of an aircraft is controlled by reference to altitudes at the airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#transitionAltitude](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#transitionAltitude)
  - `value[*]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for a vertical distance. For example, Flight Level, metres, feet.
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `transitionLevel[object]`: The lowest flight level available for use above the transition altitude at the airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#transitionLevel](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#transitionLevel)
  - `value[integer]`
  - `uom[string]`: XML attribute uom: Unit of measurement Unit of measurement for flight levels.
- `lowestTemperature[object]`: The monthly mean of the daily minimum temperatures for the coldest month of the year at an airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#lowestTemperature](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#lowestTemperature)
  - `value[number]`
  - `uom[string]`: XML attribute uom: Unit of measurement A unit of measurement for temperature.
  - `accuracy[number]`: XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.
- `abandoned[string]`: An indicator that the airport/heliport is no longer in operational use, but it's infrastructure is still present and visible from the air. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#abandoned](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#abandoned)
- `certificationDate[date]`: The date when the airport/heliport certification has been issued by the supervising authority. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certificationDate](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certificationDate)
- `certificationExpirationDate[date]`: The date when the airport/heliport certification will become invalid. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certificationExpirationDate](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certificationExpirationDate)
- `contaminant[array]`: Overall contamination of an airport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#contaminant](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#contaminant)
- `servedCity[array]`: Identifies the Cities that the Airport serves. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#servedCity](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#servedCity)
- `responsibleOrganisation[array]`: The organisation which is responsible for managing the airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#responsibleOrganisation](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#responsibleOrganisation)
- `ARP[object]`: Identifies the Airport Reference Point. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#ARP](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#ARP)
  - `geometry[object]`: The GML geometry of the AIXM ElevatedPoint (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
  - `elevation[object]`: The vertical distance of the point measured from Mean Sea Level (MSL)
  - `geoidUndulation[object]`: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the point
  - `verticalDatum[string]`: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a point, are made as basis for measuring elevations.
  - `horizontalAccuracy[object]`: The difference between the recorded horizontal coordinates of a point and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
  - `annotation[array]`: annotation
- `aviationBoundary[object]`: Defines the Airport boundaries. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#aviationBoundary](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#aviationBoundary)
  - `geometry[*]`: The GML geometry of the AIXM ElevatedSurface (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
  - `elevation[object]`: The vertical distance of the surface level measured from Mean Sea Level (MSL)
  - `geoidUndulation[object]`: The distance of the geoid above (positive) or below (negative) the mathematical reference ellipsoid at the location of the surface
  - `verticalDatum[string]`: The set of reference points or a mathematical model of the Earth's surface (a datum) against which vertical position measurements of a surface, are made as basis for measuring elevations.
  - `horizontalAccuracy[object]`: The difference between the recorded horizontal coordinates of a surface and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
  - `annotation[array]`: annotation
- `altimeterSource[array]`: Indicates the Altimeter Source(s) located at a particular AirportHeliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#altimeterSource](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#altimeterSource)
- `contact[array]`: Identifies the Airport Contact. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#contact](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#contact)
- `availability[array]`: Information about the operational status of the airport/heliport. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#availability](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#availability)
- `annotation[array]`: . Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#annotation.](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#annotation.)
- `timeZone[string]`: The indication of the time reference system in which an airport/heliport resides. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#timeZone](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#timeZone)
- `segmentedCircleMarker[string]`: The indication of the presence of a segmented circle marker system at an airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#segmentedCircleMarker](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#segmentedCircleMarker)
- `location[*]`: Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the ARP (aerodrome reference point, ElevatedPoint), in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.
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
AirportHeliport:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:AirportHeliport:<gml:identifier UUID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - AirportHeliport
      description: NGSI-LD Entity type. It must be equal to 'AirportHeliport'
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
    designator:
      type: string
      pattern: ^(?:([A-Z]|\d)*)$
      minLength: 3
      maxLength: 6
      description: A designator for an airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#designator
    name:
      type: string
      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: The primary official name of an airport/heliport as designated by an appropriate authority.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#name
    locationIndicatorICAO:
      type: string
      pattern: ^(?:[A-Z]*)$
      minLength: 4
      maxLength: 4
      description: The International Civil Aviation Organization (ICAO) location indicator of the airport/heliport, as listed in ICAO DOC 7910.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#locationIndicatorICAO
    designatorIATA:
      type: string
      pattern: ^(?:[A-Z]*)$
      minLength: 3
      maxLength: 3
      description: The identifier that is assigned to a location in accordance with rules (resolution 767) governed by the International Air Transport Association (IATA).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#designatorIATA
    aixmType:
      type: string
      anyOf:
      - enum:
        - AD
        - AH
        - HP
        - LS
        - BP
        - SPB
        - UL
        - GP
        - SPACE
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). The type of airport/heliport. For example, aerodrome only, combined aerodrome/heliport or simple landing site. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#type
    certifiedICAO:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The airport/heliport conformity to applicable ICAO safety regulatory requirements. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certifiedICAO
    privateUse:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An airport or heliport not open for the public. Only for the use of the owners. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#privateUse
    controlType:
      type: string
      anyOf:
      - enum:
        - CIVIL
        - MIL
        - JOINT
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The primary organization type in terms of civil or military, which controls the airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#controlType
    fieldElevation:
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
      description: The vertical distance above Mean Sea Level (MSL) of the highest point of the landing area
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#fieldElevation
        units: given by uom.
    verticalDatum:
      type: string
      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: A reference surface with respect to which elevations and/or depths are specified at the airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#verticalDatum
    magneticVariation:
      type: object
      properties:
        value:
          type: number
          minimum: -180
          maximum: 180
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The angular difference between True North and Magnetic North measured at a given position and date.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#magneticVariation
    dateMagneticVariation:
      type: string
      pattern: ^(?:[1-9][0-9][0-9][0-9])$
      description: The date on which an associated magnetic variation was measured at the airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#dateMagneticVariation
    magneticVariationChange:
      type: object
      properties:
        value:
          type: number
          minimum: -180
          maximum: 180
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The annual rate of change of the magnetic variation at a specified airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#magneticVariationChange
    referenceTemperature:
      type: object
      properties:
        value:
          type: number
        uom:
          type: string
          anyOf:
          - enum:
            - C
            - F
            - K
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for temperature.'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The monthly mean of the daily maximum temperatures for the hottest month of the year at an airport/heliport
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#referenceTemperature
        units: given by uom.
    altimeterCheckLocation:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The availability of a point or area designated at an airport/heliport where the checking of an altimeter system can be accomplished. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#altimeterCheckLocation
    secondaryPowerSupply:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The availability of emergency power supply for the airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#secondaryPowerSupply
    windDirectionIndicator:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The availability of a device, at the airport/heliport, that indicates the direction and the intensity of the wind. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#windDirectionIndicator
    landingDirectionIndicator:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The availability of a device that indicates visually the direction currently designated for landing and for take-off. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#landingDirectionIndicator
    transitionAltitude:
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
      description: The altitude at or below which the vertical position of an aircraft is controlled by reference to altitudes at the airport/heliport
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#transitionAltitude
        units: given by uom.
    transitionLevel:
      type: object
      properties:
        value:
          type: integer
          minimum: 0
          maximum: 999
        uom:
          type: string
          anyOf:
          - enum:
            - FL
            - SM
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement Unit of measurement for flight levels.'
      required:
      - value
      additionalProperties: false
      description: The lowest flight level available for use above the transition altitude at the airport/heliport
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#transitionLevel
        units: given by uom.
    lowestTemperature:
      type: object
      properties:
        value:
          type: number
        uom:
          type: string
          anyOf:
          - enum:
            - C
            - F
            - K
          - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
          description: 'XML attribute uom: Unit of measurement A unit of measurement for temperature.'
        accuracy:
          type: number
          minimum: 0
          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
      required:
      - value
      additionalProperties: false
      description: The monthly mean of the daily minimum temperatures for the coldest month of the year at an airport/heliport
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#lowestTemperature
        units: given by uom.
    abandoned:
      type: string
      anyOf:
      - enum:
        - 'YES'
        - 'NO'
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: An indicator that the airport/heliport is no longer in operational use, but it's infrastructure is still present and visible from the air. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#abandoned
    certificationDate:
      type: string
      format: date
      description: The date when the airport/heliport certification has been issued by the supervising authority.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certificationDate
    certificationExpirationDate:
      type: string
      format: date
      description: The date when the airport/heliport certification will become invalid.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#certificationExpirationDate
    contaminant:
      type: array
      items:
        type: object
        description: AIXM <<object>> AirportHeliportContamination. The presence or removal of hazardous conditions due to snow, ice, slush, water, etc. on airport/heliport surfaces.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliportContamination.html
        properties:
          observationTime:
            type: string
            format: date-time
            description: The date and time of surface contamination measurement completion.
          depth:
            type: object
            properties:
              value:
                type: number
              uom:
                type: string
                anyOf:
                - enum:
                  - MM
                  - CM
                  - IN
                  - FT
                - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                description: 'XML attribute uom: Unit of measurement Unit of measurement for depth.'
              accuracy:
                type: number
                minimum: 0
                description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
            required:
            - value
            additionalProperties: false
            description: The depth of the contamination on the surface
            x-ngsi:
              units: given by uom.
          frictionCoefficient:
            type: number
            description: The average ratio of the weight of an object being moved along an airport/heliport surface with contamination and the force that maintains contact between the object and that surface.
          frictionEstimation:
            type: string
            anyOf:
            - enum:
              - GOOD
              - MEDIUM_GOOD
              - MEDIUM
              - MEDIUM_POOR
              - POOR
              - UNRELIABLE
              - RWYCC_0
              - RWYCC_1
              - RWYCC_2
              - RWYCC_3
              - RWYCC_4
              - RWYCC_5
              - RWYCC_6
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: A qualitative estimate of the friction on an airport/heliport surface with contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          frictionDevice:
            type: string
            anyOf:
            - enum:
              - BRD
              - GRT
              - MUM
              - RFT
              - SFH
              - SFL
              - SKH
              - SKL
              - TAP
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The type of equipment used to determine the friction coefficient of an airport/heliport surface with contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          obscuredLights:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that the surface lights are obscured by surface contamination. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          furtherClearanceTime:
            type: string
            pattern: ^(?:(([0-1][0-9]|2[0-3]):[0-5][0-9])|(24:00))$
            description: The time when it is expected to complete further clearance of an airport/heliport surface with contamination.
          furtherTotalClearance:
            type: string
            anyOf:
            - enum:
              - 'YES'
              - 'NO'
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates that further total clearance of an airport/heliport surface with contamination is expected. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          nextObservationTime:
            type: string
            format: date-time
            description: The date and time of surface contamination measurement completion.
          proportion:
            type: number
            minimum: 0
            maximum: 100
            description: The percentage of the contaminated area of the overall extent of the surface.
          criticalRidge:
            type: array
            items:
              type: object
              description: AIXM <<object>> Ridge. Describes ridges of deposited material (such as a snow-bank) to the left or right of the runway (relative to the runway direction with the lowest designation number).
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Ridge.html
              properties:
                side:
                  type: string
                  anyOf:
                  - enum:
                    - LEFT
                    - RIGHT
                    - BOTH
                    - CENTRE
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The side of the runway where the ridge of deposited material is located. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                distance:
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
                  description: Distance of the ridge of deposited material from the edge of the movement area
                  x-ngsi:
                    units: given by uom.
                depth:
                  type: object
                  properties:
                    value:
                      type: number
                    uom:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: 'XML attribute uom: Unit of measurement Unit of measurement for depth.'
                    accuracy:
                      type: number
                      minimum: 0
                      description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                  required:
                  - value
                  additionalProperties: false
                  description: Height of the ridges of deposited material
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
            description: Identifies the critical bank associated to the contaminant.
          layer:
            type: array
            items:
              type: object
              description: AIXM <<object>> SurfaceContaminationLayer. An operationally significant contaminant of homogeneous type such as snow, ice, slush, water, sand, etc., which is present on a large surface of the airport/heliport area.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_SurfaceContaminationLayer.html
              properties:
                layerOrder:
                  type: integer
                  minimum: 0
                  description: The order of the layer (starting from the uppermost, towards the movement area surface), in case overlapping contaminants are present.
                type:
                  type: string
                  anyOf:
                  - enum:
                    - NONE
                    - WATER
                    - FROST
                    - DRY_SNOW
                    - WET_SNOW
                    - SLUSH
                    - ICE
                    - COMPACT_SNOW
                    - RUT
                    - ASH
                    - SAND
                    - OIL
                    - RUBBER
                    - GRAS
                    - DRY
                    - STANDING_WATER
                    - SLIPPERY_WET
                    - PREPARED_WINTER_RWY
                    - WET
                    - WET_ICE
                    - DRIFTING_SNOW
                    - LOOSE_SAND
                    - CHEMICAL_TREATMENT
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The type of contaminating substance on the movement area surface. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                extent:
                  type: array
                  items:
                    type: object
                    description: AIXM geometry ElevatedSurface. A 2-dimensional primitive and is composed of one or more surface patches as specified in ISO 19107:2003, 6.3.17.1, which is extended with properties that represent the vertical position (elevation, datum, accuracy).
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_ElevatedSurface.html
                    properties:
                      geometry:
                        oneOf:
                        - type: object
                          properties:
                            type:
                              enum:
                              - Polygon
                            coordinates:
                              type: array
                              items: {}
                          required:
                          - type
                          - coordinates
                        - type: object
                          properties:
                            type:
                              enum:
                              - MultiPolygon
                            coordinates:
                              type: array
                              items: {}
                          required:
                          - type
                          - coordinates
                        description: The GML geometry of the AIXM ElevatedSurface (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
                      elevation:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The vertical distance of the surface level measured from Mean Sea Level (MSL)
                        x-ngsi:
                          units: given by uom.
                      geoidUndulation:
                        type: object
                        properties:
                          value: {}
                          uom: {}
                          accuracy: {}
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
                          value: {}
                          uom: {}
                          accuracy: {}
                        required:
                        - value
                        additionalProperties: false
                        description: The difference between the recorded horizontal coordinates of a surface and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
                        x-ngsi:
                          units: given by uom.
                      annotation:
                        type: array
                        items:
                          $ref: '#/$defs/Note'
                        description: annotation
                    required:
                    - geometry
                    additionalProperties: false
                  description: The surface covered by the contamination. For runways this can be a runway third, such as in the current SNOWTAM reporting style..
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
            description: A layer of contaminant.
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
        additionalProperties: false
      description: Overall contamination of an airport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#contaminant
    servedCity:
      type: array
      items:
        type: object
        description: AIXM <<object>> City. A city or location that may be served by an airport/heliport.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_City.html
        properties:
          name:
            type: string
            pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
            minLength: 1
            maxLength: 60
            description: The name of the city or town the airport/heliport is serving.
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
        additionalProperties: false
      description: Identifies the Cities that the Airport serves.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#servedCity
    responsibleOrganisation:
      type: array
      items:
        type: object
        description: AIXM <<object>> AirportHeliportResponsibilityOrganisation. Characterises the role of the organisation or authority which is responsible for the airport/heliport
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliportResponsibilityOrganisation.html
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
          role:
            type: string
            anyOf:
            - enum:
              - OWN
              - OPERATE
              - SUPERVISE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication of the responsibility that the Organization or Authority has over the facility. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          theOrganisationAuthority:
            type: string
            format: uri
            description: 'Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
        additionalProperties: false
      description: The organisation which is responsible for managing the airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#responsibleOrganisation
    ARP:
      type: object
      description: Identifies the Airport Reference Point.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#ARP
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
          description: annotation
      required:
      - geometry
      additionalProperties: false
    aviationBoundary:
      type: object
      description: Defines the Airport boundaries.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#aviationBoundary
      properties:
        geometry:
          oneOf:
          - type: object
            properties:
              type:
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
            required:
            - type
            - coordinates
          - type: object
            properties:
              type:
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
            required:
            - type
            - coordinates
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
          description: annotation
      required:
      - geometry
      additionalProperties: false
    altimeterSource:
      type: array
      items:
        type: object
        description: AIXM <<object>> AltimeterSource. Information about the location and source of the altimeter setting.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AltimeterSource.html
        properties:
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
          rank:
            type: string
            anyOf:
            - enum:
              - PRIMARY
              - ALTERNATE
              - EMERG
              - GUARD
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: An indication of the priority level of the altimeter setting source. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          relativeLocation:
            type: string
            anyOf:
            - enum:
              - LOCAL
              - REMOTE
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: The relative position of the altimeter setting source. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          distance:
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
            description: The distance to the altimeter setting source, if applicable
            x-ngsi:
              units: given by uom.
          altimeterData:
            type: string
            format: uri
            description: 'The equipment or device that provides the altimeter setting information. Reference to the AIXM feature WeatherSource: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
        additionalProperties: false
      description: Indicates the Altimeter Source(s) located at a particular AirportHeliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#altimeterSource
    contact:
      type: array
      items:
        type: object
        description: AIXM <<object>> ContactInformation. Information required to enable contact with the responsible person and/or organisation.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_ContactInformation.html
        properties:
          name:
            type: string
            pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
            minLength: 1
            maxLength: 60
            description: The official name of the contact.
          title:
            type: string
            pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
            minLength: 1
            maxLength: 60
            description: The official title of the contact.
          address:
            type: array
            items:
              type: object
              description: AIXM <<object>> PostalAddress. Physical address at which the organization or individual may be contacted.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_PostalAddress.html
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
                          value: {}
                          uom: {}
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
                          value: {}
                          uom: {}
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
                          $ref: '#/$defs/Note'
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
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
                specialDateAuthority:
                  type: array
                  items:
                    type: string
                    format: uri
                  description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                deliveryPoint:
                  type: string
                  minLength: 1
                  maxLength: 500
                  description: The street address portion of the physical address for an organisation or individual.
                city:
                  type: string
                  pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                  minLength: 1
                  maxLength: 60
                  description: The city portion of the physical address for an organisation or individual.
                administrativeArea:
                  type: string
                  pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                  minLength: 1
                  maxLength: 60
                  description: The state or province of an organisation's or individual's physical address.
                postalCode:
                  type: string
                  pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                  minLength: 1
                  maxLength: 60
                  description: The ZIP or other postal code portion of the physical address for an organisation or individual.
                country:
                  type: string
                  pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                  minLength: 1
                  maxLength: 60
                  description: The country name portion of the physical address for an organisation or individual.
              additionalProperties: false
            description: A postal address for the contact.
          networkNode:
            type: array
            items:
              type: object
              description: AIXM <<object>> OnlineContact. On-line or Network information that can be used to contact the individual or organisation, including eMail address and web site page.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_OnlineContact.html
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
                          value: {}
                          uom: {}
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
                          value: {}
                          uom: {}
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
                          $ref: '#/$defs/Note'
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
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
                specialDateAuthority:
                  type: array
                  items:
                    type: string
                    format: uri
                  description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                network:
                  type: string
                  anyOf:
                  - enum:
                    - AFTN
                    - AMHS
                    - INTERNET
                    - SITA
                    - ACARS
                    - ADNS
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The official name of the telecommunication network on which a contact's online resource is located. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                linkage:
                  type: string
                  minLength: 1
                  maxLength: 500
                  description: A contact's location (address) for on-line access using a Uniform Resource Locator address or similar addressing scheme such as http://www.statkart.no/isotc211 .
                protocol:
                  type: string
                  pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                  minLength: 1
                  maxLength: 60
                  description: The connection protocol to be used for accessing an contact's online resource.
                eMail:
                  type: string
                  minLength: 1
                  maxLength: 500
                  description: The address of the electronic mailbox of the responsible organisation or individual.
              additionalProperties: false
            description: A direct link for the contact, over a data communication network.
          phoneFax:
            type: array
            items:
              type: object
              description: AIXM <<object>> TelephoneContact. Telephone numbers at which the organisation or individual may be contacted.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_TelephoneContact.html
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
                          value: {}
                          uom: {}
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
                          value: {}
                          uom: {}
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
                          $ref: '#/$defs/Note'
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
                          $ref: '#/$defs/LinguisticNote'
                        description: The Note written linguistically.
                    additionalProperties: false
                  description: annotation
                specialDateAuthority:
                  type: array
                  items:
                    type: string
                    format: uri
                  description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                voice:
                  type: string
                  pattern: ^(?:(\+)?[0-9\s\-\(\)]+)$
                  description: The telephone number by which individuals can speak to the responsible organisation or individual.
                facsimile:
                  type: string
                  pattern: ^(?:(\+)?[0-9\s\-\(\)]+)$
                  description: The telephone number of a facsimile machine for the responsible organisation or individual.
                type:
                  type: string
                  anyOf:
                  - enum:
                    - LANDLINE
                    - MOBILE
                    - SATVOICE
                    - VOIP
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The technology that enables the telephone voice communication. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
              additionalProperties: false
            description: A phone or fax number for the contact.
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
        additionalProperties: false
      description: Identifies the Airport Contact.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#contact
    availability:
      type: array
      items:
        type: object
        description: AIXM <<object>> AirportHeliportAvailability. Information about the operational status of the airport/heliport.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliportAvailability.html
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
          operationalStatus:
            type: string
            anyOf:
            - enum:
              - NORMAL
              - LIMITED
              - CLOSED
              - EXTENDED
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: Indicates the availability of the airport/heliport for specific flight operations. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          warning:
            type: string
            anyOf:
            - enum:
              - WIP
              - EQUIP
              - BIRD
              - ANIMAL
              - RUBBER_REMOVAL
              - PARKED_ACFT
              - RESURFACING
              - PAVING
              - PAINTING
              - INSPECTION
              - GRASS_CUTTING
              - CALIBRATION
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: A reason for caution when operating at the airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          usage:
            type: array
            items:
              type: object
              description: AIXM <<object>> AirportHeliportUsage. A rule governing the usage of an airport/heliport.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliportUsage.html
              properties:
                type:
                  type: string
                  anyOf:
                  - enum:
                    - PERMIT
                    - CONDITIONAL
                    - FORBID
                    - RESERV
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: The nature of the limitation (such as a permission or an interdiction) which determine rules for usage of an airport/heliport or one of its surfaces. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                priorPermission:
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
                  description: 'For a Conditional Permission, this indicates that a prior permission is required. Positive values indicate prior permission required before using the airport movement area. Note: this can only be specified for limitations of type ''conditional permission'''
                  x-ngsi:
                    units: given by uom.
                contact:
                  type: array
                  items:
                    type: object
                    description: AIXM <<object>> ContactInformation. Information required to enable contact with the responsible person and/or organisation.
                    x-ngsi:
                      model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_ContactInformation.html
                    properties:
                      name:
                        type: string
                        pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                        minLength: 1
                        maxLength: 60
                        description: The official name of the contact.
                      title:
                        type: string
                        pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
                        minLength: 1
                        maxLength: 60
                        description: The official title of the contact.
                      address:
                        type: array
                        items:
                          $ref: '#/$defs/PostalAddress'
                        description: A postal address for the contact.
                      networkNode:
                        type: array
                        items:
                          $ref: '#/$defs/OnlineContact'
                        description: A direct link for the contact, over a data communication network.
                      phoneFax:
                        type: array
                        items:
                          $ref: '#/$defs/TelephoneContact'
                        description: A phone or fax number for the contact.
                      annotation:
                        type: array
                        items:
                          $ref: '#/$defs/Note'
                        description: annotation
                    additionalProperties: false
                  description: The contact information for a person or group.
                selection:
                  type: object
                  description: The selection of flights, environmental conditions and times for which the usage is specified.
                  properties:
                    timeInterval:
                      type: array
                      items: {}
                      description: A component of the schedule.
                    annotation:
                      type: array
                      items: {}
                      description: annotation
                    specialDateAuthority:
                      type: array
                      items: {}
                      description: 'Indicates that the SpecialDates associated with the related OrganisationAuthority are applicable to the schedule definition. Reference to the AIXM feature OrganisationAuthority: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                    logicalOperator:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: The type of operation combining an elementary condition or a previously defined combination with other elementary conditions or previously defined combinations. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    weather:
                      type: array
                      items: {}
                      description: Weather conditions for which the usage is specified.
                    aircraft:
                      type: array
                      items: {}
                      description: A type of aircraft for which the usage is specified.
                    flight:
                      type: array
                      items: {}
                      description: A type of flight for which the usage is specified.
                    subCondition:
                      type: array
                      items: {}
                      description: A preceding combination of conditions.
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
                operation:
                  type: string
                  anyOf:
                  - enum:
                    - LANDING
                    - TAKEOFF
                    - TOUCHGO
                    - TRAIN_APPROACH
                    - ALTN_LANDING
                    - AIRSHOW
                    - ALL
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: A type of activity for which an Airport/Heliport usage rule is specified. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
              additionalProperties: false
            description: Rule which regulates the usage of the AirportHeliport.
        additionalProperties: false
      description: Information about the operational status of the airport/heliport.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#availability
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
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#annotation.
    timeZone:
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
      description: The indication of the time reference system in which an airport/heliport resides. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#timeZone
    segmentedCircleMarker:
      type: string
      anyOf:
      - enum:
        - 'NO'
        - 'YES'
        - YES_LIGHTED
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: The indication of the presence of a segmented circle marker system at an airport/heliport. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AirportHeliport.html#segmentedCircleMarker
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
      description: 'Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the ARP (aerodrome reference point, ElevatedPoint), in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.'
      x-ngsi:
        type: GeoProperty
  type: object
  description: A defined area on land or water (including any buildings, installations and equipment) intended to be used either wholly or in part for the arrival, departure and surface movement of aircraft/helicopters. (AIXM 5.2 feature AirportHeliport. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM <<object>> types keep their structure.)
  required:
  - id
  - type
  - identifier
  - validTime
  - interpretation
  x-version: 0.0.1
  x-model-tags: AIXM,Aviation,AeronauticalInformation,Aerodrome
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/AirportHeliport/schema.json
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

#### AirportHeliport NGSI-v2 key-values Example

Here is an example of a AirportHeliport in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "type": "AirportHeliport",
  "identifier": "1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2009-01-01T00:00:00Z"
  },
  "designator": "EADD",
  "name": "DONLON/INTL.",
  "locationIndicatorICAO": "EADD",
  "designatorIATA": "DLN",
  "aixmType": "AH",
  "certifiedICAO": "YES",
  "privateUse": "NO",
  "controlType": "CIVIL",
  "fieldElevation": {
    "value": 30,
    "uom": "M",
    "accuracy": 0.1
  },
  "verticalDatum": "EGM_96",
  "magneticVariation": {
    "value": -3.0,
    "accuracy": 1
  },
  "dateMagneticVariation": "1990",
  "magneticVariationChange": {
    "value": 0.03
  },
  "referenceTemperature": {
    "value": 21.0,
    "uom": "C"
  },
  "altimeterCheckLocation": "YES",
  "secondaryPowerSupply": "YES",
  "windDirectionIndicator": "YES",
  "landingDirectionIndicator": "YES",
  "transitionAltitude": {
    "value": 3500,
    "uom": "FT"
  },
  "lowestTemperature": {
    "value": -5.0,
    "uom": "C"
  },
  "abandoned": "NO",
  "certificationDate": "2009-01-01",
  "servedCity": [
    {
      "name": "DONLON"
    }
  ],
  "responsibleOrganisation": [
    {
      "role": "OPERATE",
      "theOrganisationAuthority": "urn:ngsi-ld:OrganisationAuthority:1e1bdf59-3dd6-4f96-9166-e6095e7231fc"
    }
  ],
  "ARP": {
    "geometry": {
      "type": "Point",
      "coordinates": [
        -31.94944444,
        52.37166667
      ]
    },
    "horizontalAccuracy": {
      "value": 0.1,
      "uom": "M"
    },
    "elevation": {
      "value": 30,
      "uom": "M",
      "accuracy": 0.1
    },
    "geoidUndulation": {
      "value": 12,
      "uom": "M"
    },
    "verticalDatum": "EGM_96"
  },
  "aviationBoundary": {
    "geometry": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            -31.9074597937666,
            52.3822470371762
          ],
          [
            -31.9144889649634,
            52.3818188550575
          ],
          [
            -31.9237300390958,
            52.3812538261666
          ],
          [
            -31.9322923896424,
            52.3807311317237
          ],
          [
            -31.9421337580615,
            52.3801303511321
          ],
          [
            -31.9514777317629,
            52.3795599271567
          ],
          [
            -31.958396891073,
            52.3791375267028
          ],
          [
            -31.9630483808547,
            52.3788535605883
          ],
          [
            -31.9685402534686,
            52.3785182879742
          ],
          [
            -31.9748094603085,
            52.3781355569265
          ],
          [
            -31.974228168312,
            52.3745897042406
          ],
          [
            -31.9736974930085,
            52.3713523622993
          ],
          [
            -31.9732103728696,
            52.3683805162524
          ],
          [
            -31.9727679622374,
            52.3656812636639
          ],
          [
            -31.9721406921716,
            52.3618538550198
          ],
          [
            -31.9627691254211,
            52.3625038542097
          ],
          [
            -31.9548642519843,
            52.3630515065939
          ],
          [
            -31.9470884602563,
            52.3635905358198
          ],
          [
            -31.9394395333169,
            52.3641207641774
          ],
          [
            -31.9324407447419,
            52.3646059189655
          ],
          [
            -31.9247133040712,
            52.3651415775998
          ],
          [
            -31.9215979580969,
            52.3653575284866
          ],
          [
            -31.9138690523474,
            52.3658944641407
          ],
          [
            -31.9074597937666,
            52.3822470371762
          ]
        ]
      ]
    },
    "horizontalAccuracy": {
      "value": 0.5,
      "uom": "M"
    }
  },
  "contact": [
    {
      "name": "DONLON INTERNATIONAL AIRPORT",
      "title": "AIRPORT OPERATOR",
      "address": [
        {
          "deliveryPoint": "4 W",
          "city": "DONLON",
          "country": "REPUBLIC OF DONLON"
        }
      ],
      "networkNode": [
        {
          "network": "AFTN",
          "linkage": "EADDYDYX"
        },
        {
          "network": "INTERNET",
          "linkage": "www.donlonairport.com",
          "eMail": "admin@donlonairport.com"
        }
      ],
      "phoneFax": [
        {
          "voice": "01238282",
          "facsimile": "01238292"
        }
      ]
    }
  ],
  "availability": [
    {
      "operationalStatus": "NORMAL",
      "usage": [
        {
          "type": "PERMIT",
          "selection": {
            "timeInterval": [
              {
                "timeReference": "UTC",
                "day": "WORK_DAY",
                "startTime": "06:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SAT",
                "startTime": "07:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SUN",
                "startTime": "07:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "HOL",
                "startTime": "07:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              }
            ],
            "specialDateAuthority": [
              "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
            ],
            "logicalOperator": "AND",
            "flight": [
              {
                "rule": "ALL"
              }
            ],
            "subCondition": [
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "origin": "INTL"
                  },
                  {
                    "origin": "NTL"
                  }
                ]
              },
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "purpose": "SCHEDULED"
                  },
                  {
                    "purpose": "NON_SCHEDULED"
                  },
                  {
                    "purpose": "PRIVATE"
                  }
                ]
              }
            ]
          },
          "operation": "ALL"
        },
        {
          "type": "CONDITIONAL",
          "selection": {
            "timeInterval": [
              {
                "timeReference": "UTC",
                "day": "WORK_DAY",
                "startTime": "00:00",
                "endTime": "06:00",
                "daylightSavingAdjust": "NO",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "WORK_DAY",
                "dayTil": "AFT_WORK_DAY",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SAT",
                "startTime": "00:00",
                "endTime": "07:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SAT",
                "dayTil": "SUN",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SUN",
                "startTime": "00:00",
                "endTime": "07:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SUN",
                "dayTil": "MON",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "HOL",
                "startTime": "00:00",
                "endTime": "07:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "HOL",
                "dayTil": "AFT_HOL",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              }
            ],
            "specialDateAuthority": [
              "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
            ],
            "logicalOperator": "AND",
            "flight": [
              {
                "rule": "ALL"
              }
            ],
            "subCondition": [
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "origin": "INTL"
                  },
                  {
                    "origin": "NTL"
                  }
                ]
              },
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "purpose": "SCHEDULED"
                  },
                  {
                    "purpose": "NON_SCHEDULED"
                  },
                  {
                    "purpose": "PRIVATE"
                  }
                ]
              }
            ]
          },
          "annotation": [
            {
              "propertyName": "priorPermission",
              "purpose": "DESCRIPTION",
              "translatedNote": [
                {
                  "note": {
                    "value": "Services are available O/R. Request to be submitted to the AD not later than 1500 (1400) UTC.",
                    "lang": "ENG"
                  }
                }
              ]
            }
          ],
          "operation": "ALL"
        }
      ]
    }
  ],
  "annotation": [
    {
      "propertyName": "fieldElevation",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Geoid undulation at AD ELEV PSN is 12 M",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "altimeterCheckLocation",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Location: At apron. Elevation: 28 M.",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "secondaryPowerSupply",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Secondary power supply to all lighting at AD. Switch-over time: 1 SEC.",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "windDirectionIndicator",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "300 M from THR 09L, not lighted",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "landingDirectionIndicator",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "800 M W of ARP, lighted",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "transitionLevel",
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "By ATC",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "ARP",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "ARP site at AD: 258°/1075 M from THR 09L. Direction and distance from (city): 045°, 9 KM from Donlon.",
            "lang": "ENG"
          }
        }
      ]
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -31.94944444,
      52.37166667
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', AirportHeliport 1b54b2d6-a5ff-4e57-94c2-f4047a381c64, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
}
```

</details>

#### AirportHeliport NGSI-v2 normalized Example

Here is an example of a AirportHeliport in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "type": "AirportHeliport",
  "identifier": {
    "type": "Text",
    "value": "1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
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
      "beginPosition": "2009-01-01T00:00:00Z"
    }
  },
  "designator": {
    "type": "Text",
    "value": "EADD"
  },
  "name": {
    "type": "Text",
    "value": "DONLON/INTL."
  },
  "locationIndicatorICAO": {
    "type": "Text",
    "value": "EADD"
  },
  "designatorIATA": {
    "type": "Text",
    "value": "DLN"
  },
  "aixmType": {
    "type": "Text",
    "value": "AH"
  },
  "certifiedICAO": {
    "type": "Text",
    "value": "YES"
  },
  "privateUse": {
    "type": "Text",
    "value": "NO"
  },
  "controlType": {
    "type": "Text",
    "value": "CIVIL"
  },
  "fieldElevation": {
    "type": "StructuredValue",
    "value": {
      "value": 30,
      "uom": "M",
      "accuracy": 0.1
    }
  },
  "verticalDatum": {
    "type": "Text",
    "value": "EGM_96"
  },
  "magneticVariation": {
    "type": "StructuredValue",
    "value": {
      "value": -3.0,
      "accuracy": 1
    }
  },
  "dateMagneticVariation": {
    "type": "Text",
    "value": "1990"
  },
  "magneticVariationChange": {
    "type": "StructuredValue",
    "value": {
      "value": 0.03
    }
  },
  "referenceTemperature": {
    "type": "StructuredValue",
    "value": {
      "value": 21.0,
      "uom": "C"
    }
  },
  "altimeterCheckLocation": {
    "type": "Text",
    "value": "YES"
  },
  "secondaryPowerSupply": {
    "type": "Text",
    "value": "YES"
  },
  "windDirectionIndicator": {
    "type": "Text",
    "value": "YES"
  },
  "landingDirectionIndicator": {
    "type": "Text",
    "value": "YES"
  },
  "transitionAltitude": {
    "type": "StructuredValue",
    "value": {
      "value": 3500,
      "uom": "FT"
    }
  },
  "lowestTemperature": {
    "type": "StructuredValue",
    "value": {
      "value": -5.0,
      "uom": "C"
    }
  },
  "abandoned": {
    "type": "Text",
    "value": "NO"
  },
  "certificationDate": {
    "type": "DateTime",
    "value": "2009-01-01"
  },
  "servedCity": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "DONLON"
      }
    ]
  },
  "responsibleOrganisation": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "OPERATE",
        "theOrganisationAuthority": "urn:ngsi-ld:OrganisationAuthority:1e1bdf59-3dd6-4f96-9166-e6095e7231fc"
      }
    ]
  },
  "ARP": {
    "type": "StructuredValue",
    "value": {
      "geometry": {
        "type": "Point",
        "coordinates": [
          -31.94944444,
          52.37166667
        ]
      },
      "horizontalAccuracy": {
        "value": 0.1,
        "uom": "M"
      },
      "elevation": {
        "value": 30,
        "uom": "M",
        "accuracy": 0.1
      },
      "geoidUndulation": {
        "value": 12,
        "uom": "M"
      },
      "verticalDatum": "EGM_96"
    }
  },
  "aviationBoundary": {
    "type": "StructuredValue",
    "value": {
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -31.9074597937666,
              52.3822470371762
            ],
            [
              -31.9144889649634,
              52.3818188550575
            ],
            [
              -31.9237300390958,
              52.3812538261666
            ],
            [
              -31.9322923896424,
              52.3807311317237
            ],
            [
              -31.9421337580615,
              52.3801303511321
            ],
            [
              -31.9514777317629,
              52.3795599271567
            ],
            [
              -31.958396891073,
              52.3791375267028
            ],
            [
              -31.9630483808547,
              52.3788535605883
            ],
            [
              -31.9685402534686,
              52.3785182879742
            ],
            [
              -31.9748094603085,
              52.3781355569265
            ],
            [
              -31.974228168312,
              52.3745897042406
            ],
            [
              -31.9736974930085,
              52.3713523622993
            ],
            [
              -31.9732103728696,
              52.3683805162524
            ],
            [
              -31.9727679622374,
              52.3656812636639
            ],
            [
              -31.9721406921716,
              52.3618538550198
            ],
            [
              -31.9627691254211,
              52.3625038542097
            ],
            [
              -31.9548642519843,
              52.3630515065939
            ],
            [
              -31.9470884602563,
              52.3635905358198
            ],
            [
              -31.9394395333169,
              52.3641207641774
            ],
            [
              -31.9324407447419,
              52.3646059189655
            ],
            [
              -31.9247133040712,
              52.3651415775998
            ],
            [
              -31.9215979580969,
              52.3653575284866
            ],
            [
              -31.9138690523474,
              52.3658944641407
            ],
            [
              -31.9074597937666,
              52.3822470371762
            ]
          ]
        ]
      },
      "horizontalAccuracy": {
        "value": 0.5,
        "uom": "M"
      }
    }
  },
  "contact": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "DONLON INTERNATIONAL AIRPORT",
        "title": "AIRPORT OPERATOR",
        "address": [
          {
            "deliveryPoint": "4 W",
            "city": "DONLON",
            "country": "REPUBLIC OF DONLON"
          }
        ],
        "networkNode": [
          {
            "network": "AFTN",
            "linkage": "EADDYDYX"
          },
          {
            "network": "INTERNET",
            "linkage": "www.donlonairport.com",
            "eMail": "admin@donlonairport.com"
          }
        ],
        "phoneFax": [
          {
            "voice": "01238282",
            "facsimile": "01238292"
          }
        ]
      }
    ]
  },
  "availability": {
    "type": "StructuredValue",
    "value": [
      {
        "operationalStatus": "NORMAL",
        "usage": [
          {
            "type": "PERMIT",
            "selection": {
              "timeInterval": [
                {
                  "timeReference": "UTC",
                  "day": "WORK_DAY",
                  "startTime": "06:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SAT",
                  "startTime": "07:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SUN",
                  "startTime": "07:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "HOL",
                  "startTime": "07:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                }
              ],
              "specialDateAuthority": [
                "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
              ],
              "logicalOperator": "AND",
              "flight": [
                {
                  "rule": "ALL"
                }
              ],
              "subCondition": [
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "origin": "INTL"
                    },
                    {
                      "origin": "NTL"
                    }
                  ]
                },
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "purpose": "SCHEDULED"
                    },
                    {
                      "purpose": "NON_SCHEDULED"
                    },
                    {
                      "purpose": "PRIVATE"
                    }
                  ]
                }
              ]
            },
            "operation": "ALL"
          },
          {
            "type": "CONDITIONAL",
            "selection": {
              "timeInterval": [
                {
                  "timeReference": "UTC",
                  "day": "WORK_DAY",
                  "startTime": "00:00",
                  "endTime": "06:00",
                  "daylightSavingAdjust": "NO",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "WORK_DAY",
                  "dayTil": "AFT_WORK_DAY",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SAT",
                  "startTime": "00:00",
                  "endTime": "07:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SAT",
                  "dayTil": "SUN",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SUN",
                  "startTime": "00:00",
                  "endTime": "07:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SUN",
                  "dayTil": "MON",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "HOL",
                  "startTime": "00:00",
                  "endTime": "07:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "HOL",
                  "dayTil": "AFT_HOL",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                }
              ],
              "specialDateAuthority": [
                "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
              ],
              "logicalOperator": "AND",
              "flight": [
                {
                  "rule": "ALL"
                }
              ],
              "subCondition": [
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "origin": "INTL"
                    },
                    {
                      "origin": "NTL"
                    }
                  ]
                },
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "purpose": "SCHEDULED"
                    },
                    {
                      "purpose": "NON_SCHEDULED"
                    },
                    {
                      "purpose": "PRIVATE"
                    }
                  ]
                }
              ]
            },
            "annotation": [
              {
                "propertyName": "priorPermission",
                "purpose": "DESCRIPTION",
                "translatedNote": [
                  {
                    "note": {
                      "value": "Services are available O/R. Request to be submitted to the AD not later than 1500 (1400) UTC.",
                      "lang": "ENG"
                    }
                  }
                ]
              }
            ],
            "operation": "ALL"
          }
        ]
      }
    ]
  },
  "annotation": {
    "type": "StructuredValue",
    "value": [
      {
        "propertyName": "fieldElevation",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Geoid undulation at AD ELEV PSN is 12 M",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "altimeterCheckLocation",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Location: At apron. Elevation: 28 M.",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "secondaryPowerSupply",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Secondary power supply to all lighting at AD. Switch-over time: 1 SEC.",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "windDirectionIndicator",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "300 M from THR 09L, not lighted",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "landingDirectionIndicator",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "800 M W of ARP, lighted",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "transitionLevel",
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "By ATC",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "ARP",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "ARP site at AD: 258°/1075 M from THR 09L. Direction and distance from (city): 045°, 9 KM from Donlon.",
              "lang": "ENG"
            }
          }
        ]
      }
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -31.94944444,
        52.37166667
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', AirportHeliport 1b54b2d6-a5ff-4e57-94c2-f4047a381c64, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  }
}
```

</details>

#### AirportHeliport NGSI-LD key-values Example

Here is an example of a AirportHeliport in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "type": "AirportHeliport",
  "identifier": "1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2009-01-01T00:00:00Z"
  },
  "designator": "EADD",
  "name": "DONLON/INTL.",
  "locationIndicatorICAO": "EADD",
  "designatorIATA": "DLN",
  "aixmType": "AH",
  "certifiedICAO": "YES",
  "privateUse": "NO",
  "controlType": "CIVIL",
  "fieldElevation": {
    "value": 30,
    "uom": "M",
    "accuracy": 0.1
  },
  "verticalDatum": "EGM_96",
  "magneticVariation": {
    "value": -3.0,
    "accuracy": 1
  },
  "dateMagneticVariation": "1990",
  "magneticVariationChange": {
    "value": 0.03
  },
  "referenceTemperature": {
    "value": 21.0,
    "uom": "C"
  },
  "altimeterCheckLocation": "YES",
  "secondaryPowerSupply": "YES",
  "windDirectionIndicator": "YES",
  "landingDirectionIndicator": "YES",
  "transitionAltitude": {
    "value": 3500,
    "uom": "FT"
  },
  "lowestTemperature": {
    "value": -5.0,
    "uom": "C"
  },
  "abandoned": "NO",
  "certificationDate": "2009-01-01",
  "servedCity": [
    {
      "name": "DONLON"
    }
  ],
  "responsibleOrganisation": [
    {
      "role": "OPERATE",
      "theOrganisationAuthority": "urn:ngsi-ld:OrganisationAuthority:1e1bdf59-3dd6-4f96-9166-e6095e7231fc"
    }
  ],
  "ARP": {
    "geometry": {
      "type": "Point",
      "coordinates": [
        -31.94944444,
        52.37166667
      ]
    },
    "horizontalAccuracy": {
      "value": 0.1,
      "uom": "M"
    },
    "elevation": {
      "value": 30,
      "uom": "M",
      "accuracy": 0.1
    },
    "geoidUndulation": {
      "value": 12,
      "uom": "M"
    },
    "verticalDatum": "EGM_96"
  },
  "aviationBoundary": {
    "geometry": {
      "type": "Polygon",
      "coordinates": [
        [
          [
            -31.9074597937666,
            52.3822470371762
          ],
          [
            -31.9144889649634,
            52.3818188550575
          ],
          [
            -31.9237300390958,
            52.3812538261666
          ],
          [
            -31.9322923896424,
            52.3807311317237
          ],
          [
            -31.9421337580615,
            52.3801303511321
          ],
          [
            -31.9514777317629,
            52.3795599271567
          ],
          [
            -31.958396891073,
            52.3791375267028
          ],
          [
            -31.9630483808547,
            52.3788535605883
          ],
          [
            -31.9685402534686,
            52.3785182879742
          ],
          [
            -31.9748094603085,
            52.3781355569265
          ],
          [
            -31.974228168312,
            52.3745897042406
          ],
          [
            -31.9736974930085,
            52.3713523622993
          ],
          [
            -31.9732103728696,
            52.3683805162524
          ],
          [
            -31.9727679622374,
            52.3656812636639
          ],
          [
            -31.9721406921716,
            52.3618538550198
          ],
          [
            -31.9627691254211,
            52.3625038542097
          ],
          [
            -31.9548642519843,
            52.3630515065939
          ],
          [
            -31.9470884602563,
            52.3635905358198
          ],
          [
            -31.9394395333169,
            52.3641207641774
          ],
          [
            -31.9324407447419,
            52.3646059189655
          ],
          [
            -31.9247133040712,
            52.3651415775998
          ],
          [
            -31.9215979580969,
            52.3653575284866
          ],
          [
            -31.9138690523474,
            52.3658944641407
          ],
          [
            -31.9074597937666,
            52.3822470371762
          ]
        ]
      ]
    },
    "horizontalAccuracy": {
      "value": 0.5,
      "uom": "M"
    }
  },
  "contact": [
    {
      "name": "DONLON INTERNATIONAL AIRPORT",
      "title": "AIRPORT OPERATOR",
      "address": [
        {
          "deliveryPoint": "4 W",
          "city": "DONLON",
          "country": "REPUBLIC OF DONLON"
        }
      ],
      "networkNode": [
        {
          "network": "AFTN",
          "linkage": "EADDYDYX"
        },
        {
          "network": "INTERNET",
          "linkage": "www.donlonairport.com",
          "eMail": "admin@donlonairport.com"
        }
      ],
      "phoneFax": [
        {
          "voice": "01238282",
          "facsimile": "01238292"
        }
      ]
    }
  ],
  "availability": [
    {
      "operationalStatus": "NORMAL",
      "usage": [
        {
          "type": "PERMIT",
          "selection": {
            "timeInterval": [
              {
                "timeReference": "UTC",
                "day": "WORK_DAY",
                "startTime": "06:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SAT",
                "startTime": "07:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SUN",
                "startTime": "07:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "HOL",
                "startTime": "07:00",
                "endTime": "20:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              }
            ],
            "specialDateAuthority": [
              "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
            ],
            "logicalOperator": "AND",
            "flight": [
              {
                "rule": "ALL"
              }
            ],
            "subCondition": [
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "origin": "INTL"
                  },
                  {
                    "origin": "NTL"
                  }
                ]
              },
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "purpose": "SCHEDULED"
                  },
                  {
                    "purpose": "NON_SCHEDULED"
                  },
                  {
                    "purpose": "PRIVATE"
                  }
                ]
              }
            ]
          },
          "operation": "ALL"
        },
        {
          "type": "CONDITIONAL",
          "selection": {
            "timeInterval": [
              {
                "timeReference": "UTC",
                "day": "WORK_DAY",
                "startTime": "00:00",
                "endTime": "06:00",
                "daylightSavingAdjust": "NO",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "WORK_DAY",
                "dayTil": "AFT_WORK_DAY",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SAT",
                "startTime": "00:00",
                "endTime": "07:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SAT",
                "dayTil": "SUN",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SUN",
                "startTime": "00:00",
                "endTime": "07:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "SUN",
                "dayTil": "MON",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "HOL",
                "startTime": "00:00",
                "endTime": "07:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              },
              {
                "timeReference": "UTC",
                "day": "HOL",
                "dayTil": "AFT_HOL",
                "startTime": "20:00",
                "endTime": "00:00",
                "daylightSavingAdjust": "YES",
                "excluded": "NO"
              }
            ],
            "specialDateAuthority": [
              "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
            ],
            "logicalOperator": "AND",
            "flight": [
              {
                "rule": "ALL"
              }
            ],
            "subCondition": [
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "origin": "INTL"
                  },
                  {
                    "origin": "NTL"
                  }
                ]
              },
              {
                "logicalOperator": "OR",
                "flight": [
                  {
                    "purpose": "SCHEDULED"
                  },
                  {
                    "purpose": "NON_SCHEDULED"
                  },
                  {
                    "purpose": "PRIVATE"
                  }
                ]
              }
            ]
          },
          "annotation": [
            {
              "propertyName": "priorPermission",
              "purpose": "DESCRIPTION",
              "translatedNote": [
                {
                  "note": {
                    "value": "Services are available O/R. Request to be submitted to the AD not later than 1500 (1400) UTC.",
                    "lang": "ENG"
                  }
                }
              ]
            }
          ],
          "operation": "ALL"
        }
      ]
    }
  ],
  "annotation": [
    {
      "propertyName": "fieldElevation",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Geoid undulation at AD ELEV PSN is 12 M",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "altimeterCheckLocation",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Location: At apron. Elevation: 28 M.",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "secondaryPowerSupply",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "Secondary power supply to all lighting at AD. Switch-over time: 1 SEC.",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "windDirectionIndicator",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "300 M from THR 09L, not lighted",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "landingDirectionIndicator",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "800 M W of ARP, lighted",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "transitionLevel",
      "purpose": "REMARK",
      "translatedNote": [
        {
          "note": {
            "value": "By ATC",
            "lang": "ENG"
          }
        }
      ]
    },
    {
      "propertyName": "ARP",
      "purpose": "DESCRIPTION",
      "translatedNote": [
        {
          "note": {
            "value": "ARP site at AD: 258°/1075 M from THR 09L. Direction and distance from (city): 045°, 9 KM from Donlon.",
            "lang": "ENG"
          }
        }
      ]
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -31.94944444,
      52.37166667
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', AirportHeliport 1b54b2d6-a5ff-4e57-94c2-f4047a381c64, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/AirportHeliport/context.jsonld"
  ]
}
```

</details>

#### AirportHeliport NGSI-LD normalized Example

Here is an example of a AirportHeliport in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AirportHeliport:1b54b2d6-a5ff-4e57-94c2-f4047a381c64",
  "type": "AirportHeliport",
  "identifier": {
    "type": "Property",
    "value": "1b54b2d6-a5ff-4e57-94c2-f4047a381c64"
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
      "beginPosition": "2009-01-01T00:00:00Z"
    }
  },
  "designator": {
    "type": "Property",
    "value": "EADD"
  },
  "name": {
    "type": "Property",
    "value": "DONLON/INTL."
  },
  "locationIndicatorICAO": {
    "type": "Property",
    "value": "EADD"
  },
  "designatorIATA": {
    "type": "Property",
    "value": "DLN"
  },
  "aixmType": {
    "type": "Property",
    "value": "AH"
  },
  "certifiedICAO": {
    "type": "Property",
    "value": "YES"
  },
  "privateUse": {
    "type": "Property",
    "value": "NO"
  },
  "controlType": {
    "type": "Property",
    "value": "CIVIL"
  },
  "fieldElevation": {
    "type": "Property",
    "value": {
      "value": 30,
      "uom": "M",
      "accuracy": 0.1
    }
  },
  "verticalDatum": {
    "type": "Property",
    "value": "EGM_96"
  },
  "magneticVariation": {
    "type": "Property",
    "value": {
      "value": -3.0,
      "accuracy": 1
    }
  },
  "dateMagneticVariation": {
    "type": "Property",
    "value": "1990"
  },
  "magneticVariationChange": {
    "type": "Property",
    "value": {
      "value": 0.03
    }
  },
  "referenceTemperature": {
    "type": "Property",
    "value": {
      "value": 21.0,
      "uom": "C"
    }
  },
  "altimeterCheckLocation": {
    "type": "Property",
    "value": "YES"
  },
  "secondaryPowerSupply": {
    "type": "Property",
    "value": "YES"
  },
  "windDirectionIndicator": {
    "type": "Property",
    "value": "YES"
  },
  "landingDirectionIndicator": {
    "type": "Property",
    "value": "YES"
  },
  "transitionAltitude": {
    "type": "Property",
    "value": {
      "value": 3500,
      "uom": "FT"
    }
  },
  "lowestTemperature": {
    "type": "Property",
    "value": {
      "value": -5.0,
      "uom": "C"
    }
  },
  "abandoned": {
    "type": "Property",
    "value": "NO"
  },
  "certificationDate": {
    "type": "Property",
    "value": "2009-01-01"
  },
  "servedCity": {
    "type": "Property",
    "value": [
      {
        "name": "DONLON"
      }
    ]
  },
  "responsibleOrganisation": {
    "type": "Property",
    "value": [
      {
        "role": "OPERATE",
        "theOrganisationAuthority": "urn:ngsi-ld:OrganisationAuthority:1e1bdf59-3dd6-4f96-9166-e6095e7231fc"
      }
    ]
  },
  "ARP": {
    "type": "Property",
    "value": {
      "geometry": {
        "type": "Point",
        "coordinates": [
          -31.94944444,
          52.37166667
        ]
      },
      "horizontalAccuracy": {
        "value": 0.1,
        "uom": "M"
      },
      "elevation": {
        "value": 30,
        "uom": "M",
        "accuracy": 0.1
      },
      "geoidUndulation": {
        "value": 12,
        "uom": "M"
      },
      "verticalDatum": "EGM_96"
    }
  },
  "aviationBoundary": {
    "type": "Property",
    "value": {
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [
              -31.9074597937666,
              52.3822470371762
            ],
            [
              -31.9144889649634,
              52.3818188550575
            ],
            [
              -31.9237300390958,
              52.3812538261666
            ],
            [
              -31.9322923896424,
              52.3807311317237
            ],
            [
              -31.9421337580615,
              52.3801303511321
            ],
            [
              -31.9514777317629,
              52.3795599271567
            ],
            [
              -31.958396891073,
              52.3791375267028
            ],
            [
              -31.9630483808547,
              52.3788535605883
            ],
            [
              -31.9685402534686,
              52.3785182879742
            ],
            [
              -31.9748094603085,
              52.3781355569265
            ],
            [
              -31.974228168312,
              52.3745897042406
            ],
            [
              -31.9736974930085,
              52.3713523622993
            ],
            [
              -31.9732103728696,
              52.3683805162524
            ],
            [
              -31.9727679622374,
              52.3656812636639
            ],
            [
              -31.9721406921716,
              52.3618538550198
            ],
            [
              -31.9627691254211,
              52.3625038542097
            ],
            [
              -31.9548642519843,
              52.3630515065939
            ],
            [
              -31.9470884602563,
              52.3635905358198
            ],
            [
              -31.9394395333169,
              52.3641207641774
            ],
            [
              -31.9324407447419,
              52.3646059189655
            ],
            [
              -31.9247133040712,
              52.3651415775998
            ],
            [
              -31.9215979580969,
              52.3653575284866
            ],
            [
              -31.9138690523474,
              52.3658944641407
            ],
            [
              -31.9074597937666,
              52.3822470371762
            ]
          ]
        ]
      },
      "horizontalAccuracy": {
        "value": 0.5,
        "uom": "M"
      }
    }
  },
  "contact": {
    "type": "Property",
    "value": [
      {
        "name": "DONLON INTERNATIONAL AIRPORT",
        "title": "AIRPORT OPERATOR",
        "address": [
          {
            "deliveryPoint": "4 W",
            "city": "DONLON",
            "country": "REPUBLIC OF DONLON"
          }
        ],
        "networkNode": [
          {
            "network": "AFTN",
            "linkage": "EADDYDYX"
          },
          {
            "network": "INTERNET",
            "linkage": "www.donlonairport.com",
            "eMail": "admin@donlonairport.com"
          }
        ],
        "phoneFax": [
          {
            "voice": "01238282",
            "facsimile": "01238292"
          }
        ]
      }
    ]
  },
  "availability": {
    "type": "Property",
    "value": [
      {
        "operationalStatus": "NORMAL",
        "usage": [
          {
            "type": "PERMIT",
            "selection": {
              "timeInterval": [
                {
                  "timeReference": "UTC",
                  "day": "WORK_DAY",
                  "startTime": "06:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SAT",
                  "startTime": "07:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SUN",
                  "startTime": "07:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "HOL",
                  "startTime": "07:00",
                  "endTime": "20:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                }
              ],
              "specialDateAuthority": [
                "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
              ],
              "logicalOperator": "AND",
              "flight": [
                {
                  "rule": "ALL"
                }
              ],
              "subCondition": [
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "origin": "INTL"
                    },
                    {
                      "origin": "NTL"
                    }
                  ]
                },
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "purpose": "SCHEDULED"
                    },
                    {
                      "purpose": "NON_SCHEDULED"
                    },
                    {
                      "purpose": "PRIVATE"
                    }
                  ]
                }
              ]
            },
            "operation": "ALL"
          },
          {
            "type": "CONDITIONAL",
            "selection": {
              "timeInterval": [
                {
                  "timeReference": "UTC",
                  "day": "WORK_DAY",
                  "startTime": "00:00",
                  "endTime": "06:00",
                  "daylightSavingAdjust": "NO",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "WORK_DAY",
                  "dayTil": "AFT_WORK_DAY",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SAT",
                  "startTime": "00:00",
                  "endTime": "07:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SAT",
                  "dayTil": "SUN",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SUN",
                  "startTime": "00:00",
                  "endTime": "07:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "SUN",
                  "dayTil": "MON",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "HOL",
                  "startTime": "00:00",
                  "endTime": "07:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                },
                {
                  "timeReference": "UTC",
                  "day": "HOL",
                  "dayTil": "AFT_HOL",
                  "startTime": "20:00",
                  "endTime": "00:00",
                  "daylightSavingAdjust": "YES",
                  "excluded": "NO"
                }
              ],
              "specialDateAuthority": [
                "urn:ngsi-ld:OrganisationAuthority:709c64da-44e4-47c7-9d57-326a04cbdd3c"
              ],
              "logicalOperator": "AND",
              "flight": [
                {
                  "rule": "ALL"
                }
              ],
              "subCondition": [
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "origin": "INTL"
                    },
                    {
                      "origin": "NTL"
                    }
                  ]
                },
                {
                  "logicalOperator": "OR",
                  "flight": [
                    {
                      "purpose": "SCHEDULED"
                    },
                    {
                      "purpose": "NON_SCHEDULED"
                    },
                    {
                      "purpose": "PRIVATE"
                    }
                  ]
                }
              ]
            },
            "annotation": [
              {
                "propertyName": "priorPermission",
                "purpose": "DESCRIPTION",
                "translatedNote": [
                  {
                    "note": {
                      "value": "Services are available O/R. Request to be submitted to the AD not later than 1500 (1400) UTC.",
                      "lang": "ENG"
                    }
                  }
                ]
              }
            ],
            "operation": "ALL"
          }
        ]
      }
    ]
  },
  "annotation": {
    "type": "Property",
    "value": [
      {
        "propertyName": "fieldElevation",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Geoid undulation at AD ELEV PSN is 12 M",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "altimeterCheckLocation",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Location: At apron. Elevation: 28 M.",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "secondaryPowerSupply",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "Secondary power supply to all lighting at AD. Switch-over time: 1 SEC.",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "windDirectionIndicator",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "300 M from THR 09L, not lighted",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "landingDirectionIndicator",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "800 M W of ARP, lighted",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "transitionLevel",
        "purpose": "REMARK",
        "translatedNote": [
          {
            "note": {
              "value": "By ATC",
              "lang": "ENG"
            }
          }
        ]
      },
      {
        "propertyName": "ARP",
        "purpose": "DESCRIPTION",
        "translatedNote": [
          {
            "note": {
              "value": "ARP site at AD: 258°/1075 M from THR 09L. Direction and distance from (city): 045°, 9 KM from Donlon.",
              "lang": "ENG"
            }
          }
        ]
      }
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -31.94944444,
        52.37166667
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', AirportHeliport 1b54b2d6-a5ff-4e57-94c2-f4047a381c64, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/AirportHeliport/context.jsonld"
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
