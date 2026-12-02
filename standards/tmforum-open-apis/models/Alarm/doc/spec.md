<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Alarm
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **This resource represents an alarm supporting the information model defined in ITU-T X.733. (TM Forum TMF642 Alarm 5.0.1, OpenAPI component Alarm; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Alarm:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Alarm'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'Alarm' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Alarm:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id)
- `externalAlarmId[string]`: An identifier of the alarm in the source system. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/externalAlarmId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/externalAlarmId)
- `state[string]`: Defines the alarm state during its life cycle (raised, updated, cleared). Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/state](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/state)
- `alarmType[string]`: Categorizes the alarm (X.733 8.1.1, 3GPP TS 32.111-2 Annex A). Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmType](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmType)
- `perceivedSeverity[string]`: Lists the possible severities that can be allocated to an Alarm. The values are consistent with ITU-T Recommendation X.733. Once an alarm has been cleared, its perceived severity is set to 'cleared' and can no longer be set. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/perceivedSeverity](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/perceivedSeverity)
- `probableCause[string]`: Provides the probable cause of the alarm. The values are consistent with ITU-T Recommendation X.733 or 3GPP TS 32.111-2 Annex B. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/probableCause](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/probableCause)
- `specificProblem[string]`: Provides more specific information about the alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/specificProblem](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/specificProblem)
- `alarmedObjectType[string]`: The type (class) of the managed object associated with the event. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmedObjectType](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmedObjectType)
- `alarmedObject[object]`: Reference to object which affected by Alarm (AlarmedObject). Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmedObject](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmedObject)
- `reportingSystemId[string]`: Reporting system identity. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/reportingSystemId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/reportingSystemId)
- `sourceSystemId[string]`: Source system identity. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/sourceSystemId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/sourceSystemId)
- `alarmDetails[string]`: Contains further information on the alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmDetails](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmDetails)
- `alarmRaisedTime[date-time]`: Indicates the time (as a date + time) at which the alarm occurred at its source. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmRaisedTime](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmRaisedTime)
- `alarmChangedTime[date-time]`: Indicates the last date and time when the alarm is changed on the alarm-owning system. Any change to the alarm whether coming from the alarmed resource, or triggered by a change from the client is changing this time. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmChangedTime](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmChangedTime)
- `alarmClearedTime[date-time]`: Indicates the time (as a date + time) at which the alarm is cleared at the source. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmClearedTime](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmClearedTime)
- `alarmReportingTime[date-time]`: Indicates the time (as a date + time) at which the alarm was reported by the owning OSS. It might be different from the alarmRaisedTime. For instance, if the alarm list is maintained by an EMS, the alarmRaisedtime would be the time the alarm was detected by the NE, while the alarmReportingTime would be the time this alarm was stored in the alarm list of the EMS. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmReportingTime](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmReportingTime)
- `ackState[string]`: Provides the Acknowledgement State of the alarm (unacknowledged, acknowledged). Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackState](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackState)
- `ackSystemId[string]`: Provides the name of the system that last changed the ackState of an alarm, i.e. acknowledged or unacknowledged the alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackSystemId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackSystemId)
- `ackUserId[string]`: Provides the id of the user who has last changed the ack state of the alarm, i.e. acknowledged or unacknowledged the alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackUserId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackUserId)
- `affectedService[array]`: Provides list of affected services. In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/affectedService](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/affectedService)
- `alarmEscalation[boolean]`: Indicates if this alarm has been escalated or not. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmEscalation](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmEscalation)
- `clearSystemId[string]`: Provides the id of the system where the user who invoked the alarmCleared operation is located. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/clearSystemId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/clearSystemId)
- `clearUserId[string]`: Provides the id of the user who invoked the alarmCleared operation. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/clearUserId](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/clearUserId)
- `comment[array]`: Provides list of Comments regards Alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/comment](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/comment)
- `correlatedAlarm[array]`: Provides list of correlated Alarms. In TMF this is an array of AlarmRef objects; here the NGSI-LD ids of the referenced Alarm entities (urn:ngsi-ld:Alarm:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/correlatedAlarm](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/correlatedAlarm)
- `crossedThresholdInformation[object]`: Identifies the details of the threshold that has been crossed. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/crossedThresholdInformation](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/crossedThresholdInformation)
  - `threshold[object]`
  - `direction[string]`: Indicates the threshold crossing direction: up or down.
  - `granularity[string]`: Indicates the granularity at which the indicator is evaluated for threshold crossing
  - `indicatorName[string]`: Indicates the name of indicator which crossed the threshold.
  - `indicatorUnit[string]`: Indicates the unit of the measurement of the indicator corresponding to the threshold that has been crossed.
  - `observedValue[string]`: Indicates the value of the indicator which crossed the threshold.
  - `thresholdCrossingDescription[string]`: Indicates further information on the threshold crossing alarm.
- `isRootCause[boolean]`: Indicates whether the alarm is a root cause alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/isRootCause](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/isRootCause)
- `parentAlarm[array]`: Provides list of parrent Alarms. In TMF this is an array of AlarmRef objects; here the NGSI-LD ids of the referenced Alarm entities (urn:ngsi-ld:Alarm:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/parentAlarm](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/parentAlarm)
- `plannedOutageIndicator[string]`: Indicates that the Managed Object (related to this alarm) is in planned outage (in planned maintenance, or out-of-service). Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/plannedOutageIndicator](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/plannedOutageIndicator)
- `proposedRepairedActions[string]`: Indicates proposed repair actions, if known to the system emitting the alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/proposedRepairedActions](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/proposedRepairedActions)
- `serviceAffecting[boolean]`: Indicates whether the alarm affects service or not. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/serviceAffecting](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/serviceAffecting)
- `place[array]`: List of related places, which are affected by Alarm. Model: [https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/place](https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/place)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfType`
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
Alarm:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Alarm:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Alarm
      description: NGSI-LD Entity type. It must be equal to 'Alarm'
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
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''Alarm'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:Alarm:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Addressable/properties/id
    externalAlarmId:
      type: string
      description: An identifier of the alarm in the source system.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/externalAlarmId
    state:
      type: string
      enum:
      - raised
      - updated
      - cleared
      description: Defines the alarm state during its life cycle (raised, updated, cleared).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/state
    alarmType:
      enum:
      - communicationsAlarm
      - processingErrorAlarm
      - environmentalAlarm
      - qualityOfServiceAlarm
      - equipmentAlarm
      - integrityViolation
      - operationalViolation
      - physicalViolation
      - securityService
      - mechanismViolation
      - timeDomainViolation
      type: string
      description: Categorizes the alarm (X.733 8.1.1, 3GPP TS 32.111-2 Annex A)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmType
    perceivedSeverity:
      enum:
      - critical
      - major
      - minor
      - warning
      - indeterminate
      - cleared
      type: string
      description: Lists the possible severities that can be allocated to an Alarm. The values are consistent with ITU-T Recommendation X.733. Once an alarm has been cleared, its perceived severity is set to 'cleared' and can no longer be set.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/perceivedSeverity
    probableCause:
      type: string
      description: Provides the probable cause of the alarm. The values are consistent with ITU-T Recommendation X.733 or 3GPP TS 32.111-2 Annex B.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/probableCause
    specificProblem:
      type: string
      description: Provides more specific information about the alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/specificProblem
    alarmedObjectType:
      type: string
      description: The type (class) of the managed object associated with the event.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmedObjectType
    alarmedObject:
      type: object
      description: Reference to object which affected by Alarm (AlarmedObject).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmedObject
      allOf:
      - allOf:
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - href:
            type: string
            description: Hyperlink reference
          id:
            type: string
            description: unique identifier
        - id:
            type: string
            description: The identifier of the referred entity.
          href:
            type: string
            description: The URI of the referred entity.
          name:
            type: string
            description: Name of the referred entity.
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
    reportingSystemId:
      type: string
      description: Reporting system identity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/reportingSystemId
    sourceSystemId:
      type: string
      description: Source system identity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/sourceSystemId
    alarmDetails:
      type: string
      description: Contains further information on the alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmDetails
    alarmRaisedTime:
      type: string
      format: date-time
      description: Indicates the time (as a date + time) at which the alarm occurred at its source.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmRaisedTime
    alarmChangedTime:
      type: string
      format: date-time
      description: Indicates the last date and time when the alarm is changed on the alarm-owning system. Any change to the alarm whether coming from the alarmed resource, or triggered by a change from the client is changing this time.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmChangedTime
    alarmClearedTime:
      type: string
      format: date-time
      description: Indicates the time (as a date + time) at which the alarm is cleared at the source.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmClearedTime
    alarmReportingTime:
      type: string
      format: date-time
      description: Indicates the time (as a date + time) at which the alarm was reported by the owning OSS. It might be different from the alarmRaisedTime. For instance, if the alarm list is maintained by an EMS, the alarmRaisedtime would be the time the alarm was detected by the NE, while the alarmReportingTime would be the time this alarm was stored in the alarm list of the EMS.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmReportingTime
    ackState:
      type: string
      enum:
      - unacknowledged
      - acknowledged
      description: Provides the Acknowledgement State of the alarm (unacknowledged, acknowledged).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackState
    ackSystemId:
      type: string
      description: Provides the name of the system that last changed the ackState of an alarm, i.e. acknowledged or unacknowledged the alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackSystemId
    ackUserId:
      type: string
      description: Provides the id of the user who has last changed the ack state of the alarm, i.e. acknowledged or unacknowledged the alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/ackUserId
    affectedService:
      type: array
      items:
        type: string
        format: uri
      description: Provides list of affected services. In TMF this is an array of ServiceRef objects; here the NGSI-LD ids of the referenced Service entities (urn:ngsi-ld:Service:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/affectedService
    alarmEscalation:
      type: boolean
      description: Indicates if this alarm has been escalated or not.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/alarmEscalation
    clearSystemId:
      type: string
      description: Provides the id of the system where the user who invoked the alarmCleared operation is located.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/clearSystemId
    clearUserId:
      type: string
      description: Provides the id of the user who invoked the alarmCleared operation
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/clearUserId
    comment:
      type: array
      items:
        allOf:
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - userId:
            type: string
            description: Indicates the user commenting the alarm.
          systemId:
            type: string
            description: Indicates the system identifier on which the client set the comment.
          time:
            type: string
            format: date-time
            description: Indicates the time commenting the alarm
          comment:
            type: string
            description: Indicates the text of the comment.
      description: Provides list of Comments regards Alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/comment
    correlatedAlarm:
      type: array
      items:
        type: string
        format: uri
      description: Provides list of correlated Alarms. In TMF this is an array of AlarmRef objects; here the NGSI-LD ids of the referenced Alarm entities (urn:ngsi-ld:Alarm:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/correlatedAlarm
    crossedThresholdInformation:
      type: object
      description: Identifies the details of the threshold that has been crossed.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/crossedThresholdInformation
      properties:
        threshold:
          type: object
          allOf:
          - allOf:
            - $ref: '#/$defs/Extensible'
            - $ref: '#/$defs/Addressable'
            - id:
                type: string
                description: The identifier of the referred entity.
              href:
                type: string
                description: The URI of the referred entity.
              name:
                type: string
                description: Name of the referred entity.
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
        direction:
          type: string
          description: 'Indicates the threshold crossing direction: up or down.'
        granularity:
          type: string
          description: Indicates the granularity at which the indicator is evaluated for threshold crossing
        indicatorName:
          type: string
          description: Indicates the name of indicator which crossed the threshold.
        indicatorUnit:
          type: string
          description: Indicates the unit of the measurement of the indicator corresponding to the threshold that has been crossed.
        observedValue:
          type: string
          description: Indicates the value of the indicator which crossed the threshold.
        thresholdCrossingDescription:
          type: string
          description: Indicates further information on the threshold crossing alarm.
    isRootCause:
      type: boolean
      description: Indicates whether the alarm is a root cause alarm..
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/isRootCause
    parentAlarm:
      type: array
      items:
        type: string
        format: uri
      description: Provides list of parrent Alarms. In TMF this is an array of AlarmRef objects; here the NGSI-LD ids of the referenced Alarm entities (urn:ngsi-ld:Alarm:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/parentAlarm
    plannedOutageIndicator:
      type: string
      enum:
      - InService
      - OutOfService
      description: Indicates that the Managed Object (related to this alarm) is in planned outage (in planned maintenance, or out-of-service).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/plannedOutageIndicator
    proposedRepairedActions:
      type: string
      description: Indicates proposed repair actions, if known to the system emitting the alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/proposedRepairedActions
    serviceAffecting:
      type: boolean
      description: Indicates whether the alarm affects service or not.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/serviceAffecting
    place:
      type: array
      items:
        allOf:
        - '@type':
            type: string
            description: When sub-classing, this defines the sub-class Extensible name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
        - role:
            type: string
          relatedPlace:
            allOf:
            - type: object
              description: Base entity schema for use in TMForum Open-APIs
              x-ngsi:
                type: Property
              allOf:
              - $ref: '#/$defs/Extensible'
              - $ref: '#/$defs/Addressable'
            - type: object
              description: Place reference.
              properties:
                externalIdentifier:
                  type: array
                  description: Collection of external identifiers
                  items:
                    allOf:
                    - {}
                    - {}
      description: List of related places, which are affected by Alarm.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF642_AlarmManagement/blob/v5.0.0/TMF642_Alarm_v5.0.1.oas.yaml#/components/schemas/Alarm/properties/place
  type: object
  description: This resource represents an alarm supporting the information model defined in ITU-T X.733. (TM Forum TMF642 Alarm 5.0.1, OpenAPI component Alarm; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Alarm/schema.json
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

#### Alarm NGSI-v2 key-values Example

Here is an example of a Alarm in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Alarm:8675309",
  "type": "Alarm",
  "tmfId": "8675309",
  "tmfType": "Alarm",
  "externalAlarmId": "5551212",
  "state": "updated",
  "alarmType": "environmentalAlarm",
  "perceivedSeverity": "major",
  "probableCause": "rectifierLowVoltage",
  "specificProblem": "ps=3,sl=1,in=8",
  "alarmedObjectType": "Rectifier",
  "alarmedObject": {
    "@type": "AlarmedObjectRef",
    "@referredType": "Resource",
    "id": "93051825",
    "href": "/resourceInventoryManagement/v5/resource/93051825"
  },
  "sourceSystemId": "ems-1",
  "alarmDetails": "voltage=95",
  "alarmRaisedTime": "2019-07-03T03:32:17.235Z",
  "alarmReportingTime": "2019-07-03T03:32:17.552Z",
  "alarmChangedTime": "2019-07-03T03:32:24.715Z",
  "ackState": "unacknowledged",
  "source": "Adapted from the example payload 'Alarm_retrieve_example_response' of the TMF642 Alarm 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### Alarm NGSI-v2 normalized Example

Here is an example of a Alarm in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Alarm:8675309",
  "type": "Alarm",
  "tmfId": {
    "type": "Text",
    "value": "8675309"
  },
  "tmfType": {
    "type": "Text",
    "value": "Alarm"
  },
  "externalAlarmId": {
    "type": "Text",
    "value": "5551212"
  },
  "state": {
    "type": "Text",
    "value": "updated"
  },
  "alarmType": {
    "type": "Text",
    "value": "environmentalAlarm"
  },
  "perceivedSeverity": {
    "type": "Text",
    "value": "major"
  },
  "probableCause": {
    "type": "Text",
    "value": "rectifierLowVoltage"
  },
  "specificProblem": {
    "type": "Text",
    "value": "ps=3,sl=1,in=8"
  },
  "alarmedObjectType": {
    "type": "Text",
    "value": "Rectifier"
  },
  "alarmedObject": {
    "type": "StructuredValue",
    "value": {
      "@type": "AlarmedObjectRef",
      "@referredType": "Resource",
      "id": "93051825",
      "href": "/resourceInventoryManagement/v5/resource/93051825"
    }
  },
  "sourceSystemId": {
    "type": "Text",
    "value": "ems-1"
  },
  "alarmDetails": {
    "type": "Text",
    "value": "voltage=95"
  },
  "alarmRaisedTime": {
    "type": "DateTime",
    "value": "2019-07-03T03:32:17.235Z"
  },
  "alarmReportingTime": {
    "type": "DateTime",
    "value": "2019-07-03T03:32:17.552Z"
  },
  "alarmChangedTime": {
    "type": "DateTime",
    "value": "2019-07-03T03:32:24.715Z"
  },
  "ackState": {
    "type": "Text",
    "value": "unacknowledged"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'Alarm_retrieve_example_response' of the TMF642 Alarm 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### Alarm NGSI-LD key-values Example

Here is an example of a Alarm in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Alarm:8675309",
  "type": "Alarm",
  "tmfId": "8675309",
  "tmfType": "Alarm",
  "externalAlarmId": "5551212",
  "state": "updated",
  "alarmType": "environmentalAlarm",
  "perceivedSeverity": "major",
  "probableCause": "rectifierLowVoltage",
  "specificProblem": "ps=3,sl=1,in=8",
  "alarmedObjectType": "Rectifier",
  "alarmedObject": {
    "@type": "AlarmedObjectRef",
    "@referredType": "Resource",
    "id": "93051825",
    "href": "/resourceInventoryManagement/v5/resource/93051825"
  },
  "sourceSystemId": "ems-1",
  "alarmDetails": "voltage=95",
  "alarmRaisedTime": "2019-07-03T03:32:17.235Z",
  "alarmReportingTime": "2019-07-03T03:32:17.552Z",
  "alarmChangedTime": "2019-07-03T03:32:24.715Z",
  "ackState": "unacknowledged",
  "source": "Adapted from the example payload 'Alarm_retrieve_example_response' of the TMF642 Alarm 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Alarm/context.jsonld"
  ]
}
```

</details>

#### Alarm NGSI-LD normalized Example

Here is an example of a Alarm in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Alarm:8675309",
  "type": "Alarm",
  "tmfId": {
    "type": "Property",
    "value": "8675309"
  },
  "tmfType": {
    "type": "Property",
    "value": "Alarm"
  },
  "externalAlarmId": {
    "type": "Property",
    "value": "5551212"
  },
  "state": {
    "type": "Property",
    "value": "updated"
  },
  "alarmType": {
    "type": "Property",
    "value": "environmentalAlarm"
  },
  "perceivedSeverity": {
    "type": "Property",
    "value": "major"
  },
  "probableCause": {
    "type": "Property",
    "value": "rectifierLowVoltage"
  },
  "specificProblem": {
    "type": "Property",
    "value": "ps=3,sl=1,in=8"
  },
  "alarmedObjectType": {
    "type": "Property",
    "value": "Rectifier"
  },
  "alarmedObject": {
    "type": "Property",
    "value": {
      "@type": "AlarmedObjectRef",
      "@referredType": "Resource",
      "id": "93051825",
      "href": "/resourceInventoryManagement/v5/resource/93051825"
    }
  },
  "sourceSystemId": {
    "type": "Property",
    "value": "ems-1"
  },
  "alarmDetails": {
    "type": "Property",
    "value": "voltage=95"
  },
  "alarmRaisedTime": {
    "type": "Property",
    "value": "2019-07-03T03:32:17.235Z"
  },
  "alarmReportingTime": {
    "type": "Property",
    "value": "2019-07-03T03:32:17.552Z"
  },
  "alarmChangedTime": {
    "type": "Property",
    "value": "2019-07-03T03:32:24.715Z"
  },
  "ackState": {
    "type": "Property",
    "value": "unacknowledged"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'Alarm_retrieve_example_response' of the TMF642 Alarm 5.0.1 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Alarm/context.jsonld"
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
