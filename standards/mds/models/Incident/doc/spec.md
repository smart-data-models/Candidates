<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Incident
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An MDS incident (new in MDS 2.1): a safety, enforcement or operational occurrence (crash, tip over, near miss, vandalism, violation, remote takeover, ...) reported by an operator, on or off a trip. (MDS 2.1.0, data-types.md section 'Incidents'; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Incident:&lt;incident_id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Incident'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `incident_id[uuid]`: ID used for uniquely identifying an Incident. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_id)
- `incident_type[string]`: The type of incident. One of 'unplanned_stop', 'remote_takeover', 'ads_engaged' (Automated Driving System), 'ads_disengaged', 'tip_over', 'harsh_stopping' (e.g. braking), 'harsh_starting' (e.g. acceleration), 'near_miss', 'vandalism', 'theft', 'violation', 'crash'. Exact definitions, and when and if which incident types are sent, come from the public agency. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_type](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_type)
- `incident_time[integer]`: Date/time that incident first occurred. Note that this timestamp of the incident first occurance is independent of one or more Telemetry timestamps referenced via 'incident_id'. Note that more frequent telemetry data points may be required when an incident is first discovered and occuring. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_time)
- `discovery_time[integer]`: Date/time that incident was first discovered by the operator. This may be at the same moment of the 'incident_time', or may have been discovered later. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/discovery_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/discovery_time)
- `publication_time[integer]`: Date/time that incident became first available to an agency through an Incident endpoint. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/publication_time](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/publication_time)
- `last_updated[integer]`: Date/time that incident was last updated in the Incident endpoint. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/last_updated](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/last_updated)
- `description[string]`: Text description of the incident. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/description](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/description)
- `severity[string]`: Text description of the severity of the incident. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/severity](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/severity)
- `medical_dispatch[boolean]`: If 'true', a medical dispatch occured connected to the incident. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/medical_dispatch](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/medical_dispatch)
- `medical_transport[boolean]`: If 'true', one or more individuals was transported via an ambulance or emergency response vehicle because of the incident. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/medical_transport](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/medical_transport)
- `report_id[string]`: Identifier of an external report, from a police report, citation, internal system, service request, etc. The report source is communicated by the operator to the agency outside of MDS. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/report_id](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/report_id)
- `report_type[string]`: Description of the type of report referenced by the 'report_id', eg. police, customer, remote operator, 311 call, etc. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/report_type](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/report_type)
- `enforcement[object]`: Enforcement and violation information related to this incident. Can be used for any 'incident_type'. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/enforcement](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/enforcement)
  - `enforcement_id[uuid]`: An identifier unique to the enforcement incident, generated the first time an enforcement event is recorded, and referenced in future related enforcement events. Multiple Incidents (ex: 'crash', 'violation', or 'vandalism') that relate to the same enforcement activity can share the same 'enforcement_id'.
  - `citation_id[string]`: A unique id which represents a single citation.
  - `is_warning[boolean]`: A boolean value to indicate if the enforcement action is being processed as a warning.
  - `action_taken[string]`: Indicates how the violation was enforced. Typical well-known values are 'citation_registered', 'citation_posted', 'citation_served', or 'citation_emailed'.
  - `citation_cost[string]`: The total cost of all violations associated to this enforcement action.
  - `violations[array]`: An array of Violation objects that indicate the one-to-many violations associated to this enforcement event.
- `external_references[array]`: One or more references to external data feeds, links, reports, or documents impacting or related to this Incident, as they become available. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/external_references](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/external_references)
- `contact_info[string]`: Description of any relevant contact information about the incident the operator can provide. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/contact_info](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/contact_info)
- `preliminary[boolean]`: If 'true', then this information in this Incident is only preliminary, with more details and/or validation coming at a later date. If 'false', the information provided here is deemed valed with no more updates expected. Model: [https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/preliminary](https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/preliminary)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `discovery_time`
- `id`
- `incident_id`
- `incident_time`
- `incident_type`
- `last_updated`
- `publication_time`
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
Incident:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Incident:<incident_id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Incident
      description: NGSI-LD Entity type. It must be equal to 'Incident'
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
    incident_id:
      type: string
      format: uuid
      description: ID used for uniquely identifying an Incident.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_id
    incident_type:
      type: string
      enum:
      - unplanned_stop
      - remote_takeover
      - ads_engaged
      - ads_disengaged
      - tip_over
      - harsh_stopping
      description: The type of incident. One of 'unplanned_stop', 'remote_takeover', 'ads_engaged' (Automated Driving System), 'ads_disengaged', 'tip_over', 'harsh_stopping' (e.g. braking), 'harsh_starting' (e.g. acceleration), 'near_miss', 'vandalism', 'theft', 'violation', 'crash'. Exact definitions, and when and if which incident types are sent, come from the public agency.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_type
    incident_time:
      type: integer
      minimum: 0
      description: Date/time that incident first occurred. Note that this timestamp of the incident first occurance is independent of one or more Telemetry timestamps referenced via 'incident_id'. Note that more frequent telemetry data points may be required when an incident is first discovered and occuring
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/incident_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
    discovery_time:
      type: integer
      minimum: 0
      description: Date/time that incident was first discovered by the operator. This may be at the same moment of the 'incident_time', or may have been discovered later
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/discovery_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
    publication_time:
      type: integer
      minimum: 0
      description: Date/time that incident became first available to an agency through an Incident endpoint
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/publication_time
        units: milliseconds since the Unix epoch (MDS Timestamp).
    last_updated:
      type: integer
      minimum: 0
      description: Date/time that incident was last updated in the Incident endpoint
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/last_updated
        units: milliseconds since the Unix epoch (MDS Timestamp).
    description:
      type: string
      description: Text description of the incident.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/description
    severity:
      type: string
      description: Text description of the severity of the incident.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/severity
    medical_dispatch:
      type: boolean
      description: If 'true', a medical dispatch occured connected to the incident.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/medical_dispatch
    medical_transport:
      type: boolean
      description: If 'true', one or more individuals was transported via an ambulance or emergency response vehicle because of the incident.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/medical_transport
    report_id:
      type: string
      description: Identifier of an external report, from a police report, citation, internal system, service request, etc. The report source is communicated by the operator to the agency outside of MDS.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/report_id
    report_type:
      type: string
      description: Description of the type of report referenced by the 'report_id', eg. police, customer, remote operator, 311 call, etc.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/report_type
    enforcement:
      type: object
      properties:
        enforcement_id:
          type: string
          format: uuid
          description: 'An identifier unique to the enforcement incident, generated the first time an enforcement event is recorded, and referenced in future related enforcement events. Multiple Incidents (ex: ''crash'', ''violation'', or ''vandalism'') that relate to the same enforcement activity can share the same ''enforcement_id''.'
        citation_id:
          type: string
          description: A unique id which represents a single citation.
        is_warning:
          type: boolean
          description: A boolean value to indicate if the enforcement action is being processed as a warning.
        action_taken:
          type: string
          description: Indicates how the violation was enforced. Typical well-known values are 'citation_registered', 'citation_posted', 'citation_served', or 'citation_emailed'.
        citation_cost:
          type: string
          description: The total cost of all violations associated to this enforcement action.
        violations:
          type: array
          items:
            type: object
            properties:
              violation_code:
                type: string
                description: The unique code created by the municipality, city, county, state, federal, or enforcement agency to identify the type of rule being enforced.
              violation_name:
                type: string
                description: The city/municipal, county, state, provincial, or federal code that was violated.
              violation_cost:
                type: string
                description: The original cost associated with the violation.
            required: []
          description: An array of Violation objects that indicate the one-to-many violations associated to this enforcement event.
      required:
      - enforcement_id
      description: Enforcement and violation information related to this incident. Can be used for any 'incident_type'.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/enforcement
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
      description: One or more references to external data feeds, links, reports, or documents impacting or related to this Incident, as they become available.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/external_references
    contact_info:
      type: string
      description: Description of any relevant contact information about the incident the operator can provide.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/contact_info
    preliminary:
      type: boolean
      description: If 'true', then this information in this Incident is only preliminary, with more details and/or validation coming at a later date. If 'false', the information provided here is deemed valed with no more updates expected.
      x-ngsi:
        type: Property
        model: https://github.com/openmobilityfoundation/mobility-data-specification/blob/2.1.0/data-types.md#incidents/preliminary
  type: object
  description: 'An MDS incident (new in MDS 2.1): a safety, enforcement or operational occurrence (crash, tip over, near miss, vandalism, violation, remote takeover, ...) reported by an operator, on or off a trip. (MDS 2.1.0, data-types.md section ''Incidents''; field names kept verbatim; MDS timestamps are integer milliseconds since the Unix epoch.)'
  required:
  - id
  - type
  - incident_id
  - incident_type
  - incident_time
  - discovery_time
  - publication_time
  - last_updated
  x-version: 0.0.1
  x-model-tags: MDS,OpenMobilityFoundation,SharedMobility,Micromobility,MobilityRegulation
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Incident/schema.json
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

#### Incident NGSI-v2 key-values Example

Here is an example of a Incident in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446",
  "type": "Incident",
  "incident_id": "edfc026c-c504-5fd4-9c7d-d6f8933e8446",
  "incident_type": "harsh_stopping",
  "incident_time": 1794503310000,
  "discovery_time": 1794503311000,
  "publication_time": 1794503345000,
  "last_updated": 1794505200000,
  "description": "Hard braking detected by the on-board accelerometer while on a bike lane; no fall and no injury reported.",
  "severity": "low",
  "medical_dispatch": false,
  "medical_transport": false,
  "report_type": "operator telematics",
  "preliminary": false,
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
}
```

</details>

#### Incident NGSI-v2 normalized Example

Here is an example of a Incident in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446",
  "type": "Incident",
  "incident_id": {
    "type": "Text",
    "value": "edfc026c-c504-5fd4-9c7d-d6f8933e8446"
  },
  "incident_type": {
    "type": "Text",
    "value": "harsh_stopping"
  },
  "incident_time": {
    "type": "Number",
    "value": 1794503310000
  },
  "discovery_time": {
    "type": "Number",
    "value": 1794503311000
  },
  "publication_time": {
    "type": "Number",
    "value": 1794503345000
  },
  "last_updated": {
    "type": "Number",
    "value": 1794505200000
  },
  "description": {
    "type": "Text",
    "value": "Hard braking detected by the on-board accelerometer while on a bike lane; no fall and no injury reported."
  },
  "severity": {
    "type": "Text",
    "value": "low"
  },
  "medical_dispatch": {
    "type": "Boolean",
    "value": false
  },
  "medical_transport": {
    "type": "Boolean",
    "value": false
  },
  "report_type": {
    "type": "Text",
    "value": "operator telematics"
  },
  "preliminary": {
    "type": "Boolean",
    "value": false
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  }
}
```

</details>

#### Incident NGSI-LD key-values Example

Here is an example of a Incident in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446",
  "type": "Incident",
  "incident_id": "edfc026c-c504-5fd4-9c7d-d6f8933e8446",
  "incident_type": "harsh_stopping",
  "incident_time": 1794503310000,
  "discovery_time": 1794503311000,
  "publication_time": 1794503345000,
  "last_updated": 1794505200000,
  "description": "Hard braking detected by the on-board accelerometer while on a bike lane; no fall and no injury reported.",
  "severity": "low",
  "medical_dispatch": false,
  "medical_transport": false,
  "report_type": "operator telematics",
  "preliminary": false,
  "source": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Incident/context.jsonld"
  ]
}
```

</details>

#### Incident NGSI-LD normalized Example

Here is an example of a Incident in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Incident:edfc026c-c504-5fd4-9c7d-d6f8933e8446",
  "type": "Incident",
  "incident_id": {
    "type": "Property",
    "value": "edfc026c-c504-5fd4-9c7d-d6f8933e8446"
  },
  "incident_type": {
    "type": "Property",
    "value": "harsh_stopping"
  },
  "incident_time": {
    "type": "Property",
    "value": 1794503310000
  },
  "discovery_time": {
    "type": "Property",
    "value": 1794503311000
  },
  "publication_time": {
    "type": "Property",
    "value": 1794503345000
  },
  "last_updated": {
    "type": "Property",
    "value": 1794505200000
  },
  "description": {
    "type": "Property",
    "value": "Hard braking detected by the on-board accelerometer while on a bike lane; no fall and no injury reported."
  },
  "severity": {
    "type": "Property",
    "value": "low"
  },
  "medical_dispatch": {
    "type": "Property",
    "value": false
  },
  "medical_transport": {
    "type": "Property",
    "value": false
  },
  "report_type": {
    "type": "Property",
    "value": "operator telematics"
  },
  "preliminary": {
    "type": "Property",
    "value": false
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (MDS trip, event and telemetry data is sensitive location data, so no real feed is used). Fictitious provider, vehicle, trip and incident identifiers (UUIDv5, not in the MDS providers.csv registry); positions are approximate points in downtown Louisville, KY, matching the Louisville municipal-boundary Geography example of the MDS repository. Structure: Mobility Data Specification 2.1.0, CC BY 4.0, Open Mobility Foundation."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mds/models/Incident/context.jsonld"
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
