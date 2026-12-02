<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GeographicAddress
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Structured textual way of describing how to find a Property in an urban area (country properties are often defined differently). Note : Address corresponds to SID UrbanPropertyAddress (TM Forum TMF673 API Place - GeographicAddress 4.0.1, Swagger definition GeographicAddress; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:GeographicAddress:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GeographicAddress'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:GeographicAddress:&lt;tmfId&gt;. Unique identifier of the place. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/id](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/id)
- `href[string]`: Unique reference of the place. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/href](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/href)
- `city[string]`: City that the address is in. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/city](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/city)
- `country[string]`: Country that the address is in. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/country](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/country)
- `locality[string]`: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb, a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/locality](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/locality)
- `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/name](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/name)
- `postcode[string]`: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode). Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/postcode](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/postcode)
- `stateOrProvince[string]`: the State or Province that the address is in. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/stateOrProvince](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/stateOrProvince)
- `streetName[string]`: Name of the street or other street type. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetName](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetName)
- `streetNr[string]`: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNr](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNr)
- `streetNrLast[string]`: Last number in a range of street numbers allocated to a property. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrLast](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrLast)
- `streetNrLastSuffix[string]`: Last street number suffix for a ranged address. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrLastSuffix](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrLastSuffix)
- `streetNrSuffix[string]`: the first street number suffix. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrSuffix](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrSuffix)
- `streetSuffix[string]`: A modifier denoting a relative direction. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetSuffix](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetSuffix)
- `streetType[string]`: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetType](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetType)
- `geographicLocation[uri]`: A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute. In TMF this is a GeographicLocationRefOrValue object; here the NGSI-LD id of the referenced GeographicLocation entity (urn:ngsi-ld:GeographicLocation:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/geographicLocation](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/geographicLocation)
- `geographicSubAddress[array]`: Representation of a GeographicSubAddress It is used for addressing within a property in an urban area (country properties are often defined differently). It may refer to a building, a building cluster, or a floor of a multistory building. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/geographicSubAddress](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/geographicSubAddress)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@baseType](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@baseType)
- `tmfSchemaLocation[uri]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@schemaLocation](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@schemaLocation)
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'GeographicAddress' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name. Model: [https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@type](https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@type)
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
GeographicAddress:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:GeographicAddress:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - GeographicAddress
      description: NGSI-LD Entity type. It must be equal to 'GeographicAddress'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:GeographicAddress:<tmfId>. Unique identifier of the place
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/id
    href:
      type: string
      description: Unique reference of the place
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/href
    city:
      type: string
      description: City that the address is in
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/city
    country:
      type: string
      description: Country that the address is in
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/country
    locality:
      type: string
      description: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb, a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/locality
    name:
      type: string
      description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/name
    postcode:
      type: string
      description: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/postcode
    stateOrProvince:
      type: string
      description: the State or Province that the address is in
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/stateOrProvince
    streetName:
      type: string
      description: Name of the street or other street type
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetName
    streetNr:
      type: string
      description: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNr
    streetNrLast:
      type: string
      description: Last number in a range of street numbers allocated to a property
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrLast
    streetNrLastSuffix:
      type: string
      description: Last street number suffix for a ranged address
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrLastSuffix
    streetNrSuffix:
      type: string
      description: the first street number suffix
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetNrSuffix
    streetSuffix:
      type: string
      description: A modifier denoting a relative direction
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetSuffix
    streetType:
      type: string
      description: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/streetType
    geographicLocation:
      type: string
      format: uri
      description: A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute. In TMF this is a GeographicLocationRefOrValue object; here the NGSI-LD id of the referenced GeographicLocation entity (urn:ngsi-ld:GeographicLocation:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/geographicLocation
    geographicSubAddress:
      type: array
      items:
        type: object
        description: Representation of a GeographicSubAddress It is used for addressing within a property in an urban area (country properties are often defined differently). It may refer to a building, a building cluster, or a floor of a multistory building.
        properties:
          id:
            type: string
            description: Unique Identifier of the subAddress
          href:
            type: string
            description: Link to the subAddress
          buildingName:
            type: string
            description: allows for buildings that have well-known names
          levelNumber:
            type: string
            description: used where a level type may be repeated e.g. BASEMENT 1, BASEMENT 2
          levelType:
            type: string
            description: describes level types within a building
          name:
            type: string
            description: Name of the subAddress to identify it with a meaningful identification
          privateStreetName:
            type: string
            description: private streets internal to a property (e.g. a university) may have internal names that are not recorded by the land title office.
          privateStreetNumber:
            type: string
            description: private streets numbers internal to a private street
          subAddressType:
            type: string
            description: 'Type of subAddress : it can be a subunit or a private street'
          subUnitNumber:
            type: string
            description: the discriminator used for the subunit often just a simple number e.g. FLAT 5, may also be a range
          subUnitType:
            type: string
            description: the type of subunit e.g.BERTH, FLAT, PIER, SUITE, SHOP, TOWER, UNIT, WHARF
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
      description: Representation of a GeographicSubAddress It is used for addressing within a property in an urban area (country properties are often defined differently). It may refer to a building, a building cluster, or a floor of a multistory building.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/geographicSubAddress
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@baseType
    tmfSchemaLocation:
      type: string
      format: uri
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@schemaLocation
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''GeographicAddress'' or a sub-class / extension name. When sub-classing, this defines the sub-class entity name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF673_GeographicAddress/blob/v4.0.0/TMF673-GeographicAddress-v4.0.1.swagger.json#/definitions/GeographicAddress/properties/@type
  type: object
  description: 'Structured textual way of describing how to find a Property in an urban area (country properties are often defined differently). Note : Address corresponds to SID UrbanPropertyAddress (TM Forum TMF673 API Place - GeographicAddress 4.0.1, Swagger definition GeographicAddress; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)'
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicAddress/schema.json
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

#### GeographicAddress NGSI-v2 key-values Example

Here is an example of a GeographicAddress in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicAddress:09d0a8dd-0000-4000-8000-3a77575fce0c",
  "type": "GeographicAddress",
  "tmfId": "09d0a8dd-0000-4000-8000-3a77575fce0c",
  "tmfType": "GeographicAddress",
  "city": "example city",
  "country": "example country",
  "locality": "example locality",
  "name": "Example GeographicAddress",
  "postcode": "example postcode",
  "stateOrProvince": "example stateOrProvince",
  "streetName": "example streetName",
  "streetNr": "example streetNr",
  "streetNrLast": "example streetNrLast",
  "streetNrLastSuffix": "example streetNrLastSuffix",
  "streetNrSuffix": "example streetNrSuffix",
  "streetSuffix": "example streetSuffix",
  "streetType": "example streetType",
  "geographicLocation": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23",
  "source": "Synthetic example generated from the TMF673 API Place - GeographicAddress 4.0.1 Swagger schema (the specification has no example payload for GeographicAddress); values are placeholders, not real data."
}
```

</details>

#### GeographicAddress NGSI-v2 normalized Example

Here is an example of a GeographicAddress in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicAddress:09d0a8dd-0000-4000-8000-3a77575fce0c",
  "type": "GeographicAddress",
  "tmfId": {
    "type": "Text",
    "value": "09d0a8dd-0000-4000-8000-3a77575fce0c"
  },
  "tmfType": {
    "type": "Text",
    "value": "GeographicAddress"
  },
  "city": {
    "type": "Text",
    "value": "example city"
  },
  "country": {
    "type": "Text",
    "value": "example country"
  },
  "locality": {
    "type": "Text",
    "value": "example locality"
  },
  "name": {
    "type": "Text",
    "value": "Example GeographicAddress"
  },
  "postcode": {
    "type": "Text",
    "value": "example postcode"
  },
  "stateOrProvince": {
    "type": "Text",
    "value": "example stateOrProvince"
  },
  "streetName": {
    "type": "Text",
    "value": "example streetName"
  },
  "streetNr": {
    "type": "Text",
    "value": "example streetNr"
  },
  "streetNrLast": {
    "type": "Text",
    "value": "example streetNrLast"
  },
  "streetNrLastSuffix": {
    "type": "Text",
    "value": "example streetNrLastSuffix"
  },
  "streetNrSuffix": {
    "type": "Text",
    "value": "example streetNrSuffix"
  },
  "streetSuffix": {
    "type": "Text",
    "value": "example streetSuffix"
  },
  "streetType": {
    "type": "Text",
    "value": "example streetType"
  },
  "geographicLocation": {
    "type": "URL",
    "value": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF673 API Place - GeographicAddress 4.0.1 Swagger schema (the specification has no example payload for GeographicAddress); values are placeholders, not real data."
  }
}
```

</details>

#### GeographicAddress NGSI-LD key-values Example

Here is an example of a GeographicAddress in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicAddress:09d0a8dd-0000-4000-8000-3a77575fce0c",
  "type": "GeographicAddress",
  "tmfId": "09d0a8dd-0000-4000-8000-3a77575fce0c",
  "tmfType": "GeographicAddress",
  "city": "example city",
  "country": "example country",
  "locality": "example locality",
  "name": "Example GeographicAddress",
  "postcode": "example postcode",
  "stateOrProvince": "example stateOrProvince",
  "streetName": "example streetName",
  "streetNr": "example streetNr",
  "streetNrLast": "example streetNrLast",
  "streetNrLastSuffix": "example streetNrLastSuffix",
  "streetNrSuffix": "example streetNrSuffix",
  "streetSuffix": "example streetSuffix",
  "streetType": "example streetType",
  "geographicLocation": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23",
  "source": "Synthetic example generated from the TMF673 API Place - GeographicAddress 4.0.1 Swagger schema (the specification has no example payload for GeographicAddress); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicAddress/context.jsonld"
  ]
}
```

</details>

#### GeographicAddress NGSI-LD normalized Example

Here is an example of a GeographicAddress in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GeographicAddress:09d0a8dd-0000-4000-8000-3a77575fce0c",
  "type": "GeographicAddress",
  "tmfId": {
    "type": "Property",
    "value": "09d0a8dd-0000-4000-8000-3a77575fce0c"
  },
  "tmfType": {
    "type": "Property",
    "value": "GeographicAddress"
  },
  "city": {
    "type": "Property",
    "value": "example city"
  },
  "country": {
    "type": "Property",
    "value": "example country"
  },
  "locality": {
    "type": "Property",
    "value": "example locality"
  },
  "name": {
    "type": "Property",
    "value": "Example GeographicAddress"
  },
  "postcode": {
    "type": "Property",
    "value": "example postcode"
  },
  "stateOrProvince": {
    "type": "Property",
    "value": "example stateOrProvince"
  },
  "streetName": {
    "type": "Property",
    "value": "example streetName"
  },
  "streetNr": {
    "type": "Property",
    "value": "example streetNr"
  },
  "streetNrLast": {
    "type": "Property",
    "value": "example streetNrLast"
  },
  "streetNrLastSuffix": {
    "type": "Property",
    "value": "example streetNrLastSuffix"
  },
  "streetNrSuffix": {
    "type": "Property",
    "value": "example streetNrSuffix"
  },
  "streetSuffix": {
    "type": "Property",
    "value": "example streetSuffix"
  },
  "streetType": {
    "type": "Property",
    "value": "example streetType"
  },
  "geographicLocation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:GeographicLocation:6406d034-0000-4000-8000-9f32fc915b23"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF673 API Place - GeographicAddress 4.0.1 Swagger schema (the specification has no example payload for GeographicAddress); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/GeographicAddress/context.jsonld"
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
