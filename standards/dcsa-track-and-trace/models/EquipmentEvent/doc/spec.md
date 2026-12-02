<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: EquipmentEvent
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The equipment event entity is a specialization of the event entity to support specification of data that only applies to an equipment event. (DCSA Track & Trace 2.2.0, OpenAPI component equipmentEvent; field names kept verbatim; deprecated fields left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:EquipmentEvent:&lt;eventID&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'EquipmentEvent'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `eventID[uuid]`: The unique identifier for the event (the message - not the source). NB: This field should be considered Metadata. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventID](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventID)
- `eventCreatedDateTime[date-time]`: The timestamp of when the event was created. NB: This field should be considered Metadata. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventCreatedDateTime](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventCreatedDateTime)
- `eventType[string]`: The Event Type of the object - to be used as a discriminator. NB: This field should be considered Metadata. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventType](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventType)
- `eventClassifierCode[string]`: Code for the event classifier can be - PLN (Planned) - ACT (Actual) - EST (Estimated). Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventClassifierCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventClassifierCode)
- `eventDateTime[date-time]`: The local date and time, where the event took place or when the event will take place, in ISO 8601 format. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventDateTime](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventDateTime)
- `equipmentEventTypeCode[string]`: Unique identifier for equipmentEventTypeCode. - LOAD (Loaded) - DISC (Discharged) - GTIN (Gated in) - GTOT (Gated out) - STUF (Stuffed) - STRP (Stripped) - PICK (Pick-up) - DROP (Drop-off) - INSP (Inspected) - RSEA (Resealed) - RMVD (Removed) More details can be found on GitHub. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentEventTypeCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentEventTypeCode)
- `equipmentReference[string]`: The unique identifier for the equipment, which should follow the BIC ISO Container Identification Number where possible. According to ISO 6346, a container identification code consists of a 4-letter prefix and a 7-digit number (composed of a 3-letter owner code, a category identifier, a serial number, and a check-digit). If a container does not comply with ISO 6346, it is suggested to follow Recommendation #2 “Container with non-ISO identification” from SMDG. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentReference](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentReference)
- `ISOEquipmentCode[string]`: Unique code for the different equipment size/type used for transporting commodities. The code is a concatenation of ISO Equipment Size Code and ISO Equipment Type Code A and follows the ISO 6346 standard. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/ISOEquipmentCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/ISOEquipmentCode)
- `emptyIndicatorCode[string]`: Code to denote whether the equipment is empty or laden. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/emptyIndicatorCode](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/emptyIndicatorCode)
- `eventLocation[object]`: generally used to capture location-related data, also for locations without UN Location Codes. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentEvent/properties/eventLocation](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentEvent/properties/eventLocation)
  - `locationName[string]`: The name of the location.
  - `latitude[string]`: Geographic coordinate that specifies the north–south position of a point on the Earth's surface.
  - `longitude[string]`: Geographic coordinate that specifies the east–west position of a point on the Earth's surface.
  - `UNLocationCode[string]`: The UN Location code specifying where the place is located.
  - `facilityCode[string]`: The code used for identifying the specific facility. This code does not include the UN Location Code.
  - `facilityCodeListProvider[string]`: The provider used for identifying the facility Code
  - `address[object]`: Address related information
- `transportCall[object]`: . Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/transportCall](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/transportCall)
  - `transportCallID[string]`: The unique identifier for a transport call
  - `carrierServiceCode[string]`: The code of the service for which the schedule details are published.
  - `exportVoyageNumber[string]`: The vessel operator-specific identifier of the export Voyage.
  - `importVoyageNumber[string]`: The vessel operator-specific identifier of the import Voyage.
  - `transportCallSequenceNumber[integer]`: Transport operator's key that uniquely identifies each individual call. This key is essential to distinguish between two separate calls at the same location within one voyage.
  - `UNLocationCode[string]`: The UN Location code specifying where the place is located.
  - `facilityCode[string]`: The code used for identifying the specific facility. This code does not include the UN Location Code.
  - `facilityCodeListProvider[string]`: The provider used for identifying the facility Code
  - `facilityTypeCode[string]`: A specialized version of the facilityCode to be used in TransportCalls. The code to identify the specific type of facility. - BOCR (Border crossing) - CLOC (Customer location) - COFS (Container freight station) - COYA (Deprecated - use OFFD intead) - OFFD (Off dock storage) - DEPO (Depot) - INTE (Inland terminal) - POTE (Port terminal) - RAMP (Ramp)
  - `otherFacility[string]`: An alternative way to capture the facility when no standardized DCSA facility code can be found.
  - `modeOfTransport[string]`: The mode of transport as defined by DCSA.
  - `location[object]`: Location of the facility. Can often be omitted when it is just repeating the contents of the UNLocationCode field.
  - `vessel[object]`: describes a floating, sea going structure (mother vessels and feeder vessels) with either an internal or external mode of propulsion designed for the transport of cargo and/or passengers. Ocean vessels are uniquely identified by an IMO number consisting of 7 digits, or alternatively by their AIS signal with an MMSI number.
- `documentReferences[array]`: An optional list of key-value (documentReferenceType-documentReferenceValue) pairs representing links to objects relevant to the event. The documentReferenceType-field is used to describe where the documentReferenceValue-field is pointing to. Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentReferences](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentReferences)
- `references[array]`: . Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/references](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/references)
- `seals[array]`: . Model: [https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/seals](https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/seals)
- `location[object]`: Geojson reference to the item. Not a DCSA field (Smart Data Models addition): a GeoJSON Point built from the latitude/longitude strings of the DCSA location of the event (eventLocation, or transportCall.location), so that NGSI-LD geo-queries work. The DCSA object is kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `emptyIndicatorCode`
- `equipmentEventTypeCode`
- `eventClassifierCode`
- `eventCreatedDateTime`
- `eventDateTime`
- `eventType`
- `id`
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
EquipmentEvent:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:EquipmentEvent:<eventID>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - EquipmentEvent
      description: NGSI-LD Entity type. It must be equal to 'EquipmentEvent'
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
    eventID:
      type: string
      description: 'The unique identifier for the event (the message - not the source). NB: This field should be considered Metadata'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventID
      format: uuid
      examples:
      - 3cecb101-7a1a-43a4-9d62-e88a131651e2
    eventCreatedDateTime:
      type: string
      description: 'The timestamp of when the event was created. NB: This field should be considered Metadata'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventCreatedDateTime
      format: date-time
      examples:
      - '2021-01-09T14:12:56+01:00'
    eventType:
      type: string
      description: 'The Event Type of the object - to be used as a discriminator. NB: This field should be considered Metadata'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventType
      examples:
      - EQUIPMENT
      enum:
      - EQUIPMENT
    eventClassifierCode:
      type: string
      description: Code for the event classifier can be - PLN (Planned) - ACT (Actual) - EST (Estimated)
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventClassifierCode
      examples:
      - EST
      enum:
      - PLN
      - ACT
      - EST
    eventDateTime:
      type: string
      description: The local date and time, where the event took place or when the event will take place, in ISO 8601 format.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/eventDateTime
      format: date-time
      examples:
      - '2019-11-12T07:41:00+08:30'
    equipmentEventTypeCode:
      type: string
      description: Unique identifier for equipmentEventTypeCode. - LOAD (Loaded) - DISC (Discharged) - GTIN (Gated in) - GTOT (Gated out) - STUF (Stuffed) - STRP (Stripped) - PICK (Pick-up) - DROP (Drop-off) - INSP (Inspected) - RSEA (Resealed) - RMVD (Removed) More details can be found on GitHub
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentEventTypeCode
      examples:
      - LOAD
      enum:
      - LOAD
      - DISC
      - GTIN
      - GTOT
      - STUF
      - STRP
      - PICK
      - DROP
      - INSP
      - RSEA
      - RMVD
    equipmentReference:
      maxLength: 15
      type: string
      description: 'The unique identifier for the equipment, which should follow the BIC ISO Container Identification Number where possible. According to ISO 6346, a container identification code consists of a 4-letter prefix and a 7-digit number (composed of a 3-letter owner code, a category identifier, a serial number, and a check-digit). If a container does not comply with ISO 6346, it is suggested to follow Recommendation #2 “Container with non-ISO identification” from SMDG.'
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentReference
      examples:
      - APZU4812090
    ISOEquipmentCode:
      maxLength: 4
      type: string
      description: Unique code for the different equipment size/type used for transporting commodities. The code is a concatenation of ISO Equipment Size Code and ISO Equipment Type Code A and follows the ISO 6346 standard.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/ISOEquipmentCode
      examples:
      - 22GP
    emptyIndicatorCode:
      type: string
      description: Code to denote whether the equipment is empty or laden.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/emptyIndicatorCode
      examples:
      - EMPTY
      enum:
      - EMPTY
      - LADEN
    eventLocation:
      type: object
      properties:
        locationName:
          maxLength: 100
          type: string
          description: The name of the location.
          examples:
          - Eiffel Tower
        latitude:
          maxLength: 10
          type: string
          description: Geographic coordinate that specifies the north–south position of a point on the Earth's surface.
          examples:
          - '48.8585500'
        longitude:
          maxLength: 11
          type: string
          description: Geographic coordinate that specifies the east–west position of a point on the Earth's surface.
          examples:
          - '2.294492036'
        UNLocationCode:
          maxLength: 5
          type: string
          description: The UN Location code specifying where the place is located.
          examples:
          - FRPAR
        facilityCode:
          maxLength: 6
          type: string
          description: The code used for identifying the specific facility. This code does not include the UN Location Code.
          examples:
          - ADT
        facilityCodeListProvider:
          type: string
          description: The provider used for identifying the facility Code
          examples:
          - SMDG
          enum:
          - BIC
          - SMDG
        address:
          type: object
          properties:
            name:
              maxLength: 100
              type: string
              description: Name of the address
              examples:
              - Henrik
            street:
              maxLength: 100
              type: string
              description: The name of the street of the party’s address.
              examples:
              - Kronprincessegade
            streetNumber:
              maxLength: 50
              type: string
              description: The number of the street of the party’s address.
              examples:
              - '54'
            floor:
              maxLength: 50
              type: string
              description: The floor of the party’s street number.
              examples:
              - 5. sal
            postCode:
              maxLength: 10
              type: string
              description: The post code of the party’s address.
              examples:
              - '1306'
            city:
              maxLength: 65
              type: string
              description: The city name of the party’s address.
              examples:
              - København
            stateRegion:
              maxLength: 65
              type: string
              description: The state/region of the party’s address.
              examples:
              - N/A
            country:
              maxLength: 75
              type: string
              description: The country of the party’s address.
              examples:
              - Denmark
          description: Address related information
      description: generally used to capture location-related data, also for locations without UN Location Codes.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/equipmentEvent/properties/eventLocation
    transportCall:
      type: object
      properties:
        transportCallID:
          maxLength: 100
          type: string
          description: The unique identifier for a transport call
          examples:
          - 123e4567-e89b-12d3-a456-426614174000
        carrierServiceCode:
          maxLength: 5
          type: string
          description: The code of the service for which the schedule details are published.
          examples:
          - FE1
        exportVoyageNumber:
          maxLength: 50
          type: string
          description: The vessel operator-specific identifier of the export Voyage.
          examples:
          - 2103S
        importVoyageNumber:
          maxLength: 50
          type: string
          description: The vessel operator-specific identifier of the import Voyage.
          examples:
          - 2103N
        transportCallSequenceNumber:
          type: integer
          description: Transport operator's key that uniquely identifies each individual call. This key is essential to distinguish between two separate calls at the same location within one voyage.
          examples:
          - 2
        UNLocationCode:
          maxLength: 5
          type: string
          description: The UN Location code specifying where the place is located.
          examples:
          - FRPAR
        facilityCode:
          maxLength: 6
          type: string
          description: The code used for identifying the specific facility. This code does not include the UN Location Code.
          examples:
          - ADT
        facilityCodeListProvider:
          type: string
          description: The provider used for identifying the facility Code
          examples:
          - SMDG
          enum:
          - BIC
          - SMDG
        facilityTypeCode:
          type: string
          description: A specialized version of the facilityCode to be used in TransportCalls. The code to identify the specific type of facility. - BOCR (Border crossing) - CLOC (Customer location) - COFS (Container freight station) - COYA (Deprecated - use OFFD intead) - OFFD (Off dock storage) - DEPO (Depot) - INTE (Inland terminal) - POTE (Port terminal) - RAMP (Ramp)
          examples:
          - POTE
          enum:
          - BOCR
          - CLOC
          - COFS
          - COYA
          - OFFD
          - DEPO
          - INTE
          - POTE
          - RAMP
        otherFacility:
          maxLength: 50
          type: string
          description: An alternative way to capture the facility when no standardized DCSA facility code can be found.
          examples:
          - Depot location or address
        modeOfTransport:
          type: string
          description: The mode of transport as defined by DCSA.
          enum:
          - VESSEL
          - RAIL
          - TRUCK
          - BARGE
        location:
          type: object
          properties:
            locationName:
              maxLength: 100
              type: string
              description: The name of the location.
              examples:
              - Eiffel Tower
            latitude:
              maxLength: 10
              type: string
              description: Geographic coordinate that specifies the north–south position of a point on the Earth's surface.
              examples:
              - '48.8585500'
            longitude:
              maxLength: 11
              type: string
              description: Geographic coordinate that specifies the east–west position of a point on the Earth's surface.
              examples:
              - '2.294492036'
            UNLocationCode:
              maxLength: 5
              type: string
              description: The UN Location code specifying where the place is located.
              examples:
              - FRPAR
            facilityCode:
              maxLength: 6
              type: string
              description: The code used for identifying the specific facility. This code does not include the UN Location Code.
              examples:
              - ADT
            facilityCodeListProvider:
              type: string
              description: The provider used for identifying the facility Code
              examples:
              - SMDG
              enum:
              - BIC
              - SMDG
            address:
              type: object
              properties:
                name:
                  maxLength: 100
                  type: string
                  description: Name of the address
                  examples:
                  - Henrik
                street:
                  maxLength: 100
                  type: string
                  description: The name of the street of the party’s address.
                  examples:
                  - Kronprincessegade
                streetNumber:
                  maxLength: 50
                  type: string
                  description: The number of the street of the party’s address.
                  examples:
                  - '54'
                floor:
                  maxLength: 50
                  type: string
                  description: The floor of the party’s street number.
                  examples:
                  - 5. sal
                postCode:
                  maxLength: 10
                  type: string
                  description: The post code of the party’s address.
                  examples:
                  - '1306'
                city:
                  maxLength: 65
                  type: string
                  description: The city name of the party’s address.
                  examples:
                  - København
                stateRegion:
                  maxLength: 65
                  type: string
                  description: The state/region of the party’s address.
                  examples:
                  - N/A
                country:
                  maxLength: 75
                  type: string
                  description: The country of the party’s address.
                  examples:
                  - Denmark
              description: Address related information
          description: Location of the facility. Can often be omitted when it is just repeating the contents of the UNLocationCode field.
          examples:
          - null
        vessel:
          type: object
          properties:
            vesselIMONumber:
              maxLength: 7
              type: string
              description: The unique reference for a registered Vessel. The reference is the International Maritime Organisation (IMO) number, also sometimes known as the Lloyd's register code, which does not change during the lifetime of the vessel
              examples:
              - '9321483'
            vesselName:
              maxLength: 35
              type: string
              description: The name of the Vessel given by the Vessel Operator and registered with IMO.
              examples:
              - King of the Seas
            vesselFlag:
              maxLength: 2
              type: string
              description: The flag of the nation whose laws the vessel is registered under. This is the ISO 3166 two-letter country code
              examples:
              - DE
            vesselCallSignNumber:
              maxLength: 10
              type: string
              description: A unique alphanumeric identity that belongs to the vessel and is assigned by the International Telecommunication Union (ITU). It consists of a threeletter alphanumeric prefix that indicates nationality, followed by one to four characters to identify the individual vessel. For instance, vessels registered under Denmark are assigned the prefix ranges 5PA-5QZ, OUAOZZ, and XPA-XPZ. The Call Sign changes whenever a vessel changes its flag.
              examples:
              - NCVV
            vesselOperatorCarrierCode:
              maxLength: 10
              type: string
              description: The carrier who is in charge of the vessel operation based on either the SMDG or SCAC code lists
              examples:
              - MAEU
            vesselOperatorCarrierCodeListProvider:
              type: string
              description: Identifies the code list provider used for the operator and partner carriercodes.
              examples:
              - NMFTA
              enum:
              - SMDG
              - NMFTA
          required:
          - vesselIMONumber
          description: describes a floating, sea going structure (mother vessels and feeder vessels) with either an internal or external mode of propulsion designed for the transport of cargo and/or passengers. Ocean vessels are uniquely identified by an IMO number consisting of 7 digits, or alternatively by their AIS signal with an MMSI number.
      required:
      - modeOfTransport
      - transportCallID
      description: ''
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/transportCall
    documentReferences:
      type: array
      description: An optional list of key-value (documentReferenceType-documentReferenceValue) pairs representing links to objects relevant to the event. The documentReferenceType-field is used to describe where the documentReferenceValue-field is pointing to.
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/documentReferences
      examples:
      - - documentReferenceType: BKG
          documentReferenceValue: ABC123123123
        - documentReferenceType: TRD
          documentReferenceValue: 85943567-eedb-98d3-f4ed-aed697474ed4
      items:
        type: object
        properties:
          documentReferenceType:
            type: string
            description: Describes where the documentReferenceValue is pointing to (BKG = Booking, TRD = Transport Document.)
            examples:
            - BKG
            enum:
            - BKG
            - TRD
          documentReferenceValue:
            type: string
            description: The value of the identifier the documentReferenceType is describing
            examples:
            - 123e4567-e89b-12d3-a456-426614174000
    references:
      type: array
      items:
        type: object
        properties:
          referenceType:
            type: string
            description: The reference type codes defined by DCSA. - FF (Freight Forwarder’s Reference) - SI (Shipper’s Reference) - PO (Purchase Order Reference) - CR (Customer’s Reference) - AAO (Consignee’s Reference) - EQ (Equipment Reference)
            examples:
            - FF
            enum:
            - FF
            - SI
            - PO
            - CR
            - AAO
            - EQ
          referenceValue:
            maxLength: 100
            type: string
            description: The actual value of the reference.
        required:
        - referenceType
        - referenceValue
        description: references provided by the shipper or freight forwarder at the time of booking or at the time of providing shipping instruction. Carriers share it back when providing track and trace event updates, some are also printed on the B/L. Customers can use these references to track shipments in their internal systems.
      description: ''
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/references
    seals:
      type: array
      items:
        type: object
        properties:
          sealNumber:
            maxLength: 15
            type: string
            description: Identifies a seal affixed to the container.
          sealSource:
            type: string
            description: The source of the seal, namely who has affixed the seal. This attribute links to the Seal Source ID defined in the Seal Source reference data entity. - CAR (Carrier) - SHI (Shipper) - PHY (Phytosanitary) - VET (Veterinary) - CUS (Customs)
            examples:
            - CUS
            enum:
            - CAR
            - SHI
            - PHY
            - VET
            - CUS
          sealType:
            type: string
            description: The type of seal. This attribute links to the Seal Type ID defined in the Seal Type reference data entity. - KLP (Keyless padlock) - BLT (Bolt) - WIR (Wire)
            examples:
            - WIR
            enum:
            - KLP
            - BLT
            - WIR
        required:
        - sealNumber
        - sealType
        description: addresses the seal-related information associated with the shipment equipment. A seal is put on a shipment equipment once it is loaded. This seal is meant to stay on until the shipment equipment reaches its final destination.
      description: ''
      x-ngsi:
        type: Property
        model: https://api.swaggerhub.com/apis/dcsaorg/DCSA_TNT/2.2.0#/components/schemas/seals
    location:
      type: object
      description: 'Geojson reference to the item. Not a DCSA field (Smart Data Models addition): a GeoJSON Point built from the latitude/longitude strings of the DCSA location of the event (eventLocation, or transportCall.location), so that NGSI-LD geo-queries work. The DCSA object is kept unchanged.'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
        coordinates:
          type: array
          minItems: 2
          items:
            type: number
      required:
      - type
      - coordinates
  type: object
  description: The equipment event entity is a specialization of the event entity to support specification of data that only applies to an equipment event. (DCSA Track & Trace 2.2.0, OpenAPI component equipmentEvent; field names kept verbatim; deprecated fields left out.)
  required:
  - id
  - type
  - eventClassifierCode
  - eventDateTime
  - eventType
  - eventCreatedDateTime
  - emptyIndicatorCode
  - equipmentEventTypeCode
  x-version: 0.0.1
  x-model-tags: DCSA,TrackAndTrace,ContainerShipping,Logistics,Maritime
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/dcsa-track-and-trace/models/EquipmentEvent/schema.json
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

#### EquipmentEvent NGSI-v2 key-values Example

Here is an example of a EquipmentEvent in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EquipmentEvent:a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582",
  "type": "EquipmentEvent",
  "eventID": "a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582",
  "eventCreatedDateTime": "2026-11-12T14:06:31Z",
  "eventType": "EQUIPMENT",
  "eventClassifierCode": "ACT",
  "eventDateTime": "2026-11-12T15:05:00+01:00",
  "equipmentEventTypeCode": "LOAD",
  "equipmentReference": "CSQU3054383",
  "ISOEquipmentCode": "22G1",
  "emptyIndicatorCode": "LADEN",
  "eventLocation": {
    "locationName": "Port of Rotterdam, Maasvlakte",
    "latitude": "51.9533",
    "longitude": "4.0333",
    "UNLocationCode": "NLRTM"
  },
  "transportCall": {
    "transportCallID": "TC-NLRTM-0461W-01",
    "carrierServiceCode": "EX1",
    "exportVoyageNumber": "0461W",
    "importVoyageNumber": "0460E",
    "transportCallSequenceNumber": 1,
    "UNLocationCode": "NLRTM",
    "facilityTypeCode": "POTE",
    "modeOfTransport": "VESSEL",
    "location": {
      "locationName": "Port of Rotterdam, Maasvlakte",
      "latitude": "51.9533",
      "longitude": "4.0333",
      "UNLocationCode": "NLRTM"
    },
    "vessel": {
      "vesselIMONumber": "9999993",
      "vesselName": "EXAMPLE EXPRESS",
      "vesselFlag": "NL"
    }
  },
  "documentReferences": [
    {
      "documentReferenceType": "BKG",
      "documentReferenceValue": "BKG2611000123"
    }
  ],
  "seals": [
    {
      "sealNumber": "SL0482215",
      "sealSource": "CAR",
      "sealType": "BLT"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      4.0333,
      51.9533
    ]
  },
  "source": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA."
}
```

</details>

#### EquipmentEvent NGSI-v2 normalized Example

Here is an example of a EquipmentEvent in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EquipmentEvent:a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582",
  "type": "EquipmentEvent",
  "eventID": {
    "type": "Text",
    "value": "a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582"
  },
  "eventCreatedDateTime": {
    "type": "DateTime",
    "value": "2026-11-12T14:06:31Z"
  },
  "eventType": {
    "type": "Text",
    "value": "EQUIPMENT"
  },
  "eventClassifierCode": {
    "type": "Text",
    "value": "ACT"
  },
  "eventDateTime": {
    "type": "DateTime",
    "value": "2026-11-12T15:05:00+01:00"
  },
  "equipmentEventTypeCode": {
    "type": "Text",
    "value": "LOAD"
  },
  "equipmentReference": {
    "type": "Text",
    "value": "CSQU3054383"
  },
  "ISOEquipmentCode": {
    "type": "Text",
    "value": "22G1"
  },
  "emptyIndicatorCode": {
    "type": "Text",
    "value": "LADEN"
  },
  "eventLocation": {
    "type": "StructuredValue",
    "value": {
      "locationName": "Port of Rotterdam, Maasvlakte",
      "latitude": "51.9533",
      "longitude": "4.0333",
      "UNLocationCode": "NLRTM"
    }
  },
  "transportCall": {
    "type": "StructuredValue",
    "value": {
      "transportCallID": "TC-NLRTM-0461W-01",
      "carrierServiceCode": "EX1",
      "exportVoyageNumber": "0461W",
      "importVoyageNumber": "0460E",
      "transportCallSequenceNumber": 1,
      "UNLocationCode": "NLRTM",
      "facilityTypeCode": "POTE",
      "modeOfTransport": "VESSEL",
      "location": {
        "locationName": "Port of Rotterdam, Maasvlakte",
        "latitude": "51.9533",
        "longitude": "4.0333",
        "UNLocationCode": "NLRTM"
      },
      "vessel": {
        "vesselIMONumber": "9999993",
        "vesselName": "EXAMPLE EXPRESS",
        "vesselFlag": "NL"
      }
    }
  },
  "documentReferences": {
    "type": "StructuredValue",
    "value": [
      {
        "documentReferenceType": "BKG",
        "documentReferenceValue": "BKG2611000123"
      }
    ]
  },
  "seals": {
    "type": "StructuredValue",
    "value": [
      {
        "sealNumber": "SL0482215",
        "sealSource": "CAR",
        "sealType": "BLT"
      }
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        4.0333,
        51.9533
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA."
  }
}
```

</details>

#### EquipmentEvent NGSI-LD key-values Example

Here is an example of a EquipmentEvent in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EquipmentEvent:a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582",
  "type": "EquipmentEvent",
  "eventID": "a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582",
  "eventCreatedDateTime": "2026-11-12T14:06:31Z",
  "eventType": "EQUIPMENT",
  "eventClassifierCode": "ACT",
  "eventDateTime": "2026-11-12T15:05:00+01:00",
  "equipmentEventTypeCode": "LOAD",
  "equipmentReference": "CSQU3054383",
  "ISOEquipmentCode": "22G1",
  "emptyIndicatorCode": "LADEN",
  "eventLocation": {
    "locationName": "Port of Rotterdam, Maasvlakte",
    "latitude": "51.9533",
    "longitude": "4.0333",
    "UNLocationCode": "NLRTM"
  },
  "transportCall": {
    "transportCallID": "TC-NLRTM-0461W-01",
    "carrierServiceCode": "EX1",
    "exportVoyageNumber": "0461W",
    "importVoyageNumber": "0460E",
    "transportCallSequenceNumber": 1,
    "UNLocationCode": "NLRTM",
    "facilityTypeCode": "POTE",
    "modeOfTransport": "VESSEL",
    "location": {
      "locationName": "Port of Rotterdam, Maasvlakte",
      "latitude": "51.9533",
      "longitude": "4.0333",
      "UNLocationCode": "NLRTM"
    },
    "vessel": {
      "vesselIMONumber": "9999993",
      "vesselName": "EXAMPLE EXPRESS",
      "vesselFlag": "NL"
    }
  },
  "documentReferences": [
    {
      "documentReferenceType": "BKG",
      "documentReferenceValue": "BKG2611000123"
    }
  ],
  "seals": [
    {
      "sealNumber": "SL0482215",
      "sealSource": "CAR",
      "sealType": "BLT"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      4.0333,
      51.9533
    ]
  },
  "source": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/dcsa-track-and-trace/models/EquipmentEvent/context.jsonld"
  ]
}
```

</details>

#### EquipmentEvent NGSI-LD normalized Example

Here is an example of a EquipmentEvent in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:EquipmentEvent:a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582",
  "type": "EquipmentEvent",
  "eventID": {
    "type": "Property",
    "value": "a7d0e5b2-41c9-4f3a-8e26-90b1c4d7f582"
  },
  "eventCreatedDateTime": {
    "type": "Property",
    "value": "2026-11-12T14:06:31Z"
  },
  "eventType": {
    "type": "Property",
    "value": "EQUIPMENT"
  },
  "eventClassifierCode": {
    "type": "Property",
    "value": "ACT"
  },
  "eventDateTime": {
    "type": "Property",
    "value": "2026-11-12T15:05:00+01:00"
  },
  "equipmentEventTypeCode": {
    "type": "Property",
    "value": "LOAD"
  },
  "equipmentReference": {
    "type": "Property",
    "value": "CSQU3054383"
  },
  "ISOEquipmentCode": {
    "type": "Property",
    "value": "22G1"
  },
  "emptyIndicatorCode": {
    "type": "Property",
    "value": "LADEN"
  },
  "eventLocation": {
    "type": "Property",
    "value": {
      "locationName": "Port of Rotterdam, Maasvlakte",
      "latitude": "51.9533",
      "longitude": "4.0333",
      "UNLocationCode": "NLRTM"
    }
  },
  "transportCall": {
    "type": "Property",
    "value": {
      "transportCallID": "TC-NLRTM-0461W-01",
      "carrierServiceCode": "EX1",
      "exportVoyageNumber": "0461W",
      "importVoyageNumber": "0460E",
      "transportCallSequenceNumber": 1,
      "UNLocationCode": "NLRTM",
      "facilityTypeCode": "POTE",
      "modeOfTransport": "VESSEL",
      "location": {
        "locationName": "Port of Rotterdam, Maasvlakte",
        "latitude": "51.9533",
        "longitude": "4.0333",
        "UNLocationCode": "NLRTM"
      },
      "vessel": {
        "vesselIMONumber": "9999993",
        "vesselName": "EXAMPLE EXPRESS",
        "vesselFlag": "NL"
      }
    }
  },
  "documentReferences": {
    "type": "Property",
    "value": [
      {
        "documentReferenceType": "BKG",
        "documentReferenceValue": "BKG2611000123"
      }
    ]
  },
  "seals": {
    "type": "Property",
    "value": [
      {
        "sealNumber": "SL0482215",
        "sealSource": "CAR",
        "sealType": "BLT"
      }
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        4.0333,
        51.9533
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (DCSA publishes no open event data). Codes are real reference values (UN/LOCODE NLRTM, DCSA/ISO code lists, ISO 6346 sample container number CSQU3054383); the vessel, voyage, booking and seal are fictitious. Structure: DCSA Track & Trace 2.2.0, Apache-2.0, DCSA."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/dcsa-track-and-trace/models/EquipmentEvent/context.jsonld"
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
