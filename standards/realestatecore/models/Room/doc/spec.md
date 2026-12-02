<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Room
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A room within a building (rec:Room, RealEstateCore 4.1; REC gives no definition of its own). Modelled generically: the specific room type -- 95 classes such as Office, ConferenceRoom, CookingRoom, Bedroom, Lobby, OperatingRoom -- is carried in recClass rather than as 95 separate entity types.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Room'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source). Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Not a REC term. Model: [https://schema.org/description](https://schema.org/description)
- `identifiers[object]`: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map&lt;string,string&gt;).
- `customTags[object]`: Map of free-form boolean tags (REC 'customTags', DTDL Map&lt;string,boolean&gt;).
- `customProperties[object]`: Namespaced extension properties: a map from namespace to a map of property name to string value (REC 'customProperties', DTDL Map&lt;string,Map&lt;string,string&gt;&gt;).
- `recClass[uri]`: The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 95 non-deprecated classes in the rec:Room hierarchy (this class and all its subclasses), all allowed here: AdmittingRoom; Atrium; Auditorium; BackOffice; BarRoom; Bathroom; Bedroom; BicycleGarage; Cabinet; CableRoom; CafeteriaRoom; Cinema; Classroom; CleaningRoom; ClimateControlRoom (Climate-control room); CloakRoom; ConferenceRoom; ConversationRoom; CookingRoom; CopyingRoom; DataServerRoom; DiningRoom; DisabledToilet; DishingRoom; DressingRoom; EducationalRoom; ElectricityRoom; ElevatorRoom; ElevatorShaft; Entrance; ExerciseRoom; ExhibitionRoom; FittingRoom; FoodHandlingRoom (Food-handling room); Garage; GroupRoom; Hallway; HealthcareRoom; Kitchenette; Laboratory; LaboratoryDry (Laboratory (dry)); LaboratoryWet (Laboratory (wet)); LaundryRoom; Library; LivingRoom; LoadingReceivingRoom (Loading/receiving room); Lobby; LockerRoom; Lounge; MailRoom; MainEntrance; MeditationRoom; Morgue; MothersRoom (Mothers' room); MultiPurposeRoom (Multi-purpose room); NeonatalNursingRoom; Office; OfficeLandscape; OfficeRoom; OperatingRoom; OutpatientServicesRoom; Pantry; PersonalHygiene (Personal hygiene room); PharmacyRoom; PhoneBooth; RadiologyRoom; Reception; RecordingRoom; RecreationalRoom; RestingRoom; RetailRoom; Room; Sauna; SecurityRoom; ServiceEntrance; ServiceShaft; Shelter; ShelterGasLock; ShelterRoom; ShowerRoom; SmallStudyRoom; SprinklerRoom; StaffRoom; Stairwell; Storage; TeamRoom; TelecommunicationRoom; Theater; TherapyRoom; Toilet; TreatmentRoom; TreatmentWaitingRoom; UtilitiesRoom; WasteManagementRoom; Workshop.
- `location[object]`: GeoJSON geometry of the item (RFC 7946). Corresponds to REC's 'geometry' (a GeoJSON Geometry; 'Polygon representing the spatial extent of this Space' / 'the position or extent of the asset'), carried in the NGSI-LD core 'location' attribute instead of a separate Geometry information object.
  - `type[string]`
  - `coordinates[array]`
  - `bbox[array]`
- `hasPart[array]`: Sub-spaces of this space (rec:Space): a Site has Buildings, a Building has Levels, a Level has Rooms, a Zone groups Rooms, etc.
- `isPartOf[uri]`: The single space (rec:Space) this space is part of (SHACL maxCount 1).
- `isLocationOf[array]`: Things located in this space (e.g. Assets), as URIs. Inverse of Asset.locatedIn.
- `address[object]`: Physical postal address of the architecture (rec:address -&gt; rec:PostalAddress). REC models the address as a separate information object; here it is inlined with REC's own field names.
  - `addressLine1[string]`: Address line 1 (rec:addressLine1).
  - `addressLine2[string]`: Address line 2 (rec:addressLine2).
  - `city[string]`: City (rec:city).
  - `postalCode[string]`: Postal code (rec:postalCode).
  - `region[string]`: Region, state or province (rec:region).
  - `country[string]`: Country name, or an ISO 3166-1 alpha-2 code such as 'SE', 'US' (rec:country).
- `area[object]`: Business-relevant area measurements (rec:area -&gt; rec:ArchitectureArea), inlined. REC deliberately leaves the unit and measurement standard to the deployment ('as the exact requirements on these measurements will vary from case to case or jurisdiction to jurisdiction'); square metres (MTK) are recommended.
  - `grossArea[number]`: Gross area (rec:grossArea).
  - `netArea[number]`: Net area (rec:netArea).
  - `rentableArea[number]`: Rentable area (rec:rentableArea).
- `capacity[object]`: Business-relevant capacity measurements (rec:capacity -&gt; rec:ArchitectureCapacity), inlined.
  - `maxOccupancy[integer]`: Maximum occupancy, e.g. per building code (rec:maxOccupancy).
  - `seatingCapacity[integer]`: Seating capacity (rec:seatingCapacity).
- `containsElement[array]`: BuildingElements contained in this space.
- `adjacentElement[array]`: BuildingElements adjacent to this space.
- `intersectingElement[array]`: BuildingElements intersecting this space.
- `hasPoint[array]`: Brick Points (sensors, setpoints, commands...) associated with this space -- see the brick-schema candidate's Point and sensor models.
- `isFedBy[array]`: Equipment or systems that feed this space (e.g. an HVAC unit supplying air).
- `architectedBy[array]`: Agents (Organization/Person) that designed this architecture.
- `constructedBy[array]`: Agents that constructed this architecture.
- `operatedBy[array]`: Agents that operate this architecture.
- `ownedBy[array]`: Agents that own this architecture.
- `documentation[array]`: Documents describing this entity (rec:Document, e.g. manuals, drawings, contracts), as URIs.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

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
Room:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Room
      description: NGSI-LD Entity type. It must be equal to 'Room'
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
      description: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source).
      x-ngsi:
        type: Property
        model: https://schema.org/name
    description:
      type: string
      description: A description of this item. Not a REC term.
      x-ngsi:
        type: Property
        model: https://schema.org/description
    identifiers:
      type: object
      additionalProperties:
        type: string
      description: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map<string,string>).
      x-ngsi:
        type: Property
    customTags:
      type: object
      additionalProperties:
        type: boolean
      description: Map of free-form boolean tags (REC 'customTags', DTDL Map<string,boolean>).
      x-ngsi:
        type: Property
    customProperties:
      type: object
      additionalProperties:
        type: object
        additionalProperties:
          type: string
      description: 'Namespaced extension properties: a map from namespace to a map of property name to string value (REC ''customProperties'', DTDL Map<string,Map<string,string>>).'
      x-ngsi:
        type: Property
    recClass:
      type: string
      format: uri
      enum:
      - https://w3id.org/rec#AdmittingRoom
      - https://w3id.org/rec#Atrium
      - https://w3id.org/rec#Auditorium
      - https://w3id.org/rec#BackOffice
      - https://w3id.org/rec#BarRoom
      - https://w3id.org/rec#Bathroom
      - https://w3id.org/rec#Bedroom
      - https://w3id.org/rec#BicycleGarage
      - https://w3id.org/rec#Cabinet
      - https://w3id.org/rec#CableRoom
      - https://w3id.org/rec#CafeteriaRoom
      - https://w3id.org/rec#Cinema
      - https://w3id.org/rec#Classroom
      - https://w3id.org/rec#CleaningRoom
      - https://w3id.org/rec#ClimateControlRoom
      - https://w3id.org/rec#CloakRoom
      - https://w3id.org/rec#ConferenceRoom
      - https://w3id.org/rec#ConversationRoom
      - https://w3id.org/rec#CookingRoom
      - https://w3id.org/rec#CopyingRoom
      - https://w3id.org/rec#DataServerRoom
      - https://w3id.org/rec#DiningRoom
      - https://w3id.org/rec#DisabledToilet
      - https://w3id.org/rec#DishingRoom
      - https://w3id.org/rec#DressingRoom
      - https://w3id.org/rec#EducationalRoom
      - https://w3id.org/rec#ElectricityRoom
      - https://w3id.org/rec#ElevatorRoom
      - https://w3id.org/rec#ElevatorShaft
      - https://w3id.org/rec#Entrance
      - https://w3id.org/rec#ExerciseRoom
      - https://w3id.org/rec#ExhibitionRoom
      - https://w3id.org/rec#FittingRoom
      - https://w3id.org/rec#FoodHandlingRoom
      - https://w3id.org/rec#Garage
      - https://w3id.org/rec#GroupRoom
      - https://w3id.org/rec#Hallway
      - https://w3id.org/rec#HealthcareRoom
      - https://w3id.org/rec#Kitchenette
      - https://w3id.org/rec#Laboratory
      - https://w3id.org/rec#LaboratoryDry
      - https://w3id.org/rec#LaboratoryWet
      - https://w3id.org/rec#LaundryRoom
      - https://w3id.org/rec#Library
      - https://w3id.org/rec#LivingRoom
      - https://w3id.org/rec#LoadingReceivingRoom
      - https://w3id.org/rec#Lobby
      - https://w3id.org/rec#LockerRoom
      - https://w3id.org/rec#Lounge
      - https://w3id.org/rec#MailRoom
      - https://w3id.org/rec#MainEntrance
      - https://w3id.org/rec#MeditationRoom
      - https://w3id.org/rec#Morgue
      - https://w3id.org/rec#MothersRoom
      - https://w3id.org/rec#MultiPurposeRoom
      - https://w3id.org/rec#NeonatalNursingRoom
      - https://w3id.org/rec#Office
      - https://w3id.org/rec#OfficeLandscape
      - https://w3id.org/rec#OfficeRoom
      - https://w3id.org/rec#OperatingRoom
      - https://w3id.org/rec#OutpatientServicesRoom
      - https://w3id.org/rec#Pantry
      - https://w3id.org/rec#PersonalHygiene
      - https://w3id.org/rec#PharmacyRoom
      - https://w3id.org/rec#PhoneBooth
      - https://w3id.org/rec#RadiologyRoom
      - https://w3id.org/rec#Reception
      - https://w3id.org/rec#RecordingRoom
      - https://w3id.org/rec#RecreationalRoom
      - https://w3id.org/rec#RestingRoom
      - https://w3id.org/rec#RetailRoom
      - https://w3id.org/rec#Room
      - https://w3id.org/rec#Sauna
      - https://w3id.org/rec#SecurityRoom
      - https://w3id.org/rec#ServiceEntrance
      - https://w3id.org/rec#ServiceShaft
      - https://w3id.org/rec#Shelter
      - https://w3id.org/rec#ShelterGasLock
      - https://w3id.org/rec#ShelterRoom
      - https://w3id.org/rec#ShowerRoom
      - https://w3id.org/rec#SmallStudyRoom
      - https://w3id.org/rec#SprinklerRoom
      - https://w3id.org/rec#StaffRoom
      - https://w3id.org/rec#Stairwell
      - https://w3id.org/rec#Storage
      - https://w3id.org/rec#TeamRoom
      - https://w3id.org/rec#TelecommunicationRoom
      - https://w3id.org/rec#Theater
      - https://w3id.org/rec#TherapyRoom
      - https://w3id.org/rec#Toilet
      - https://w3id.org/rec#TreatmentRoom
      - https://w3id.org/rec#TreatmentWaitingRoom
      - https://w3id.org/rec#UtilitiesRoom
      - https://w3id.org/rec#WasteManagementRoom
      - https://w3id.org/rec#Workshop
      description: 'The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 95 non-deprecated classes in the rec:Room hierarchy (this class and all its subclasses), all allowed here: AdmittingRoom; Atrium; Auditorium; BackOffice; BarRoom; Bathroom; Bedroom; BicycleGarage; Cabinet; CableRoom; CafeteriaRoom; Cinema; Classroom; CleaningRoom; ClimateControlRoom (Climate-control room); CloakRoom; ConferenceRoom; ConversationRoom; CookingRoom; CopyingRoom; DataServerRoom; DiningRoom; DisabledToilet; DishingRoom; DressingRoom; EducationalRoom; ElectricityRoom; ElevatorRoom; ElevatorShaft; Entrance; ExerciseRoom; ExhibitionRoom; FittingRoom; FoodHandlingRoom (Food-handling room); Garage; GroupRoom; Hallway; HealthcareRoom; Kitchenette; Laboratory; LaboratoryDry (Laboratory (dry)); LaboratoryWet (Laboratory (wet)); LaundryRoom; Library; LivingRoom; LoadingReceivingRoom (Loading/receiving room); Lobby; LockerRoom; Lounge; MailRoom; MainEntrance; MeditationRoom; Morgue; MothersRoom (Mothers'' room); MultiPurposeRoom (Multi-purpose room); NeonatalNursingRoom; Office; OfficeLandscape; OfficeRoom; OperatingRoom; OutpatientServicesRoom; Pantry; PersonalHygiene (Personal hygiene room); PharmacyRoom; PhoneBooth; RadiologyRoom; Reception; RecordingRoom; RecreationalRoom; RestingRoom; RetailRoom; Room; Sauna; SecurityRoom; ServiceEntrance; ServiceShaft; Shelter; ShelterGasLock; ShelterRoom; ShowerRoom; SmallStudyRoom; SprinklerRoom; StaffRoom; Stairwell; Storage; TeamRoom; TelecommunicationRoom; Theater; TherapyRoom; Toilet; TreatmentRoom; TreatmentWaitingRoom; UtilitiesRoom; WasteManagementRoom; Workshop.'
      x-ngsi:
        type: Relationship
    location:
      type: object
      required:
      - type
      - coordinates
      properties:
        type:
          type: string
          enum:
          - Point
          - LineString
          - Polygon
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
        bbox:
          type: array
          items:
            type: number
          minItems: 4
      description: GeoJSON geometry of the item (RFC 7946). Corresponds to REC's 'geometry' (a GeoJSON Geometry; 'Polygon representing the spatial extent of this Space' / 'the position or extent of the asset'), carried in the NGSI-LD core 'location' attribute instead of a separate Geometry information object.
      x-ngsi:
        type: GeoProperty
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: 'Sub-spaces of this space (rec:Space): a Site has Buildings, a Building has Levels, a Level has Rooms, a Zone groups Rooms, etc.'
      x-ngsi:
        type: Relationship
    isPartOf:
      type: string
      format: uri
      description: The single space (rec:Space) this space is part of (SHACL maxCount 1).
      x-ngsi:
        type: Relationship
    isLocationOf:
      type: array
      items:
        type: string
        format: uri
      description: Things located in this space (e.g. Assets), as URIs. Inverse of Asset.locatedIn.
      x-ngsi:
        type: Relationship
    address:
      type: object
      properties:
        addressLine1:
          type: string
          description: Address line 1 (rec:addressLine1).
          x-ngsi:
            type: Property
        addressLine2:
          type: string
          description: Address line 2 (rec:addressLine2).
          x-ngsi:
            type: Property
        city:
          type: string
          description: City (rec:city).
          x-ngsi:
            type: Property
        postalCode:
          type: string
          description: Postal code (rec:postalCode).
          x-ngsi:
            type: Property
        region:
          type: string
          description: Region, state or province (rec:region).
          x-ngsi:
            type: Property
        country:
          type: string
          description: Country name, or an ISO 3166-1 alpha-2 code such as 'SE', 'US' (rec:country).
          x-ngsi:
            type: Property
      description: Physical postal address of the architecture (rec:address -> rec:PostalAddress). REC models the address as a separate information object; here it is inlined with REC's own field names.
      x-ngsi:
        type: Property
    area:
      type: object
      properties:
        grossArea:
          type: number
          minimum: 0
          description: Gross area (rec:grossArea).
          x-ngsi:
            type: Property
        netArea:
          type: number
          minimum: 0
          description: Net area (rec:netArea).
          x-ngsi:
            type: Property
        rentableArea:
          type: number
          minimum: 0
          description: Rentable area (rec:rentableArea).
          x-ngsi:
            type: Property
      description: Business-relevant area measurements (rec:area -> rec:ArchitectureArea), inlined. REC deliberately leaves the unit and measurement standard to the deployment ('as the exact requirements on these measurements will vary from case to case or jurisdiction to jurisdiction'); square metres (MTK) are recommended.
      x-ngsi:
        type: Property
    capacity:
      type: object
      properties:
        maxOccupancy:
          type: integer
          minimum: 0
          description: Maximum occupancy, e.g. per building code (rec:maxOccupancy).
          x-ngsi:
            type: Property
        seatingCapacity:
          type: integer
          minimum: 0
          description: Seating capacity (rec:seatingCapacity).
          x-ngsi:
            type: Property
      description: Business-relevant capacity measurements (rec:capacity -> rec:ArchitectureCapacity), inlined.
      x-ngsi:
        type: Property
    containsElement:
      type: array
      items:
        type: string
        format: uri
      description: BuildingElements contained in this space.
      x-ngsi:
        type: Relationship
    adjacentElement:
      type: array
      items:
        type: string
        format: uri
      description: BuildingElements adjacent to this space.
      x-ngsi:
        type: Relationship
    intersectingElement:
      type: array
      items:
        type: string
        format: uri
      description: BuildingElements intersecting this space.
      x-ngsi:
        type: Relationship
    hasPoint:
      type: array
      items:
        type: string
        format: uri
      description: Brick Points (sensors, setpoints, commands...) associated with this space -- see the brick-schema candidate's Point and sensor models.
      x-ngsi:
        type: Relationship
    isFedBy:
      type: array
      items:
        type: string
        format: uri
      description: Equipment or systems that feed this space (e.g. an HVAC unit supplying air).
      x-ngsi:
        type: Relationship
    architectedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents (Organization/Person) that designed this architecture.
      x-ngsi:
        type: Relationship
    constructedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that constructed this architecture.
      x-ngsi:
        type: Relationship
    operatedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that operate this architecture.
      x-ngsi:
        type: Relationship
    ownedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that own this architecture.
      x-ngsi:
        type: Relationship
    documentation:
      type: array
      items:
        type: string
        format: uri
      description: Documents describing this entity (rec:Document, e.g. manuals, drawings, contracts), as URIs.
      x-ngsi:
        type: Relationship
  type: object
  description: 'A room within a building (rec:Room, RealEstateCore 4.1; REC gives no definition of its own). Modelled generically: the specific room type -- 95 classes such as Office, ConferenceRoom, CookingRoom, Bedroom, Lobby, OperatingRoom -- is carried in recClass rather than as 95 separate entity types.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: RealEstateCore,REC,SmartBuildings,RealEstate
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Room/schema.json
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

#### Room NGSI-v2 key-values Example

Here is an example of a Room in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Room:kitchen",
  "type": "Room",
  "name": "Kitchen",
  "source": "Brick Schema example examples/iaq_sensor_deployment/iaq_sensor_deployment.ttl (Brick + RealEstateCore, BSD-3-Clause)",
  "dataProvider": "Brick Schema / RealEstateCore example data",
  "recClass": "https://w3id.org/rec#CookingRoom",
  "area": {
    "netArea": 14.0
  }
}
```

</details>

#### Room NGSI-v2 normalized Example

Here is an example of a Room in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Room:kitchen",
  "type": "Room",
  "name": {
    "type": "Text",
    "value": "Kitchen"
  },
  "source": {
    "type": "Text",
    "value": "Brick Schema example examples/iaq_sensor_deployment/iaq_sensor_deployment.ttl (Brick + RealEstateCore, BSD-3-Clause)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Brick Schema / RealEstateCore example data"
  },
  "recClass": {
    "type": "URL",
    "value": "https://w3id.org/rec#CookingRoom"
  },
  "area": {
    "type": "StructuredValue",
    "value": {
      "netArea": 14.0
    }
  }
}
```

</details>

#### Room NGSI-LD key-values Example

Here is an example of a Room in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Room:kitchen",
  "type": "Room",
  "name": "Kitchen",
  "source": "Brick Schema example examples/iaq_sensor_deployment/iaq_sensor_deployment.ttl (Brick + RealEstateCore, BSD-3-Clause)",
  "dataProvider": "Brick Schema / RealEstateCore example data",
  "recClass": "https://w3id.org/rec#CookingRoom",
  "area": {
    "netArea": 14.0
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Room/context.jsonld"
  ]
}
```

</details>

#### Room NGSI-LD normalized Example

Here is an example of a Room in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Room:kitchen",
  "type": "Room",
  "name": {
    "type": "Property",
    "value": "Kitchen"
  },
  "source": {
    "type": "Property",
    "value": "Brick Schema example examples/iaq_sensor_deployment/iaq_sensor_deployment.ttl (Brick + RealEstateCore, BSD-3-Clause)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Brick Schema / RealEstateCore example data"
  },
  "recClass": {
    "type": "Relationship",
    "object": "https://w3id.org/rec#CookingRoom"
  },
  "area": {
    "type": "Property",
    "value": {
      "netArea": 14.0
    }
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Room/context.jsonld"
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
