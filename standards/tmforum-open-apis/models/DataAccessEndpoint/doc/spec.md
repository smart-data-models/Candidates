<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: DataAccessEndpoint
==========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **This is the endpoint exposed by the IoT Device to authorized users. (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition DataAccessEndpoint; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:DataAccessEndpoint:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'DataAccessEndpoint'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:DataAccessEndpoint:&lt;tmfId&gt;. Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/id](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/id)
- `href[string]`: The URI for the object itself. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/href](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/href)
- `apiType[string]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/apiType.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/apiType.)
- `category[string]`: Category of the concrete resource, such as: Gold, Silver for MSISDN concrete resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/category](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/category)
- `description[string]`: Free-text description of the resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/description](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/description)
- `endDate[date-time]`: The date till the resource is effective. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/endDate](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/endDate)
- `lifecycleState[string]`: The life cycle state of the resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/lifecycleState](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/lifecycleState)
- `name[string]`: A string used to give a name to the resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/name](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/name)
- `startDate[date-time]`: A date time( DateTime). The date from which the resource is effective. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/startDate](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/startDate)
- `uri[string]`: URI for using the data access API. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/uri](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/uri)
- `tmfValue[string]`: Renamed from TMF 'value' (NGSI-LD reserved term). The value of the logical resource, such as: 0044746712345 for an MSISDN. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/value](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/value)
- `version[string]`: A field that identifies the specific version of an instance of a resource. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/version](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/version)
- `characteristic[array]`: . Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/characteristic.](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/characteristic.)
- `note[array]`: Extra information about a given entity. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/note](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/note)
- `partyRole[array]`: Party role reference. A party role represents the part played by a party in a given context. In TMF this is an array of PartyRoleRef objects; here the NGSI-LD ids of the referenced PartyRole entities (urn:ngsi-ld:PartyRole:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/partyRole](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/partyRole)
- `place[object]`: Place reference. Place defines the places where the products are sold or delivered. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/place](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/place)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `@baseType[string]`: When sub-classing, this defines the super-class
  - `@schemaLocation[uri]`: A URI to a JSON-Schema file that defines additional attributes and relationships
  - `@type[string]`: When sub-classing, this defines the sub-class entity name
- `relatedParty[array]`: Related Entity reference. A related party defines party or party role linked to a specific entity. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/relatedParty](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/relatedParty)
- `resourceRelationship[array]`: Describes links between resources. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/resourceRelationship](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/resourceRelationship)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@baseType](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@schemaLocation](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'DataAccessEndpoint' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@type](https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@type)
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
DataAccessEndpoint:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:DataAccessEndpoint:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - DataAccessEndpoint
      description: NGSI-LD Entity type. It must be equal to 'DataAccessEndpoint'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:DataAccessEndpoint:<tmfId>. Identifier of an instance of the resource. Required to be unique within the resource type. Used in URIs as the identifier for specific instances of a type
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/id
    href:
      type: string
      description: The URI for the object itself.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/href
    apiType:
      type: string
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/apiType.
    category:
      type: string
      description: 'Category of the concrete resource, such as: Gold, Silver for MSISDN concrete resource'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/category
    description:
      type: string
      description: Free-text description of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/description
    endDate:
      type: string
      format: date-time
      description: The date till the resource is effective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/endDate
    lifecycleState:
      type: string
      description: The life cycle state of the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/lifecycleState
    name:
      type: string
      description: A string used to give a name to the resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/name
    startDate:
      type: string
      format: date-time
      description: A date time( DateTime). The date from which the resource is effective
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/startDate
    uri:
      type: string
      description: URI for using the data access API
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/uri
    tmfValue:
      type: string
      description: 'Renamed from TMF ''value'' (NGSI-LD reserved term). The value of the logical resource, such as: 0044746712345 for an MSISDN'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/value
    version:
      type: string
      description: A field that identifies the specific version of an instance of a resource
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/version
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
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/characteristic.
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
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/note
    partyRole:
      type: array
      items:
        type: string
        format: uri
      description: Party role reference. A party role represents the part played by a party in a given context. In TMF this is an array of PartyRoleRef objects; here the NGSI-LD ids of the referenced PartyRole entities (urn:ngsi-ld:PartyRole:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/partyRole
    place:
      type: object
      description: Place reference. Place defines the places where the products are sold or delivered.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/place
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
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/relatedParty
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
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/resourceRelationship
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''DataAccessEndpoint'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF908_IoTAgentAndDeviceComponentSuite/blob/5a98cb9af5dfd2837de186272f813c2b06fc0e3d/TMF908-IoTAgentAndDevice-v4.0.0.swagger.json#/definitions/DataAccessEndpoint/properties/@type
  type: object
  description: This is the endpoint exposed by the IoT Device to authorized users. (TM Forum TMF908 IoT Device Management 4.0.0, Swagger definition DataAccessEndpoint; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/DataAccessEndpoint/schema.json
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

#### DataAccessEndpoint NGSI-v2 key-values Example

Here is an example of a DataAccessEndpoint in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessEndpoint:a40d8b00-0000-4000-8000-01ea0a45809d",
  "type": "DataAccessEndpoint",
  "tmfId": "a40d8b00-0000-4000-8000-01ea0a45809d",
  "tmfType": "DataAccessEndpoint",
  "apiType": "example apiType",
  "category": "example category",
  "description": "Illustrative DataAccessEndpoint (synthetic example generated from the TMF908 schema).",
  "endDate": "2026-01-15T10:00:00Z",
  "lifecycleState": "example lifecycleState",
  "name": "Example DataAccessEndpoint",
  "startDate": "2026-01-15T10:00:00Z",
  "uri": "example uri",
  "tmfValue": "example value",
  "version": "example version",
  "partyRole": [
    "urn:ngsi-ld:PartyRole:7321-7c0d"
  ],
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for DataAccessEndpoint); values are placeholders, not real data."
}
```

</details>

#### DataAccessEndpoint NGSI-v2 normalized Example

Here is an example of a DataAccessEndpoint in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessEndpoint:a40d8b00-0000-4000-8000-01ea0a45809d",
  "type": "DataAccessEndpoint",
  "tmfId": {
    "type": "Text",
    "value": "a40d8b00-0000-4000-8000-01ea0a45809d"
  },
  "tmfType": {
    "type": "Text",
    "value": "DataAccessEndpoint"
  },
  "apiType": {
    "type": "Text",
    "value": "example apiType"
  },
  "category": {
    "type": "Text",
    "value": "example category"
  },
  "description": {
    "type": "Text",
    "value": "Illustrative DataAccessEndpoint (synthetic example generated from the TMF908 schema)."
  },
  "endDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleState": {
    "type": "Text",
    "value": "example lifecycleState"
  },
  "name": {
    "type": "Text",
    "value": "Example DataAccessEndpoint"
  },
  "startDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "uri": {
    "type": "Text",
    "value": "example uri"
  },
  "tmfValue": {
    "type": "Text",
    "value": "example value"
  },
  "version": {
    "type": "Text",
    "value": "example version"
  },
  "partyRole": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PartyRole:7321-7c0d"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for DataAccessEndpoint); values are placeholders, not real data."
  }
}
```

</details>

#### DataAccessEndpoint NGSI-LD key-values Example

Here is an example of a DataAccessEndpoint in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessEndpoint:a40d8b00-0000-4000-8000-01ea0a45809d",
  "type": "DataAccessEndpoint",
  "tmfId": "a40d8b00-0000-4000-8000-01ea0a45809d",
  "tmfType": "DataAccessEndpoint",
  "apiType": "example apiType",
  "category": "example category",
  "description": "Illustrative DataAccessEndpoint (synthetic example generated from the TMF908 schema).",
  "endDate": "2026-01-15T10:00:00Z",
  "lifecycleState": "example lifecycleState",
  "name": "Example DataAccessEndpoint",
  "startDate": "2026-01-15T10:00:00Z",
  "uri": "example uri",
  "tmfValue": "example value",
  "version": "example version",
  "partyRole": [
    "urn:ngsi-ld:PartyRole:7321-7c0d"
  ],
  "source": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for DataAccessEndpoint); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/DataAccessEndpoint/context.jsonld"
  ]
}
```

</details>

#### DataAccessEndpoint NGSI-LD normalized Example

Here is an example of a DataAccessEndpoint in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:DataAccessEndpoint:a40d8b00-0000-4000-8000-01ea0a45809d",
  "type": "DataAccessEndpoint",
  "tmfId": {
    "type": "Property",
    "value": "a40d8b00-0000-4000-8000-01ea0a45809d"
  },
  "tmfType": {
    "type": "Property",
    "value": "DataAccessEndpoint"
  },
  "apiType": {
    "type": "Property",
    "value": "example apiType"
  },
  "category": {
    "type": "Property",
    "value": "example category"
  },
  "description": {
    "type": "Property",
    "value": "Illustrative DataAccessEndpoint (synthetic example generated from the TMF908 schema)."
  },
  "endDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "lifecycleState": {
    "type": "Property",
    "value": "example lifecycleState"
  },
  "name": {
    "type": "Property",
    "value": "Example DataAccessEndpoint"
  },
  "startDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "uri": {
    "type": "Property",
    "value": "example uri"
  },
  "tmfValue": {
    "type": "Property",
    "value": "example value"
  },
  "version": {
    "type": "Property",
    "value": "example version"
  },
  "partyRole": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PartyRole:7321-7c0d"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF908 IoT Device Management 4.0.0 Swagger schema (the specification has no example payload for DataAccessEndpoint); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/DataAccessEndpoint/context.jsonld"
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
