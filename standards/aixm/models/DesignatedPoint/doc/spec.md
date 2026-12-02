<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DesignatedPoint
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A geographical location not marked by the site of a radio navigation aid, used in defining an ATS route, the flight path of an aircraft or for other navigation or ATS purposes. (AIXM 5.2 feature DesignatedPoint. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM &lt;&lt;object&gt;&gt; types keep their structure.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DesignatedPoint:&lt;gml:identifier UUID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DesignatedPoint'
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
- `designator[string]`: The coded designator of the point. For example, the five-letter ICAO name of the point, etc. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#designator](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#designator)
- `aixmType[string]`: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). The kind of point designator, indicating the rules by which the designator has been created. Code list value, or OTHER[:free text] for values not in the list (AIXM rule). Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#type](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#type)
- `name[string]`: The full textual name of a designated point, if any. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#name](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#name)
- `aixmLocation[object]`: AIXM property 'location', renamed to aixmLocation (NGSI-LD reserved term). Represents the graphical location of the designated point. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#location](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#location)
  - `geometry[object]`: The GML geometry of the AIXM Point (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
  - `horizontalAccuracy[object]`: The difference between the recorded horizontal coordinates of a point and its true position referenced to the same geodetic datum expressed as a circular error corresponding to the confidence level specified in the ICAO PANS-AIM (DOC 10066) for the specific subject/property
  - `annotation[array]`: annotation
- `aimingPoint[uri]`: The DesignatedPoint is located above the centre of the TLOF. Reference to the AIXM feature TouchDownLiftOff: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#aimingPoint](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#aimingPoint)
- `airportHeliport[array]`: The DesignatedPoint identifier is unique within all other designated points associated with the same aerodrome/heliport. Typically, such points are used for RNAV procedures at that aerodrome/heliport. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#airportHeliport](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#airportHeliport)
- `runwayPoint[uri]`: The DesignatedPoint is over a centreline point. Reference to the AIXM feature RunwayCentrelinePoint: urn:ngsi-ld:&lt;feature type&gt;:&lt;gml:identifier UUID&gt;. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#runwayPoint](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#runwayPoint)
- `annotation[array]`: . Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#annotation.](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#annotation.)
- `codeICAOCountry[string]`: A code derived from the International Civil Aviation Organization (ICAO) list of nationality letters in Document 7910, which represents a State or a sub-region of that State where the point is located. Note: for points located on the border between two countries, the ICAO Country Code of the State having formally registered the five-letter code in the ICAO ICARD system is expected to used. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#codeICAOCountry](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#codeICAOCountry)
- `fix[array]`: The point reference occurs at (locates) DesignatedPoint. Model: [https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#fix](https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#fix)
- `location[*]`: Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the AIXM location (renamed aixmLocation), in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.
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
DesignatedPoint:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DesignatedPoint:<gml:identifier UUID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DesignatedPoint
      description: NGSI-LD Entity type. It must be equal to 'DesignatedPoint'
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
      minLength: 1
      maxLength: 5
      description: The coded designator of the point. For example, the five-letter ICAO name of the point, etc..
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#designator
    aixmType:
      type: string
      anyOf:
      - enum:
        - ICAO
        - COORD
        - CNF
        - TERMINAL
        - BRG_DIST
        - VRP
      - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
      description: AIXM property 'type', renamed to aixmType (NGSI-LD reserved term). The kind of point designator, indicating the rules by which the designator has been created. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#type
    name:
      type: string
      pattern: ^(?:([A-Z]|[a-z]|[0-9]|[, !"&#$%'\(\)\*\+\-\./:;<=>\?@\[\\\]\^_\|\{\}])*)$
      minLength: 1
      maxLength: 60
      description: The full textual name of a designated point, if any.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#name
    aixmLocation:
      type: object
      description: AIXM property 'location', renamed to aixmLocation (NGSI-LD reserved term). Represents the graphical location of the designated point
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#location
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
          description: The GML geometry of the AIXM Point (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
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
    aimingPoint:
      type: string
      format: uri
      description: 'The DesignatedPoint is located above the centre of the TLOF. Reference to the AIXM feature TouchDownLiftOff: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#aimingPoint
    airportHeliport:
      type: array
      items:
        type: string
        format: uri
      description: 'The DesignatedPoint identifier is unique within all other designated points associated with the same aerodrome/heliport. Typically, such points are used for RNAV procedures at that aerodrome/heliport. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#airportHeliport
    runwayPoint:
      type: string
      format: uri
      description: 'The DesignatedPoint is over a centreline point. Reference to the AIXM feature RunwayCentrelinePoint: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
      x-ngsi:
        type: Relationship
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#runwayPoint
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
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#annotation.
    codeICAOCountry:
      type: string
      pattern: ^(?:([A-Z]|\d)*)$
      maxLength: 2
      description: 'A code derived from the International Civil Aviation Organization (ICAO) list of nationality letters in Document 7910, which represents a State or a sub-region of that State where the point is located. Note: for points located on the border between two countries, the ICAO Country Code of the State having formally registered the five-letter code in the ICAO ICARD system is expected to used.'
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#codeICAOCountry
    fix:
      type: array
      items:
        type: object
        description: AIXM <<object>> PointReference. Defines the location of a designated point using a combination of angles and distances based on the guidance service. The set of angles and distances must not under specify the location. The indications that are part of the PointReference must locate the same designated point.
        x-ngsi:
          model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_PointReference.html
        properties:
          role:
            type: string
            anyOf:
            - enum:
              - INTERSECTION
              - RECNAV
              - ATD
              - RAD_DME
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: 'Describes the role of the defined point reference. Example: DME, INT, recommended navaid, fix tolerance Code list value, or OTHER[:free text] for values not in the list (AIXM rule).'
          priorFixTolerance:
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
            description: Because the fix may be received early, protection against obstacles must be provided from a line perpendicular to the flight course. PriorFixTolerance indicates the error distance (from the fix to the earliest point where the fix may be received along the flight course
            x-ngsi:
              units: given by uom.
          postFixTolerance:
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
            description: Indicates the error distance (from the fix to the latest point where the fix may be received along the flight course
            x-ngsi:
              units: given by uom.
          fixToleranceArea:
            type: object
            description: The dimensions of the fix tolerance area are determined by the system use accuracy of the navigation aid(s) on which the fix is based, and the distance from the facility.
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
                description: The GML geometry of the AIXM Surface (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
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
          minimumReceptionLimit:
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
            description: The lowest vertical distance required to receive adequate signals from navigational aids used to locate a significant point
            x-ngsi:
              units: given by uom.
          minimumReceptionLimitReference:
            type: string
            anyOf:
            - enum:
              - SFC
              - MSL
              - W84
              - STD
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: A code which defines the reference surface for the minimum reception limit. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          maximumAuthorisedLimit:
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
            description: The highest vertical distance where a point reference may be used to locate a significant point
            x-ngsi:
              units: given by uom.
          maximumAuthorisedLimitReference:
            type: string
            anyOf:
            - enum:
              - SFC
              - MSL
              - W84
              - STD
            - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
            description: A code which defines the reference surface for the maximum authorised limit. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
          distanceReference:
            type: array
            items:
              type: object
              description: AIXM <<object>> Distance. A distance reference from a navaid or with reference to a designated point.
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_Distance.html
              properties:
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
                  description: The value of the distance
                  x-ngsi:
                    units: given by uom.
                minimumReceptionAltitude:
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
                  description: The lowest altitude above the mean sea level (MSL) where an aircraft can receive signal
                  x-ngsi:
                    units: given by uom.
                type:
                  type: string
                  anyOf:
                  - enum:
                    - DME
                    - GEODETIC
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: indicates the distance is from distance measuring equipment or just a simple distance Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                pointChoice_fixDesignatedPoint:
                  type: string
                  format: uri
                  description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature DesignatedPoint: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                pointChoice_navaidSystem:
                  type: string
                  format: uri
                  description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature Navaid: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                pointChoice_position:
                  type: object
                  description: Indicates the navigation aid on which the fix is based.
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
                      description: The GML geometry of the AIXM Point (gml:pos / gml:posList, EPSG:4326) encoded as GeoJSON (longitude, latitude order). Smart Data Models encoding of the GML part; arcs and circles (ArcByCenterPoint, CircleByCenterPoint) must be densified to positions.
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
                pointChoice_runwayPoint:
                  type: string
                  format: uri
                  description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature RunwayCentrelinePoint: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                pointChoice_aimingPoint:
                  type: string
                  format: uri
                  description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature TouchDownLiftOff: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                pointChoice_airportReferencePoint:
                  type: string
                  format: uri
                  description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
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
            description: Indicates the distance from the navigation aid(s) or designated point on which the fix is based.
          angleReference:
            type: array
            items:
              type: object
              description: AIXM <<object>> AngleUse. Indicates the role of the AngleIndication in the PointReference (for example, along track versus intersecting).
              x-ngsi:
                model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_AngleUse.html
              properties:
                alongCourseGuidance:
                  type: string
                  anyOf:
                  - enum:
                    - 'YES'
                    - 'NO'
                  - pattern: ^(?:OTHER(:(\w|_){1,58})?)$
                  description: Defines if the angle indication provides the course guidance for the segment. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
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
                theAngle:
                  type: object
                  description: theAngle
                  properties:
                    angle:
                      type: object
                      properties:
                        value:
                          type: number
                          minimum: 0
                          maximum: 360
                        accuracy:
                          type: number
                          minimum: 0
                          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                      required:
                      - value
                      additionalProperties: false
                      description: The angle between the bearing and the North reference.
                    angleType:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: A code indicating the direction of the zero bearing. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    indicationDirection:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: Code indicating the if the angle is TO or FROM the Navaid or Designated Point that is used. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    trueAngle:
                      type: object
                      properties:
                        value:
                          type: number
                          minimum: 0
                          maximum: 360
                        accuracy:
                          type: number
                          minimum: 0
                          description: 'XML attribute accuracy: The degree of conformance (expressed as a maximum difference) between the estimated or measured value and the true value, based on the confidence level specified for the corresponding property in the ICAO PANS-AIM.'
                      required:
                      - value
                      additionalProperties: false
                      description: The angle between the bearing and the True North reference.
                    cardinalDirection:
                      type: string
                      anyOf:
                      - {}
                      - {}
                      description: The angle expressed as compass direction. Code list value, or OTHER[:free text] for values not in the list (AIXM rule).
                    minimumReceptionAltitude:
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
                      description: The lowest altitude above the mean sea level (MSL) where an aircraft can receive signal
                      x-ngsi:
                        units: given by uom.
                    pointChoice_fixDesignatedPoint:
                      type: string
                      format: uri
                      description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature DesignatedPoint: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                    pointChoice_navaidSystem:
                      type: string
                      format: uri
                      description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature Navaid: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                    pointChoice_position:
                      $ref: '#/$defs/Point'
                      description: Indicates the navigation aid on which the fix is based.
                    pointChoice_runwayPoint:
                      type: string
                      format: uri
                      description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature RunwayCentrelinePoint: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                    pointChoice_aimingPoint:
                      type: string
                      format: uri
                      description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature TouchDownLiftOff: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                    pointChoice_airportReferencePoint:
                      type: string
                      format: uri
                      description: 'Indicates the navigation aid on which the fix is based. Reference to the AIXM feature AirportHeliport: urn:ngsi-ld:<feature type>:<gml:identifier UUID>.'
                    annotation:
                      type: array
                      items: {}
                      description: annotation
                  additionalProperties: false
              additionalProperties: false
            description: Angle from the facility to the Significant Point.
        additionalProperties: false
      description: The point reference occurs at (locates) DesignatedPoint.
      x-ngsi:
        type: Property
        model: https://aixm.aero/sites/default/files/imce/AIXM52HTML/AIXM/Class_DesignatedPoint.html#fix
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
      description: 'Geojson reference to the item. Not an AIXM property (Smart Data Models addition): GeoJSON copy of the AIXM location (renamed aixmLocation), in longitude/latitude order, so that NGSI-LD geo-queries work. The AIXM property is kept unchanged.'
      x-ngsi:
        type: GeoProperty
  type: object
  description: A geographical location not marked by the site of a radio navigation aid, used in defining an ATS route, the flight path of an aircraft or for other navigation or ATS purposes. (AIXM 5.2 feature DesignatedPoint. One NGSI-LD entity per AIXM feature; its attributes are the properties of one TimeSlice, normally the current BASELINE, flattened at entity level, with validTime and the other TimeSlice properties kept as attributes. Property names kept verbatim; nested AIXM <<object>> types keep their structure.)
  required:
  - id
  - type
  - identifier
  - validTime
  - interpretation
  x-version: 0.0.1
  x-model-tags: AIXM,Aviation,AeronauticalInformation,Navigation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/DesignatedPoint/schema.json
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

#### DesignatedPoint NGSI-v2 key-values Example

Here is an example of a DesignatedPoint in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DesignatedPoint:9fcb360c-6933-46d6-9c85-a337202efe70",
  "type": "DesignatedPoint",
  "identifier": "9fcb360c-6933-46d6-9c85-a337202efe70",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2009-01-01T00:00:00Z"
  },
  "designator": "ABOLA",
  "aixmType": "ICAO",
  "name": "ABOLA",
  "aixmLocation": {
    "geometry": {
      "type": "Point",
      "coordinates": [
        -35.17,
        45.71
      ]
    },
    "horizontalAccuracy": {
      "value": 5.0,
      "uom": "M"
    }
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -35.17,
      45.71
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', DesignatedPoint 9fcb360c-6933-46d6-9c85-a337202efe70, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
}
```

</details>

#### DesignatedPoint NGSI-v2 normalized Example

Here is an example of a DesignatedPoint in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DesignatedPoint:9fcb360c-6933-46d6-9c85-a337202efe70",
  "type": "DesignatedPoint",
  "identifier": {
    "type": "Text",
    "value": "9fcb360c-6933-46d6-9c85-a337202efe70"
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
    "value": "ABOLA"
  },
  "aixmType": {
    "type": "Text",
    "value": "ICAO"
  },
  "name": {
    "type": "Text",
    "value": "ABOLA"
  },
  "aixmLocation": {
    "type": "StructuredValue",
    "value": {
      "geometry": {
        "type": "Point",
        "coordinates": [
          -35.17,
          45.71
        ]
      },
      "horizontalAccuracy": {
        "value": 5.0,
        "uom": "M"
      }
    }
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -35.17,
        45.71
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', DesignatedPoint 9fcb360c-6933-46d6-9c85-a337202efe70, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  }
}
```

</details>

#### DesignatedPoint NGSI-LD key-values Example

Here is an example of a DesignatedPoint in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DesignatedPoint:9fcb360c-6933-46d6-9c85-a337202efe70",
  "type": "DesignatedPoint",
  "identifier": "9fcb360c-6933-46d6-9c85-a337202efe70",
  "validTime": {
    "beginPosition": "2025-11-01T00:00:00Z"
  },
  "interpretation": "BASELINE",
  "sequenceNumber": 1,
  "correctionNumber": 0,
  "featureLifetime": {
    "beginPosition": "2009-01-01T00:00:00Z"
  },
  "designator": "ABOLA",
  "aixmType": "ICAO",
  "name": "ABOLA",
  "aixmLocation": {
    "geometry": {
      "type": "Point",
      "coordinates": [
        -35.17,
        45.71
      ]
    },
    "horizontalAccuracy": {
      "value": 5.0,
      "uom": "M"
    }
  },
  "location": {
    "type": "Point",
    "coordinates": [
      -35.17,
      45.71
    ]
  },
  "source": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', DesignatedPoint 9fcb360c-6933-46d6-9c85-a337202efe70, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/DesignatedPoint/context.jsonld"
  ]
}
```

</details>

#### DesignatedPoint NGSI-LD normalized Example

Here is an example of a DesignatedPoint in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DesignatedPoint:9fcb360c-6933-46d6-9c85-a337202efe70",
  "type": "DesignatedPoint",
  "identifier": {
    "type": "Property",
    "value": "9fcb360c-6933-46d6-9c85-a337202efe70"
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
    "value": "ABOLA"
  },
  "aixmType": {
    "type": "Property",
    "value": "ICAO"
  },
  "name": {
    "type": "Property",
    "value": "ABOLA"
  },
  "aixmLocation": {
    "type": "Property",
    "value": {
      "geometry": {
        "type": "Point",
        "coordinates": [
          -35.17,
          45.71
        ]
      },
      "horizontalAccuracy": {
        "value": 5.0,
        "uom": "M"
      }
    }
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -35.17,
        45.71
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "EUROCONTROL Donlon 2025 sample data set (https://github.com/aixm/Donlon_2025, file 'DONLON original files/Donlon_ALL_Baseline.xml', DesignatedPoint 9fcb360c-6933-46d6-9c85-a337202efe70, BASELINE TimeSlice), BSD licence, Copyright (c) 2025 EUROCONTROL & FAA. Fictitious data (the State of Donlon does not exist): NOT FOR OPERATIONAL USE. Converted from AIXM 5.1.1 to AIXM 5.2 and to JSON by the Smart Data Models translator."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/aixm/models/DesignatedPoint/context.jsonld"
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
