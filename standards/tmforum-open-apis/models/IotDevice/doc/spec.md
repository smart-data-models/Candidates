<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: IotDevice
=================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **#TODO (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition IotDevice; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:IotDevice:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'IotDevice'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IotDevice:&lt;tmfId&gt;. Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/id](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/id)
- `href[string]`: The URI for the object itself. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/href](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/href)
- `alternateName[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/alternateName.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/alternateName.)
- `areaServed[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/areaServed.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/areaServed.)
- `batteryLevel[float]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/batteryLevel.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/batteryLevel.)
- `tmfDataProvider[string]`: Renamed from TMF 'dataProvider' (clash with the Smart Data Models common attribute 'dataProvider'). Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dataProvider](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dataProvider)
- `tmfDateCreated[date-time]`: Renamed from TMF 'dateCreated' (clash with the Smart Data Models common attribute 'dateCreated'). Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateCreated](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateCreated)
- `dateFirstUsed[date-time]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateFirstUsed.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateFirstUsed.)
- `dateInstalled[date-time]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateInstalled.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateInstalled.)
- `dateLastCalibration[date-time]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateLastCalibration.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateLastCalibration.)
- `dateLastValueReported[date-time]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateLastValueReported.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateLastValueReported.)
- `dateManufactured[date-time]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateManufactured.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateManufactured.)
- `tmfDateModified[date-time]`: Renamed from TMF 'dateModified' (clash with the Smart Data Models common attribute 'dateModified'). Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateModified](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateModified)
- `description[string]`: free-text description of the resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/description](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/description)
- `deviceState[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/deviceState.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/deviceState.)
- `deviceType[string]`: NGSI Entity type. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/deviceType](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/deviceType)
- `endDate[date-time]`: A date time( DateTime). The date till the resource is effective. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/endDate](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/endDate)
- `firmwareVersion[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/firmwareVersion.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/firmwareVersion.)
- `hardwareVersion[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/hardwareVersion.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/hardwareVersion.)
- `lifecycleState[string]`: The life cycle state of the resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/lifecycleState](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/lifecycleState)
- `manufactureDate[date-time]`: This is a string attribute that defines the date of manufacture of this item in the fixed format dd/mm/yyyy. This is an optional attribute. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/manufactureDate](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/manufactureDate)
- `mnc[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/mnc.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/mnc.)
- `name[string]`: A string used to give a name to the resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/name](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/name)
- `osVersion[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/osVersion.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/osVersion.)
- `powerState[string]`: This defines the current power status of the hardware item. Values include: 0: Unknown 1: Not Applicable 2: No Power Applied 3: Full Power Applied 4: Power Save - Normal 5: Power Save - Degraded 6: Power Save - Standby 7: Power Save - Critical 8: Power Save - Low Power Mode 9: Power Save - Unknown 10: Power Cycle 11: Power Warning 12: Power Off. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/powerState](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/powerState)
- `provider[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/provider.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/provider.)
- `serialNumber[string]`: This is a string that represents a manufacturer-allocated number used to identify different instances of the same hardware item. The ModelNumber and PartNumber attributes are used to identify different types of hardware items. This is a REQUIRED attribute. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/serialNumber](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/serialNumber)
- `softwareVersion[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/softwareVersion.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/softwareVersion.)
- `tmfSource[string]`: Renamed from TMF 'source' (clash with the Smart Data Models common attribute 'source'). Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/source](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/source)
- `startDate[date-time]`: A date time( DateTime). The date from which the resource is effective. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/startDate](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/startDate)
- `tmfValue[string]`: Renamed from TMF 'value' (NGSI-LD reserved term). Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/value](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/value)
- `version[string]`: A field that identifies the specific version of an instance of a resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/version](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/version)
- `versionNumber[string]`: This is a string that identifies the version of this object. This is an optional attribute. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/versionNumber](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/versionNumber)
- `address[object]`: Structured textual way of describing how to find a Property in an urban area (country properties are often defined differently). Note : Address corresponds to SID UrbanPropertyAddress. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/address](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/address)
  - `city[string]`: City that the address is in
  - `country[string]`: Country that the address is in
  - `locality[string]`: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]
  - `postcode[string]`: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
  - `stateOrProvince[string]`: the State or Province that the address is in
  - `streetName[string]`: Name of the street or other street type
  - `streetNr[string]`: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses
  - `streetNrLast[string]`: Last number in a range of street numbers allocated to a property
  - `streetNrLastSuffix[string]`: Last street number suffix for a ranged address
  - `streetNrSuffix[string]`: the first street number suffix
  - `streetSuffix[string]`: A modifier denoting a relative direction
  - `streetType[string]`: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf
  - `subAddress[object]`: Within a property in an urban area, may refer to a building, building cluster, or a floor of a multistory building
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `category[array]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/category.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/category.)
- `characteristic[array]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/characteristic.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/characteristic.)
- `configuration[object]`: #TODO. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/configuration](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/configuration)
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `dataAccessEndPoint[array]`: This is the endpoint exposed by the IoT Device to authorized users. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dataAccessEndPoint](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dataAccessEndPoint)
- `tmfLocation[object]`: Renamed from TMF 'location' (NGSI-LD reserved term). A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/location](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/location)
  - `id[string]`: Unique identifier of the geographic location
  - `href[string]`: An URI used to access to the geographic location resource
  - `@type[string]`: The name of the GeoJSON structure used in the geometry attribute
  - `bbox[array]`: A bounding box array that contains the geometry. The axes order follows the axes order of the geometry
- `macAddress[array]`: #TODO. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/macAddress](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/macAddress)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/note](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/note)
- `partyRole[array]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is an array of PartyRoleRef objects; here the NGSI-LD ids of the referenced PartyRole entities (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/partyRole](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/partyRole)
- `place[object]`: Place reference. Place defines the places where the products are sold or delivered. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/place](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/relatedParty](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/relatedParty)
- `resourceRelationship[array]`: Describes links between resources. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/resourceRelationship](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/resourceRelationship)
- `rule[array]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/rule.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/rule.)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@baseType](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@schemaLocation](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'IotDevice' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@type](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@type)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `category`
- `id`
- `tmfId`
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
IotDevice:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:IotDevice:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - IotDevice
      description: NGSI-LD Entity type. It must be equal to 'IotDevice'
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
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IotDevice:<tmfId>. Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/id
    href:
      type: string
      description: The URI for the object itself.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/href
    alternateName:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/alternateName.
    areaServed:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/areaServed.
    batteryLevel:
      type: number
      format: float
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/batteryLevel.
    tmfDataProvider:
      type: string
      description: Renamed from TMF 'dataProvider' (clash with the Smart Data Models common attribute 'dataProvider').
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dataProvider
    tmfDateCreated:
      type: string
      format: date-time
      description: Renamed from TMF 'dateCreated' (clash with the Smart Data Models common attribute 'dateCreated').
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateCreated
    dateFirstUsed:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateFirstUsed.
    dateInstalled:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateInstalled.
    dateLastCalibration:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateLastCalibration.
    dateLastValueReported:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateLastValueReported.
    dateManufactured:
      type: string
      format: date-time
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateManufactured.
    tmfDateModified:
      type: string
      format: date-time
      description: Renamed from TMF 'dateModified' (clash with the Smart Data Models common attribute 'dateModified').
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dateModified
    description:
      type: string
      description: free-text description of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/description
    deviceState:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/deviceState.
    deviceType:
      type: string
      description: NGSI Entity type
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/deviceType
    endDate:
      type: string
      format: date-time
      description: A date time( DateTime). The date till the resource is effective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/endDate
    firmwareVersion:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/firmwareVersion.
    hardwareVersion:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/hardwareVersion.
    lifecycleState:
      type: string
      description: The life cycle state of the resource.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/lifecycleState
    manufactureDate:
      type: string
      format: date-time
      description: This is a string attribute that defines the date of manufacture of this item in the fixed format dd/mm/yyyy. This is an optional attribute.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/manufactureDate
    mnc:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/mnc.
    name:
      type: string
      description: A string used to give a name to the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/name
    osVersion:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/osVersion.
    powerState:
      type: string
      description: 'This defines the current power status of the hardware item. Values include: 0: Unknown 1: Not Applicable 2: No Power Applied 3: Full Power Applied 4: Power Save - Normal 5: Power Save - Degraded 6: Power Save - Standby 7: Power Save - Critical 8: Power Save - Low Power Mode 9: Power Save - Unknown 10: Power Cycle 11: Power Warning 12: Power Off'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/powerState
    provider:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/provider.
    serialNumber:
      type: string
      description: This is a string that represents a manufacturer-allocated number used to identify different instances of the same hardware item. The ModelNumber and PartNumber attributes are used to identify different types of hardware items. This is a REQUIRED attribute.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/serialNumber
    softwareVersion:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/softwareVersion.
    tmfSource:
      type: string
      description: Renamed from TMF 'source' (clash with the Smart Data Models common attribute 'source').
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/source
    startDate:
      type: string
      format: date-time
      description: A date time( DateTime). The date from which the resource is effective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/startDate
    tmfValue:
      type: string
      description: Renamed from TMF 'value' (NGSI-LD reserved term).
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/value
    version:
      type: string
      description: A field that identifies the specific version of an instance of a resource.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/version
    versionNumber:
      type: string
      description: This is a string that identifies the version of this object. This is an optional attribute.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/versionNumber
    address:
      type: object
      description: 'Structured textual way of describing how to find a Property in an urban area (country properties are often defined differently). Note : Address corresponds to SID UrbanPropertyAddress'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/address
      properties:
        city:
          type: string
          description: City that the address is in
        country:
          type: string
          description: Country that the address is in
        locality:
          type: string
          description: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb a bounded locality within a city, town or shire principally of urban character  [ANZLICSTREET]
        postcode:
          type: string
          description: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
        stateOrProvince:
          type: string
          description: the State or Province that the address is in
        streetName:
          type: string
          description: Name of the street or other street type
        streetNr:
          type: string
          description: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses
        streetNrLast:
          type: string
          description: Last number in a range of street numbers allocated to a property
        streetNrLastSuffix:
          type: string
          description: Last street number suffix for a ranged address
        streetNrSuffix:
          type: string
          description: the first street number suffix
        streetSuffix:
          type: string
          description: A modifier denoting a relative direction
        streetType:
          type: string
          description: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf
        subAddress:
          type: object
          description: Within a property in an urban area, may refer to a building, building cluster, or a floor of a multistory building
          properties:
            id:
              type: string
              description: Unique ID for this SubAddress
            href:
              type: string
            buildingName:
              type: string
              description: Allows for buildings that have well-known names
            levelNumber:
              type: string
              description: Used where a level type may be repeated e.g. BASEMENT 1, BASEMENT 2
            levelType:
              type: string
              description: Describes level types within a building
            name:
              type: string
              description: Name of the subAddress to identify it with a meaningful identification
            privateStreetName:
              type: string
              description: Private streets internal to a property (e.g. a university) may have internal names that are not recorded by the land title office.
            privateStreetNumber:
              type: string
              description: Private streets numbers internal to a private street
            subAddressType:
              type: string
              description: 'The type of subaddress : it can be a subunit or a private street'
            subUnitNumber:
              type: string
              description: The discriminator of the subunit, often just a simple number e.g. FLAT 5, may also be a range
            subUnitType:
              type: string
              description: The type of subunit, such as BERTH, FLAT, PIER, SUITE, SHOP, TOWER, UNIT, WHARF
            '@baseType':
              type: string
              description: When sub-classing, this defines the super-class
            '@schemaLocation':
              type: string
              format: uri
              description: A URI to a JSON-Schema file that defines additional attributes and relationships
            '@type':
              type: string
              description: When sub-classing, this defines the sub-class entity name
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
    category:
      type: array
      items:
        type: object
        properties:
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      minItems: 1
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/category.
    characteristic:
      type: array
      items:
        type: object
        properties:
          name:
            type: string
            description: name of the characteristic
          value:
            type: string
            description: value of the characteristic
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/characteristic.
    configuration:
      type: object
      description: '#TODO'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/configuration
      properties:
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
    dataAccessEndPoint:
      type: array
      items:
        type: object
        description: This is the endpoint exposed by the IoT Device to authorized users.
        properties:
          id:
            type: string
            description: Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type
          href:
            type: string
            description: The URI for the object itself.
          apiType:
            type: string
          category:
            type: string
            description: 'Category of the concrete resource, such as: Gold, Silver for MSISDN concrete resource'
          description:
            type: string
            description: Free-text description of the resource
          endDate:
            type: string
            format: date-time
            description: The date till the resource is effective
          lifecycleState:
            type: string
            description: The life cycle state of the resource
          name:
            type: string
            description: A string used to give a name to the resource
          startDate:
            type: string
            format: date-time
            description: A date time( DateTime). The date from which the resource is effective
          uri:
            type: string
            description: URI for using the data access API
          value:
            type: string
            description: 'The value of the logical resource, such as: 0044746712345 for an MSISDN'
          version:
            type: string
            description: A field that identifies the specific version of an instance of a resource
          characteristic:
            type: array
            items:
              type: object
              properties:
                name:
                  type: string
                  description: name of the characteristic
                value:
                  type: string
                  description: value of the characteristic
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          note:
            type: array
            items:
              type: object
              description: Extra information about a given entity
              properties:
                id:
                  type: string
                  description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
                author:
                  type: string
                  description: Author of the note
                date:
                  type: string
                  format: date-time
                  description: Date of the note
                text:
                  type: string
                  description: Text of the note
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          partyRole:
            type: array
            items:
              type: object
              description: Party role reference. A party role represents the part played by a party in a given context.
              properties:
                id:
                  type: string
                  description: Unique identifier of the product
                href:
                  type: string
                  description: Reference of the product
                name:
                  type: string
                  description: The name of the referred party role.
                partyId:
                  type: string
                  description: The identifier of the engaged party that is linked to the PartyRole object.
                partyName:
                  type: string
                  description: The name of the engaged party that is linked to the PartyRole object.
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
              required:
              - id
          place:
            type: object
            description: Place reference. Place defines the places where the products are sold or delivered.
            properties:
              id:
                type: string
                description: Unique identifier of the place
              href:
                type: string
                description: Unique reference of the place
              name:
                type: string
                description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
          relatedParty:
            type: array
            items:
              type: object
              description: Related Entity reference. A related party defines party or party role linked to a specific entity.
              required:
              - '@referredType'
              - id
              properties:
                id:
                  type: string
                  description: Unique identifier of a related entity.
                href:
                  type: string
                  description: Reference of the related entity.
                name:
                  type: string
                  description: Name of the related entity.
                role:
                  type: string
                  description: Role played by the related party
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
                '@referredType':
                  type: string
                  description: The actual type of the target instance when needed for disambiguation.
          resourceRelationship:
            type: array
            items:
              type: object
              description: Describes links between resources
              properties:
                relationshipType:
                  type: string
                  description: Semantic of the relationship
                resource:
                  type: object
                  properties:
                    id:
                      type: string
                      description: Unique identifier of a related entity.
                    href:
                      type: string
                      description: Reference of the related entity.
                    name:
                      type: string
                      description: Name of the resource
                    value:
                      type: string
                      description: 'The resource value that can be used to identify a resource with a public key (e.g.: a tel nr, an msisdn)'
                    '@baseType':
                      type: string
                      description: When sub-classing, this defines the super-class
                    '@schemaLocation':
                      type: string
                      format: uri
                      description: A URI to a JSON-Schema file that defines additional attributes and relationships
                    '@type':
                      type: string
                      description: When sub-classing, this defines the sub-class entity name
                    '@referredType':
                      type: string
                      description: The actual type of the target instance when needed for disambiguation.
                  required:
                  - id
                  description: A reference to the resource
                '@baseType':
                  type: string
                  description: When sub-classing, this defines the super-class
                '@schemaLocation':
                  type: string
                  format: uri
                  description: A URI to a JSON-Schema file that defines additional attributes and relationships
                '@type':
                  type: string
                  description: When sub-classing, this defines the sub-class entity name
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: This is the endpoint exposed by the IoT Device to authorized users.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/dataAccessEndPoint
    tmfLocation:
      type: object
      description: Renamed from TMF 'location' (NGSI-LD reserved term). A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/location
      properties:
        id:
          type: string
          description: Unique identifier of the geographic location
        href:
          type: string
          description: An URI used to access to the geographic location resource
        '@type':
          type: string
          enum:
          - GeoJsonPoint
          - GeoJsonMultiPoint
          - GeoJsonLineString
          - GeoJsonMultiLineString
          - GeoJsonPolygon
          description: The name of the GeoJSON structure used in the geometry attribute
        bbox:
          type: array
          description: A bounding box array that contains the geometry. The axes order follows the axes order of the geometry
          items:
            type: number
      allOf:
      - id:
          type: string
          description: Unique identifier of the place
        href:
          type: string
          description: Unique reference of the place
        name:
          type: string
          description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
      required:
      - '@type'
    macAddress:
      type: array
      items:
        type: object
        description: '#TODO'
        properties:
          MacAddressType:
            type: string
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: '#TODO'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/macAddress
    note:
      type: array
      items:
        type: object
        description: Extra information about a given entity
        properties:
          id:
            type: string
            description: Identifier of the note within its containing entity (may or may not be globally unique, depending on provider implementation)
          author:
            type: string
            description: Author of the note
          date:
            type: string
            format: date-time
            description: Date of the note
          text:
            type: string
            description: Text of the note
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Extra information about a given entity
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/note
    partyRole:
      type: array
      items:
        type: string
        format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is an array of PartyRoleRef objects; here the NGSI-LD ids of the referenced PartyRole entities (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/partyRole
    place:
      type: object
      description: Place reference. Place defines the places where the products are sold or delivered.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/place
      properties:
        id:
          type: string
          description: Unique identifier of the place
        href:
          type: string
          description: Unique reference of the place
        name:
          type: string
          description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          format: uri
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
        '@type':
          type: string
          description: When sub-classing, this defines the sub-class entity name
    relatedParty:
      type: array
      items:
        type: object
        description: Related Entity reference. A related party defines party or party role linked to a specific entity.
        required:
        - '@referredType'
        - id
        properties:
          id:
            type: string
            description: Unique identifier of a related entity.
          href:
            type: string
            description: Reference of the related entity.
          name:
            type: string
            description: Name of the related entity.
          role:
            type: string
            description: Role played by the related party
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
          '@referredType':
            type: string
            description: The actual type of the target instance when needed for disambiguation.
      description: Related Entity reference. A related party defines party or party role linked to a specific entity.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/relatedParty
    resourceRelationship:
      type: array
      items:
        type: object
        description: Describes links between resources
        properties:
          relationshipType:
            type: string
            description: Semantic of the relationship
          resource:
            type: object
            properties:
              id:
                type: string
                description: Unique identifier of a related entity.
              href:
                type: string
                description: Reference of the related entity.
              name:
                type: string
                description: Name of the resource
              value:
                type: string
                description: 'The resource value that can be used to identify a resource with a public key (e.g.: a tel nr, an msisdn)'
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class entity name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
            required:
            - id
            description: A reference to the resource
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: Describes links between resources
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/resourceRelationship
    rule:
      type: array
      items:
        type: object
        properties:
          '@baseType':
            type: string
            description: When sub-classing, this defines the super-class
          '@schemaLocation':
            type: string
            format: uri
            description: A URI to a JSON-Schema file that defines additional attributes and relationships
          '@type':
            type: string
            description: When sub-classing, this defines the sub-class entity name
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/rule.
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''IotDevice'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/IotDevice/properties/@type
  type: object
  description: '#TODO (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition IotDevice; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  - category
  - tmfId
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotDevice/schema.json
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

#### IotDevice NGSI-v2 key-values Example

Here is an example of a IotDevice in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDevice:fe8d2a3d-0000-4000-8000-2ac2663d2fb2",
  "type": "IotDevice",
  "tmfId": "fe8d2a3d-0000-4000-8000-2ac2663d2fb2",
  "tmfType": "IotDevice",
  "alternateName": "example alternateName",
  "areaServed": "example areaServed",
  "batteryLevel": 1.0,
  "tmfDataProvider": "example dataProvider",
  "tmfDateCreated": "2026-01-15T10:00:00Z",
  "dateFirstUsed": "2026-01-15T10:00:00Z",
  "dateInstalled": "2026-01-15T10:00:00Z",
  "dateLastCalibration": "2026-01-15T10:00:00Z",
  "dateLastValueReported": "2026-01-15T10:00:00Z",
  "dateManufactured": "2026-01-15T10:00:00Z",
  "tmfDateModified": "2026-01-15T10:00:00Z",
  "description": "Illustrative IotDevice (synthetic example generated from the TMF908 schema).",
  "deviceState": "example deviceState",
  "deviceType": "example deviceType",
  "endDate": "2026-01-15T10:00:00Z",
  "firmwareVersion": "example firmwareVersion",
  "hardwareVersion": "example hardwareVersion",
  "lifecycleState": "example lifecycleState",
  "manufactureDate": "2026-01-15T10:00:00Z",
  "mnc": "example mnc",
  "name": "Example IotDevice",
  "osVersion": "example osVersion",
  "powerState": "example powerState",
  "provider": "example provider",
  "serialNumber": "example serialNumber",
  "softwareVersion": "example softwareVersion",
  "tmfSource": "example source",
  "startDate": "2026-01-15T10:00:00Z",
  "tmfValue": "example value",
  "version": "example version",
  "versionNumber": "example versionNumber",
  "category": [
    {
      "@type": "CategoryType"
    }
  ],
  "partyRole": [
    "urn:ngsi-ld:PartyRole:7321-7c0d"
  ],
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDevice); values are placeholders, not real data."
}
```

</details>

#### IotDevice NGSI-v2 normalized Example

Here is an example of a IotDevice in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDevice:fe8d2a3d-0000-4000-8000-2ac2663d2fb2",
  "type": "IotDevice",
  "tmfId": {
    "type": "Text",
    "value": "fe8d2a3d-0000-4000-8000-2ac2663d2fb2"
  },
  "tmfType": {
    "type": "Text",
    "value": "IotDevice"
  },
  "alternateName": {
    "type": "Text",
    "value": "example alternateName"
  },
  "areaServed": {
    "type": "Text",
    "value": "example areaServed"
  },
  "batteryLevel": {
    "type": "Number",
    "value": 1.0
  },
  "tmfDataProvider": {
    "type": "Text",
    "value": "example dataProvider"
  },
  "tmfDateCreated": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateFirstUsed": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateInstalled": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateLastCalibration": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateLastValueReported": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateManufactured": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "tmfDateModified": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative IotDevice (synthetic example generated from the TMF908 schema)."
  },
  "deviceState": {
    "type": "Text",
    "value": "example deviceState"
  },
  "deviceType": {
    "type": "Text",
    "value": "example deviceType"
  },
  "endDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "firmwareVersion": {
    "type": "Text",
    "value": "example firmwareVersion"
  },
  "hardwareVersion": {
    "type": "Text",
    "value": "example hardwareVersion"
  },
  "lifecycleState": {
    "type": "Text",
    "value": "example lifecycleState"
  },
  "manufactureDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "mnc": {
    "type": "Text",
    "value": "example mnc"
  },
  "name": {
    "type": "Text",
    "value": "Example IotDevice"
  },
  "osVersion": {
    "type": "Text",
    "value": "example osVersion"
  },
  "powerState": {
    "type": "Text",
    "value": "example powerState"
  },
  "provider": {
    "type": "Text",
    "value": "example provider"
  },
  "serialNumber": {
    "type": "Text",
    "value": "example serialNumber"
  },
  "softwareVersion": {
    "type": "Text",
    "value": "example softwareVersion"
  },
  "tmfSource": {
    "type": "Text",
    "value": "example source"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "tmfValue": {
    "type": "Text",
    "value": "example value"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "versionNumber": {
    "type": "Text",
    "value": "example versionNumber"
  },
  "category": {
    "type": "StructuredValue",
    "value": [
      {
        "@type": "CategoryType"
      }
    ]
  },
  "partyRole": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PartyRole:7321-7c0d"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDevice); values are placeholders, not real data."
  }
}
```

</details>

#### IotDevice NGSI-LD key-values Example

Here is an example of a IotDevice in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDevice:fe8d2a3d-0000-4000-8000-2ac2663d2fb2",
  "type": "IotDevice",
  "tmfId": "fe8d2a3d-0000-4000-8000-2ac2663d2fb2",
  "tmfType": "IotDevice",
  "alternateName": "example alternateName",
  "areaServed": "example areaServed",
  "batteryLevel": 1.0,
  "tmfDataProvider": "example dataProvider",
  "tmfDateCreated": "2026-01-15T10:00:00Z",
  "dateFirstUsed": "2026-01-15T10:00:00Z",
  "dateInstalled": "2026-01-15T10:00:00Z",
  "dateLastCalibration": "2026-01-15T10:00:00Z",
  "dateLastValueReported": "2026-01-15T10:00:00Z",
  "dateManufactured": "2026-01-15T10:00:00Z",
  "tmfDateModified": "2026-01-15T10:00:00Z",
  "description": "Illustrative IotDevice (synthetic example generated from the TMF908 schema).",
  "deviceState": "example deviceState",
  "deviceType": "example deviceType",
  "endDate": "2026-01-15T10:00:00Z",
  "firmwareVersion": "example firmwareVersion",
  "hardwareVersion": "example hardwareVersion",
  "lifecycleState": "example lifecycleState",
  "manufactureDate": "2026-01-15T10:00:00Z",
  "mnc": "example mnc",
  "name": "Example IotDevice",
  "osVersion": "example osVersion",
  "powerState": "example powerState",
  "provider": "example provider",
  "serialNumber": "example serialNumber",
  "softwareVersion": "example softwareVersion",
  "tmfSource": "example source",
  "startDate": "2026-01-15T10:00:00Z",
  "tmfValue": "example value",
  "version": "example version",
  "versionNumber": "example versionNumber",
  "category": [
    {
      "@type": "CategoryType"
    }
  ],
  "partyRole": [
    "urn:ngsi-ld:PartyRole:7321-7c0d"
  ],
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDevice); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotDevice/context.jsonld"
  ]
}
```

</details>

#### IotDevice NGSI-LD normalized Example

Here is an example of a IotDevice in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IotDevice:fe8d2a3d-0000-4000-8000-2ac2663d2fb2",
  "type": "IotDevice",
  "tmfId": {
    "type": "Property",
    "value": "fe8d2a3d-0000-4000-8000-2ac2663d2fb2"
  },
  "tmfType": {
    "type": "Property",
    "value": "IotDevice"
  },
  "alternateName": {
    "type": "Property",
    "value": "example alternateName"
  },
  "areaServed": {
    "type": "Property",
    "value": "example areaServed"
  },
  "batteryLevel": {
    "type": "Property",
    "value": 1.0
  },
  "tmfDataProvider": {
    "type": "Property",
    "value": "example dataProvider"
  },
  "tmfDateCreated": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateFirstUsed": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateInstalled": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateLastCalibration": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateLastValueReported": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "dateManufactured": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "tmfDateModified": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative IotDevice (synthetic example generated from the TMF908 schema)."
  },
  "deviceState": {
    "type": "Property",
    "value": "example deviceState"
  },
  "deviceType": {
    "type": "Property",
    "value": "example deviceType"
  },
  "endDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "firmwareVersion": {
    "type": "Property",
    "value": "example firmwareVersion"
  },
  "hardwareVersion": {
    "type": "Property",
    "value": "example hardwareVersion"
  },
  "lifecycleState": {
    "type": "Property",
    "value": "example lifecycleState"
  },
  "manufactureDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "mnc": {
    "type": "Property",
    "value": "example mnc"
  },
  "name": {
    "type": "Property",
    "value": "Example IotDevice"
  },
  "osVersion": {
    "type": "Property",
    "value": "example osVersion"
  },
  "powerState": {
    "type": "Property",
    "value": "example powerState"
  },
  "provider": {
    "type": "Property",
    "value": "example provider"
  },
  "serialNumber": {
    "type": "Property",
    "value": "example serialNumber"
  },
  "softwareVersion": {
    "type": "Property",
    "value": "example softwareVersion"
  },
  "tmfSource": {
    "type": "Property",
    "value": "example source"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "tmfValue": {
    "type": "Property",
    "value": "example value"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "versionNumber": {
    "type": "Property",
    "value": "example versionNumber"
  },
  "category": {
    "type": "Property",
    "value": [
      {
        "@type": "CategoryType"
      }
    ]
  },
  "partyRole": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PartyRole:7321-7c0d"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for IotDevice); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IotDevice/context.jsonld"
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
