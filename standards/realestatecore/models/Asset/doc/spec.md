<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Asset
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/BSD-3-Clause.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Something which is placed inside of a building, but is not an integral part of that building's structure; e.g., furniture, equipment, systems, etc. (rec:Asset, RealEstateCore 4.1, definition verbatim). Modelled generically: the specific REC asset class (Desk, Chair, IAQSensorEquipment, NetworkRouter, Door, Window, ...) is carried in recClass. Brick equipment classes (brick:Equipment and its ~220 subclasses, which REC places under Asset) are covered by the brick-schema candidate's Equipment model instead.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Asset'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: Human-readable name (REC 'name' in DTDL, rdfs:label in the SHACL source). Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Not a REC term. Model: [https://schema.org/description](https://schema.org/description)
- `identifiers[object]`: Map of external identifiers for this entity, keyed by the namespace/system that issued them (REC 'identifiers', DTDL Map&lt;string,string&gt;).
- `customTags[object]`: Map of free-form boolean tags (REC 'customTags', DTDL Map&lt;string,boolean&gt;).
- `customProperties[object]`: Namespaced extension properties: a map from namespace to a map of property name to string value (REC 'customProperties', DTDL Map&lt;string,Map&lt;string,string&gt;&gt;).
- `recClass[uri]`: The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 61 non-deprecated classes in the rec:Asset hierarchy (this class and all its subclasses), all allowed here: AccessPanel; ArchitecturalAsset; Asset; AudioVisualEquipment; BarrierAsset; Bed; Bookcase; BulletinBoard; Cart; Chair; CoatRack; CoffeeTable; ComputerCart; ConferenceTable; Controller; DataNetworkEquipment; DaylightSensorEquipment (Daylight Sensor); Desk; DeskLamp; Door; EndTable; EthernetPort; EthernetSwitch; FilingCabinet; FloorLamp; FloorMat; FoldingChair; FoldingTable; Footrest; Furniture; Gateway; IAQSensorEquipment (Indoor Air Quality Sensor); ICTEquipment; ICTHardware; ITRack; Lamp; LeakDetectorEquipment (Leak Detector); MailroomCart; MobileDesk; NetworkRouter; NetworkSecurityEquipment; OccupancySensorEquipment (Occupancy Sensor); OfficeChair; Partition; PeopleCountSensorEquipment (People Count Sensor); PrinterCart; PrinterStand; ReceptionTable; Safe; SensorEquipment; Server; Sofa; Stand; StorageCabinet; TVStand; Table; ThermostatEquipment (Thermostat); VibrationSensorEquipment (Vibration Sensor); WasteBasket; Window; WirelessAccessPoint. Excluded because REC 4.1 release notes deprecate them: BACnetController, ModbusController.
- `location[object]`: GeoJSON geometry of the item (RFC 7946). Corresponds to REC's 'geometry' (a GeoJSON Geometry; 'Polygon representing the spatial extent of this Space' / 'the position or extent of the asset'), carried in the NGSI-LD core 'location' attribute instead of a separate Geometry information object.
  - `type[string]`
  - `coordinates[array]`
  - `bbox[array]`
- `locatedIn[array]`: Spaces (Site, Building, Level, Room, Zone) in which this asset is located (rec:locatedIn; optional since REC 4.1).
- `mountedOn[uri]`: The BuildingElement this asset is mounted on, e.g. a camera on a wall (SHACL maxCount 1).
- `hasPart[array]`: Assets that are parts of this asset.
- `isPartOf[array]`: Assets this asset is part of.
- `hasPoint[array]`: Brick Points exposed by this asset -- see the brick-schema candidate's Point and sensor models.
- `modelNumber[string]`: Manufacturer model number (rec:modelNumber).
- `serialNumber[string]`: Serial number (rec:serialNumber).
- `assetTag[string]`: Organisation-internal asset tag (rec:assetTag).
- `IPAddress[string]`: IP address (rec:IPAddress; name kept verbatim, including its upper-case initial).
- `MACAddress[string]`: MAC address (rec:MACAddress; name kept verbatim).
- `colour[string]`: Colour of the asset, for visual identification (rec:colour, new in REC 4.1).
- `weight[number]`: Weight of the asset (rec:weight). SHACL types it xsd:decimal, the 4.1 DTDL as string; a number is used here
- `initialCost[string]`: Initial cost of the asset, as free text including currency, e.g. '1200 EUR' (rec:initialCost, a string in REC).
- `installationDate[date]`: Installation date (rec:installationDate). Model: [https://schema.org/Date](https://schema.org/Date)
- `commissioningDate[date]`: Commissioning date (rec:commissioningDate). Model: [https://schema.org/Date](https://schema.org/Date)
- `turnoverDate[date]`: Turnover (hand-over) date (rec:turnoverDate). Model: [https://schema.org/Date](https://schema.org/Date)
- `maintenanceInterval[string]`: Maintenance interval as an ISO 8601 duration, e.g. 'P6M' (rec:maintenanceInterval, xsd:duration).
- `heightRUs[integer]`: Height in rack units; applies to ICTEquipment subclasses (rec:heightRUs).
- `numberOfPorts[integer]`: Number of ports; applies to ICTEquipment subclasses (rec:numberOfPorts).
- `standard[string]`: Standard the equipment adheres to, e.g. 'IEEE 802.11'; applies to ICTEquipment subclasses (rec:standard).
- `manufacturedBy[array]`: Agents that manufactured this asset.
- `installedBy[array]`: Agents that installed this asset.
- `commissionedBy[array]`: Agents that commissioned this asset.
- `servicedBy[array]`: Agents that service this asset.
- `warranty[array]`: Warranty events (rec:Warranty, new in REC 4.1) covering this asset. Warranty is not modelled as a separate entity in this candidate.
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
Asset:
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
      - Asset
      description: NGSI-LD Entity type. It must be equal to 'Asset'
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
      - https://w3id.org/rec#AccessPanel
      - https://w3id.org/rec#ArchitecturalAsset
      - https://w3id.org/rec#Asset
      - https://w3id.org/rec#AudioVisualEquipment
      - https://w3id.org/rec#BarrierAsset
      - https://w3id.org/rec#Bed
      - https://w3id.org/rec#Bookcase
      - https://w3id.org/rec#BulletinBoard
      - https://w3id.org/rec#Cart
      - https://w3id.org/rec#Chair
      - https://w3id.org/rec#CoatRack
      - https://w3id.org/rec#CoffeeTable
      - https://w3id.org/rec#ComputerCart
      - https://w3id.org/rec#ConferenceTable
      - https://w3id.org/rec#Controller
      - https://w3id.org/rec#DataNetworkEquipment
      - https://w3id.org/rec#DaylightSensorEquipment
      - https://w3id.org/rec#Desk
      - https://w3id.org/rec#DeskLamp
      - https://w3id.org/rec#Door
      - https://w3id.org/rec#EndTable
      - https://w3id.org/rec#EthernetPort
      - https://w3id.org/rec#EthernetSwitch
      - https://w3id.org/rec#FilingCabinet
      - https://w3id.org/rec#FloorLamp
      - https://w3id.org/rec#FloorMat
      - https://w3id.org/rec#FoldingChair
      - https://w3id.org/rec#FoldingTable
      - https://w3id.org/rec#Footrest
      - https://w3id.org/rec#Furniture
      - https://w3id.org/rec#Gateway
      - https://w3id.org/rec#IAQSensorEquipment
      - https://w3id.org/rec#ICTEquipment
      - https://w3id.org/rec#ICTHardware
      - https://w3id.org/rec#ITRack
      - https://w3id.org/rec#Lamp
      - https://w3id.org/rec#LeakDetectorEquipment
      - https://w3id.org/rec#MailroomCart
      - https://w3id.org/rec#MobileDesk
      - https://w3id.org/rec#NetworkRouter
      - https://w3id.org/rec#NetworkSecurityEquipment
      - https://w3id.org/rec#OccupancySensorEquipment
      - https://w3id.org/rec#OfficeChair
      - https://w3id.org/rec#Partition
      - https://w3id.org/rec#PeopleCountSensorEquipment
      - https://w3id.org/rec#PrinterCart
      - https://w3id.org/rec#PrinterStand
      - https://w3id.org/rec#ReceptionTable
      - https://w3id.org/rec#Safe
      - https://w3id.org/rec#SensorEquipment
      - https://w3id.org/rec#Server
      - https://w3id.org/rec#Sofa
      - https://w3id.org/rec#Stand
      - https://w3id.org/rec#StorageCabinet
      - https://w3id.org/rec#TVStand
      - https://w3id.org/rec#Table
      - https://w3id.org/rec#ThermostatEquipment
      - https://w3id.org/rec#VibrationSensorEquipment
      - https://w3id.org/rec#WasteBasket
      - https://w3id.org/rec#Window
      - https://w3id.org/rec#WirelessAccessPoint
      description: 'The specific RealEstateCore class of this entity (rdf:type), as the class IRI. REC 4.1 declares 61 non-deprecated classes in the rec:Asset hierarchy (this class and all its subclasses), all allowed here: AccessPanel; ArchitecturalAsset; Asset; AudioVisualEquipment; BarrierAsset; Bed; Bookcase; BulletinBoard; Cart; Chair; CoatRack; CoffeeTable; ComputerCart; ConferenceTable; Controller; DataNetworkEquipment; DaylightSensorEquipment (Daylight Sensor); Desk; DeskLamp; Door; EndTable; EthernetPort; EthernetSwitch; FilingCabinet; FloorLamp; FloorMat; FoldingChair; FoldingTable; Footrest; Furniture; Gateway; IAQSensorEquipment (Indoor Air Quality Sensor); ICTEquipment; ICTHardware; ITRack; Lamp; LeakDetectorEquipment (Leak Detector); MailroomCart; MobileDesk; NetworkRouter; NetworkSecurityEquipment; OccupancySensorEquipment (Occupancy Sensor); OfficeChair; Partition; PeopleCountSensorEquipment (People Count Sensor); PrinterCart; PrinterStand; ReceptionTable; Safe; SensorEquipment; Server; Sofa; Stand; StorageCabinet; TVStand; Table; ThermostatEquipment (Thermostat); VibrationSensorEquipment (Vibration Sensor); WasteBasket; Window; WirelessAccessPoint. Excluded because REC 4.1 release notes deprecate them: BACnetController, ModbusController.'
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
    locatedIn:
      type: array
      items:
        type: string
        format: uri
      description: Spaces (Site, Building, Level, Room, Zone) in which this asset is located (rec:locatedIn; optional since REC 4.1).
      x-ngsi:
        type: Relationship
    mountedOn:
      type: string
      format: uri
      description: The BuildingElement this asset is mounted on, e.g. a camera on a wall (SHACL maxCount 1).
      x-ngsi:
        type: Relationship
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: Assets that are parts of this asset.
      x-ngsi:
        type: Relationship
    isPartOf:
      type: array
      items:
        type: string
        format: uri
      description: Assets this asset is part of.
      x-ngsi:
        type: Relationship
    hasPoint:
      type: array
      items:
        type: string
        format: uri
      description: Brick Points exposed by this asset -- see the brick-schema candidate's Point and sensor models.
      x-ngsi:
        type: Relationship
    modelNumber:
      type: string
      description: Manufacturer model number (rec:modelNumber).
      x-ngsi:
        type: Property
    serialNumber:
      type: string
      description: Serial number (rec:serialNumber).
      x-ngsi:
        type: Property
    assetTag:
      type: string
      description: Organisation-internal asset tag (rec:assetTag).
      x-ngsi:
        type: Property
    IPAddress:
      type: string
      description: IP address (rec:IPAddress; name kept verbatim, including its upper-case initial).
      x-ngsi:
        type: Property
    MACAddress:
      type: string
      description: MAC address (rec:MACAddress; name kept verbatim).
      x-ngsi:
        type: Property
    colour:
      type: string
      description: Colour of the asset, for visual identification (rec:colour, new in REC 4.1).
      x-ngsi:
        type: Property
    weight:
      type: number
      minimum: 0
      description: Weight of the asset (rec:weight). SHACL types it xsd:decimal, the 4.1 DTDL as string; a number is used here
      x-ngsi:
        type: Property
        units: KGM recommended -- REC states none.
    initialCost:
      type: string
      description: Initial cost of the asset, as free text including currency, e.g. '1200 EUR' (rec:initialCost, a string in REC).
      x-ngsi:
        type: Property
    installationDate:
      type: string
      format: date
      description: Installation date (rec:installationDate).
      x-ngsi:
        type: Property
        model: https://schema.org/Date
    commissioningDate:
      type: string
      format: date
      description: Commissioning date (rec:commissioningDate).
      x-ngsi:
        type: Property
        model: https://schema.org/Date
    turnoverDate:
      type: string
      format: date
      description: Turnover (hand-over) date (rec:turnoverDate).
      x-ngsi:
        type: Property
        model: https://schema.org/Date
    maintenanceInterval:
      type: string
      description: Maintenance interval as an ISO 8601 duration, e.g. 'P6M' (rec:maintenanceInterval, xsd:duration).
      x-ngsi:
        type: Property
    heightRUs:
      type: integer
      minimum: 0
      description: Height in rack units; applies to ICTEquipment subclasses (rec:heightRUs).
      x-ngsi:
        type: Property
    numberOfPorts:
      type: integer
      minimum: 0
      description: Number of ports; applies to ICTEquipment subclasses (rec:numberOfPorts).
      x-ngsi:
        type: Property
    standard:
      type: string
      description: Standard the equipment adheres to, e.g. 'IEEE 802.11'; applies to ICTEquipment subclasses (rec:standard).
      x-ngsi:
        type: Property
    manufacturedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that manufactured this asset.
      x-ngsi:
        type: Relationship
    installedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that installed this asset.
      x-ngsi:
        type: Relationship
    commissionedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that commissioned this asset.
      x-ngsi:
        type: Relationship
    servicedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agents that service this asset.
      x-ngsi:
        type: Relationship
    warranty:
      type: array
      items:
        type: string
        format: uri
      description: Warranty events (rec:Warranty, new in REC 4.1) covering this asset. Warranty is not modelled as a separate entity in this candidate.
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
  description: 'Something which is placed inside of a building, but is not an integral part of that building''s structure; e.g., furniture, equipment, systems, etc. (rec:Asset, RealEstateCore 4.1, definition verbatim). Modelled generically: the specific REC asset class (Desk, Chair, IAQSensorEquipment, NetworkRouter, Door, Window, ...) is carried in recClass. Brick equipment classes (brick:Equipment and its ~220 subclasses, which REC places under Asset) are covered by the brick-schema candidate''s Equipment model instead.'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: RealEstateCore,REC,SmartBuildings,Asset
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Asset/schema.json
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

#### Asset NGSI-v2 key-values Example

Here is an example of a Asset in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Asset:kitchen_stove_iaq_device",
  "type": "Asset",
  "name": "Kitchen IAQ sensor equipment near stove",
  "source": "Brick Schema example examples/iaq_sensor_deployment/iaq_sensor_deployment.ttl (Brick + RealEstateCore, BSD-3-Clause)",
  "dataProvider": "Brick Schema / RealEstateCore example data",
  "recClass": "https://w3id.org/rec#IAQSensorEquipment",
  "locatedIn": ["urn:ngsi-ld:Room:kitchen"],
  "modelNumber": "AS-9000",
  "serialNumber": "AS9000-0001",
  "IPAddress": "192.168.1.101",
  "MACAddress": "A4:CF:12:00:00:01",
  "hasPoint": [
    "urn:ngsi-ld:CO2_Level_Sensor:kitchen_stove_co2",
    "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
    "urn:ngsi-ld:PM10_Sensor:kitchen_stove_pm10",
    "urn:ngsi-ld:Point:kitchen_stove_tvoc",
    "urn:ngsi-ld:Point:kitchen_stove_no2",
    "urn:ngsi-ld:Point:kitchen_stove_co",
    "urn:ngsi-ld:Point:kitchen_stove_formaldehyde",
    "urn:ngsi-ld:Point:kitchen_stove_ozone",
    "urn:ngsi-ld:Point:kitchen_stove_temperature",
    "urn:ngsi-ld:Relative_Humidity_Sensor:kitchen_stove_relative_humidity",
    "urn:ngsi-ld:Point:kitchen_stove_illuminance",
    "urn:ngsi-ld:Occupancy_Sensor:kitchen_occupancy"
  ]
}
```

</details>

#### Asset NGSI-v2 normalized Example

Here is an example of a Asset in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Asset:kitchen_stove_iaq_device",
  "type": "Asset",
  "name": {
    "type": "Text",
    "value": "Kitchen IAQ sensor equipment near stove"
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
    "value": "https://w3id.org/rec#IAQSensorEquipment"
  },
  "locatedIn": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Room:kitchen"
    ]
  },
  "modelNumber": {
    "type": "Text",
    "value": "AS-9000"
  },
  "serialNumber": {
    "type": "Text",
    "value": "AS9000-0001"
  },
  "IPAddress": {
    "type": "Text",
    "value": "192.168.1.101"
  },
  "MACAddress": {
    "type": "Text",
    "value": "A4:CF:12:00:00:01"
  },
  "hasPoint": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CO2_Level_Sensor:kitchen_stove_co2",
      "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
      "urn:ngsi-ld:PM10_Sensor:kitchen_stove_pm10",
      "urn:ngsi-ld:Point:kitchen_stove_tvoc",
      "urn:ngsi-ld:Point:kitchen_stove_no2",
      "urn:ngsi-ld:Point:kitchen_stove_co",
      "urn:ngsi-ld:Point:kitchen_stove_formaldehyde",
      "urn:ngsi-ld:Point:kitchen_stove_ozone",
      "urn:ngsi-ld:Point:kitchen_stove_temperature",
      "urn:ngsi-ld:Relative_Humidity_Sensor:kitchen_stove_relative_humidity",
      "urn:ngsi-ld:Point:kitchen_stove_illuminance",
      "urn:ngsi-ld:Occupancy_Sensor:kitchen_occupancy"
    ]
  }
}
```

</details>

#### Asset NGSI-LD key-values Example

Here is an example of a Asset in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Asset:kitchen_stove_iaq_device",
  "type": "Asset",
  "name": "Kitchen IAQ sensor equipment near stove",
  "source": "Brick Schema example examples/iaq_sensor_deployment/iaq_sensor_deployment.ttl (Brick + RealEstateCore, BSD-3-Clause)",
  "dataProvider": "Brick Schema / RealEstateCore example data",
  "recClass": "https://w3id.org/rec#IAQSensorEquipment",
  "locatedIn": [
    "urn:ngsi-ld:Room:kitchen"
  ],
  "modelNumber": "AS-9000",
  "serialNumber": "AS9000-0001",
  "IPAddress": "192.168.1.101",
  "MACAddress": "A4:CF:12:00:00:01",
  "hasPoint": [
    "urn:ngsi-ld:CO2_Level_Sensor:kitchen_stove_co2",
    "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
    "urn:ngsi-ld:PM10_Sensor:kitchen_stove_pm10",
    "urn:ngsi-ld:Point:kitchen_stove_tvoc",
    "urn:ngsi-ld:Point:kitchen_stove_no2",
    "urn:ngsi-ld:Point:kitchen_stove_co",
    "urn:ngsi-ld:Point:kitchen_stove_formaldehyde",
    "urn:ngsi-ld:Point:kitchen_stove_ozone",
    "urn:ngsi-ld:Point:kitchen_stove_temperature",
    "urn:ngsi-ld:Relative_Humidity_Sensor:kitchen_stove_relative_humidity",
    "urn:ngsi-ld:Point:kitchen_stove_illuminance",
    "urn:ngsi-ld:Occupancy_Sensor:kitchen_occupancy"
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Asset/context.jsonld"
  ]
}
```

</details>

#### Asset NGSI-LD normalized Example

Here is an example of a Asset in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Asset:kitchen_stove_iaq_device",
  "type": "Asset",
  "name": {
    "type": "Property",
    "value": "Kitchen IAQ sensor equipment near stove"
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
    "object": "https://w3id.org/rec#IAQSensorEquipment"
  },
  "locatedIn": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Room:kitchen"
    ]
  },
  "modelNumber": {
    "type": "Property",
    "value": "AS-9000"
  },
  "serialNumber": {
    "type": "Property",
    "value": "AS9000-0001"
  },
  "IPAddress": {
    "type": "Property",
    "value": "192.168.1.101"
  },
  "MACAddress": {
    "type": "Property",
    "value": "A4:CF:12:00:00:01"
  },
  "hasPoint": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CO2_Level_Sensor:kitchen_stove_co2",
      "urn:ngsi-ld:PM2.5_Sensor:kitchen_stove_pm2_5",
      "urn:ngsi-ld:PM10_Sensor:kitchen_stove_pm10",
      "urn:ngsi-ld:Point:kitchen_stove_tvoc",
      "urn:ngsi-ld:Point:kitchen_stove_no2",
      "urn:ngsi-ld:Point:kitchen_stove_co",
      "urn:ngsi-ld:Point:kitchen_stove_formaldehyde",
      "urn:ngsi-ld:Point:kitchen_stove_ozone",
      "urn:ngsi-ld:Point:kitchen_stove_temperature",
      "urn:ngsi-ld:Relative_Humidity_Sensor:kitchen_stove_relative_humidity",
      "urn:ngsi-ld:Point:kitchen_stove_illuminance",
      "urn:ngsi-ld:Occupancy_Sensor:kitchen_occupancy"
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/realestatecore/models/Asset/context.jsonld"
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
