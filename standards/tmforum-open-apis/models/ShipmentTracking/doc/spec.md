<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ShipmentTracking
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **TrackingDetailsType (TM Forum TMF684 Shipment Tracking Management 1.0.0, Swagger definition TrackingDetailsType; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ShipmentTracking:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ShipmentTracking'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShipmentTracking:&lt;tmfId&gt;. Unique identifier of the shipment. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/id](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/id)
- `href[string]`: Reference to the shipment to be queried or to perform actions on it via API. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/href](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/href)
- `carrier[string]`: Carrier that is performing the shipment. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/carrier](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/carrier)
- `trackingCode[string]`: Tracking code in the carrier network. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/trackingCode](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/trackingCode)
- `carrierTrackingUrl[string]`: URL to a public page provided by the carrier that shows tracking details for this tracker. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/carrierTrackingUrl](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/carrierTrackingUrl)
- `trackingDate[date-time]`: Date when the shipment began to be tracked. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/trackingDate](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/trackingDate)
- `status[string]`: Current status of the package. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/status](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/status)
- `statusChangeDate[date-time]`: Date when the tracking status last changed. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/statusChangeDate](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/statusChangeDate)
- `statusChangeReason[string]`: Text describing the reason for the status of the tracking. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/statusChangeReason](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/statusChangeReason)
- `weight[decimal]`: Weight of the package in grams. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/weight](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/weight)
- `estimatedDeliveryDate[date-time]`: Estimated deliveryDate. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/estimatedDeliveryDate](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/estimatedDeliveryDate)
- `addressFrom[*]`: Information describing a postal address. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/addressFrom](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/addressFrom)
  - `streetNr[string]`: The street number
  - `streetNrSuffix[string]`: Suffix of the street number
  - `streetNrLast[string]`: Use it in case the address covers a range of numbers in a street. The range will be limited by streetNr and this field
  - `streetNrLastSuffix[string]`: Suffix of the last street number
  - `streetName[string]`: Name of the street (e.g.: Gran Vía)
  - `streetType[string]`: Type of street (e.g.: Street, Calle, Square, Avenue, Platz, etc.)
  - `streetSuffix[string]`: Suffix of the street
  - `postcode[string]`: Postal code
  - `locality[string]`: To define a second administrative area such as a district or borough
  - `city[string]`: Local administrative name such as a city, town, municipality or council, partido, concello, etc. that might comprise smaller entities
  - `stateOrProvince[string]`: Region, state, or province
  - `country[string]`: Country
  - `@type[string]`: type of address
  - `@schemaLocation[string]`: Where to find a schema for the polymorphic types definitions
  - `geographicLocation[*]`
  - `geographicSubAddress[*]`
- `addressTo[*]`: Information describing a postal address. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/addressTo](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/addressTo)
  - `streetNr[string]`: The street number
  - `streetNrSuffix[string]`: Suffix of the street number
  - `streetNrLast[string]`: Use it in case the address covers a range of numbers in a street. The range will be limited by streetNr and this field
  - `streetNrLastSuffix[string]`: Suffix of the last street number
  - `streetName[string]`: Name of the street (e.g.: Gran Vía)
  - `streetType[string]`: Type of street (e.g.: Street, Calle, Square, Avenue, Platz, etc.)
  - `streetSuffix[string]`: Suffix of the street
  - `postcode[string]`: Postal code
  - `locality[string]`: To define a second administrative area such as a district or borough
  - `city[string]`: Local administrative name such as a city, town, municipality or council, partido, concello, etc. that might comprise smaller entities
  - `stateOrProvince[string]`: Region, state, or province
  - `country[string]`: Country
  - `@type[string]`: type of address
  - `@schemaLocation[string]`: Where to find a schema for the polymorphic types definitions
  - `geographicLocation[*]`
  - `geographicSubAddress[*]`
- `checkpoint[array]`: . Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/checkpoint.](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/checkpoint.)
- `order[array]`: Order that triggered this shipment. Model: [https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/order](https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/order)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `addressTo`
- `carrier`
- `id`
- `status`
- `tmfId`
- `trackingDate`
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
ShipmentTracking:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ShipmentTracking:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ShipmentTracking
      description: NGSI-LD Entity type. It must be equal to 'ShipmentTracking'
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
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:ShipmentTracking:<tmfId>. Unique identifier of the shipment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/id
    href:
      type: string
      description: Reference to the shipment to be queried or to perform actions on it via API
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/href
    carrier:
      type: string
      description: Carrier that is performing the shipment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/carrier
    trackingCode:
      type: string
      description: Tracking code in the carrier network
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/trackingCode
    carrierTrackingUrl:
      type: string
      description: URL to a public page provided by the carrier that shows tracking details for this tracker
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/carrierTrackingUrl
    trackingDate:
      type: string
      format: date-time
      description: Date when the shipment began to be tracked
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/trackingDate
    status:
      type: string
      description: Current status of the package
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/status
    statusChangeDate:
      type: string
      format: date-time
      description: Date when the tracking status last changed
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/statusChangeDate
    statusChangeReason:
      type: string
      description: Text describing the reason for the status of the tracking
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/statusChangeReason
    weight:
      type: number
      format: decimal
      description: Weight of the package in grams
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/weight
    estimatedDeliveryDate:
      type: string
      format: date-time
      description: Estimated deliveryDate
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/estimatedDeliveryDate
    addressFrom:
      description: Information describing a postal address
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/addressFrom
      properties:
        streetNr:
          type: string
          description: The street number
        streetNrSuffix:
          type: string
          description: Suffix of the street number
        streetNrLast:
          type: string
          description: Use it in case the address covers a range of numbers in a street. The range will be limited by streetNr and this field
        streetNrLastSuffix:
          type: string
          description: Suffix of the last street number
        streetName:
          type: string
          description: 'Name of the street (e.g.: Gran Vía)'
        streetType:
          type: string
          description: 'Type of street (e.g.: Street, Calle, Square, Avenue, Platz, etc.)'
        streetSuffix:
          type: string
          description: Suffix of the street
        postcode:
          type: string
          description: Postal code
        locality:
          type: string
          description: To define a second administrative area such as a district or borough
        city:
          type: string
          description: Local administrative name such as a city, town, municipality or council, partido, concello, etc. that might comprise smaller entities
        stateOrProvince:
          type: string
          description: Region, state, or province
        country:
          type: string
          description: Country
        '@type':
          type: string
          description: type of address
        '@schemaLocation':
          type: string
          description: Where to find a schema for the polymorphic types definitions
        geographicLocation:
          properties:
            id:
              type: string
              description: Unique identifier of a GeoLocation
            href:
              type: string
              description: href of the GeoLocation
            name:
              type: string
              description: Name of a GeoLocation
            type:
              type: string
              description: 'Type allows describing Geolocation form: it could be a point, a line, a polygon, a cylinder, etc....'
            geographicPoint:
              type: array
              items:
                properties:
                  x:
                    type: string
                    description: x coordinate (usually latitude)
                  y:
                    type: string
                    description: y coordinate (usually longitude)
                  z:
                    type: string
                    description: z coordinate (usually elevation)
                required:
                - x
                - y
              description: A list of geo points (GeographicPoint [*]). A GeoPoint defines a geographic point through coordinates
            accuracy:
              type: string
              description: Accuracy of the coordinate specified
            spatialRef:
              type: string
              description: Geocoding referential
            '@baseType':
              type: string
              description: Geographic Location base type
            '@type':
              type: string
              description: Indicates the type of the resource for extensibility purposes
            '@schemaLocation':
              type: string
              description: A link to the schema describing this REST Resource
          required:
          - type
          - geographicPoint
        geographicSubAddress:
          properties:
            id:
              type: string
              description: Unique Identifier of the subAddress
            href:
              type: string
              description: href of the subAddress
            type:
              type: string
              description: Type of subAddress. It can be a subunit or a private street
            name:
              type: string
              description: Name of the subAddress to identify it with a meaningful identification
            subUnitType:
              type: string
              description: A string. the type of subunit e.g.BERTH, FLAT, PIER, SUITE, SHOP, TOWER, UNIT, WHARF.
            subUnitNumber:
              type: string
              description: the discriminator used for the subunit often just a simple number e.g. FLAT 5, may also be a range
            levelType:
              type: string
              description: describes level types within a building
            levelNumber:
              type: string
              description: used where a level type may be repeated e.g. BASEMENT 1, BASEMENT 2
            buildingName:
              type: string
              description: allows for buildings that have well-known names
            privateStreetName:
              type: string
              description: private streets internal to a property (e.g. a university) may have internal names that are not recorded by the land title office
            privateStreetNumber:
              type: string
              description: private streets numbers internal to a private street
            '@type':
              type: string
              description: Indicates the type of the resource for extensibility purposes
            '@schemaLocation':
              type: string
              description: A link to the schema describing this REST Resource
      required:
      - streetName
      - streetNr
      - streetType
      - postcode
      - locality
      - city
      - stateOrProvince
      - country
    addressTo:
      description: Information describing a postal address
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/addressTo
      properties:
        streetNr:
          type: string
          description: The street number
        streetNrSuffix:
          type: string
          description: Suffix of the street number
        streetNrLast:
          type: string
          description: Use it in case the address covers a range of numbers in a street. The range will be limited by streetNr and this field
        streetNrLastSuffix:
          type: string
          description: Suffix of the last street number
        streetName:
          type: string
          description: 'Name of the street (e.g.: Gran Vía)'
        streetType:
          type: string
          description: 'Type of street (e.g.: Street, Calle, Square, Avenue, Platz, etc.)'
        streetSuffix:
          type: string
          description: Suffix of the street
        postcode:
          type: string
          description: Postal code
        locality:
          type: string
          description: To define a second administrative area such as a district or borough
        city:
          type: string
          description: Local administrative name such as a city, town, municipality or council, partido, concello, etc. that might comprise smaller entities
        stateOrProvince:
          type: string
          description: Region, state, or province
        country:
          type: string
          description: Country
        '@type':
          type: string
          description: type of address
        '@schemaLocation':
          type: string
          description: Where to find a schema for the polymorphic types definitions
        geographicLocation:
          properties:
            id:
              type: string
              description: Unique identifier of a GeoLocation
            href:
              type: string
              description: href of the GeoLocation
            name:
              type: string
              description: Name of a GeoLocation
            type:
              type: string
              description: 'Type allows describing Geolocation form: it could be a point, a line, a polygon, a cylinder, etc....'
            geographicPoint:
              type: array
              items:
                properties:
                  x:
                    type: string
                    description: x coordinate (usually latitude)
                  y:
                    type: string
                    description: y coordinate (usually longitude)
                  z:
                    type: string
                    description: z coordinate (usually elevation)
                required:
                - x
                - y
              description: A list of geo points (GeographicPoint [*]). A GeoPoint defines a geographic point through coordinates
            accuracy:
              type: string
              description: Accuracy of the coordinate specified
            spatialRef:
              type: string
              description: Geocoding referential
            '@baseType':
              type: string
              description: Geographic Location base type
            '@type':
              type: string
              description: Indicates the type of the resource for extensibility purposes
            '@schemaLocation':
              type: string
              description: A link to the schema describing this REST Resource
          required:
          - type
          - geographicPoint
        geographicSubAddress:
          properties:
            id:
              type: string
              description: Unique Identifier of the subAddress
            href:
              type: string
              description: href of the subAddress
            type:
              type: string
              description: Type of subAddress. It can be a subunit or a private street
            name:
              type: string
              description: Name of the subAddress to identify it with a meaningful identification
            subUnitType:
              type: string
              description: A string. the type of subunit e.g.BERTH, FLAT, PIER, SUITE, SHOP, TOWER, UNIT, WHARF.
            subUnitNumber:
              type: string
              description: the discriminator used for the subunit often just a simple number e.g. FLAT 5, may also be a range
            levelType:
              type: string
              description: describes level types within a building
            levelNumber:
              type: string
              description: used where a level type may be repeated e.g. BASEMENT 1, BASEMENT 2
            buildingName:
              type: string
              description: allows for buildings that have well-known names
            privateStreetName:
              type: string
              description: private streets internal to a property (e.g. a university) may have internal names that are not recorded by the land title office
            privateStreetNumber:
              type: string
              description: private streets numbers internal to a private street
            '@type':
              type: string
              description: Indicates the type of the resource for extensibility purposes
            '@schemaLocation':
              type: string
              description: A link to the schema describing this REST Resource
      required:
      - streetName
      - streetNr
      - streetType
      - postcode
      - locality
      - city
      - stateOrProvince
      - country
    checkpoint:
      type: array
      items:
        properties:
          status:
            type: string
            description: Status of the package at the time of the scan event
          message:
            type: string
            description: 'Message describing the performed action e.g.: attempted delivery, departed from warehouse...'
          date:
            type: string
            format: date-time
          checkPost:
            type: string
            description: Location display name
          city:
            type: string
            description: Local administrative name such as a city, town, municipality or council, partido, concello, etc. that might comprise smaller entities
          stateOrProvince:
            type: string
            description: Region, state, or province
          country:
            type: string
            description: Country
      description: ''
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/checkpoint.
    order:
      type: array
      items:
        description: Reference to an order that can typically be queried with another API.
        properties:
          id:
            type: string
            description: Unique identifier of the order
          href:
            type: string
            description: URI where to query or perform actions on the order
          name:
            type: string
            description: Screen name of the order
          '@referredType':
            type: string
            description: Type of the referred order in case it is polymorphic
        required:
        - id
        - href
      description: Order that triggered this shipment
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF684_ShipmentTracking/blob/32d71b7184b2b7f3bc0256baad4059c0435c395d/shipmentTracking_v10_Jan18_SwaggerValidatorPassed.json#/definitions/TrackingDetailsType/properties/order
  type: object
  description: TrackingDetailsType (TM Forum TMF684 Shipment Tracking Management 1.0.0, Swagger definition TrackingDetailsType; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfId
  - status
  - carrier
  - addressTo
  - trackingDate
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShipmentTracking/schema.json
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

#### ShipmentTracking NGSI-v2 key-values Example

Here is an example of a ShipmentTracking in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentTracking:18eab0a2-0000-4000-8000-3e5d6667ecf1",
  "type": "ShipmentTracking",
  "tmfId": "18eab0a2-0000-4000-8000-3e5d6667ecf1",
  "carrier": "example carrier",
  "trackingCode": "example trackingCode",
  "carrierTrackingUrl": "example carrierTrackingUrl",
  "trackingDate": "2026-01-15T10:00:00Z",
  "status": "example status",
  "statusChangeDate": "2026-01-15T10:00:00Z",
  "statusChangeReason": "example statusChangeReason",
  "weight": 1.0,
  "estimatedDeliveryDate": "2026-01-15T10:00:00Z",
  "addressTo": {
    "streetNr": "1",
    "streetName": "Example Street",
    "streetType": "example streetType",
    "postcode": "00000",
    "locality": "Exampletown",
    "city": "Exampletown",
    "stateOrProvince": "example stateOrProvince",
    "country": "example country",
    "@type": "AddressType"
  },
  "source": "Synthetic example generated from the TMF684 Shipment Tracking Management 1.0.0 Swagger schema (the specification has no example payload for TrackingDetailsType); values are placeholders, not real data."
}
```

</details>

#### ShipmentTracking NGSI-v2 normalized Example

Here is an example of a ShipmentTracking in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentTracking:18eab0a2-0000-4000-8000-3e5d6667ecf1",
  "type": "ShipmentTracking",
  "tmfId": {
    "type": "Text",
    "value": "18eab0a2-0000-4000-8000-3e5d6667ecf1"
  },
  "carrier": {
    "type": "Text",
    "value": "example carrier"
  },
  "trackingCode": {
    "type": "Text",
    "value": "example trackingCode"
  },
  "carrierTrackingUrl": {
    "type": "Text",
    "value": "example carrierTrackingUrl"
  },
  "trackingDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Text",
    "value": "example status"
  },
  "statusChangeDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusChangeReason": {
    "type": "Text",
    "value": "example statusChangeReason"
  },
  "weight": {
    "type": "Number",
    "value": 1.0
  },
  "estimatedDeliveryDate": {
    "type": "DateTime",
    "value": "2026-01-15T10:00:00Z"
  },
  "addressTo": {
    "type": "StructuredValue",
    "value": {
      "streetNr": "1",
      "streetName": "Example Street",
      "streetType": "example streetType",
      "postcode": "00000",
      "locality": "Exampletown",
      "city": "Exampletown",
      "stateOrProvince": "example stateOrProvince",
      "country": "example country",
      "@type": "AddressType"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF684 Shipment Tracking Management 1.0.0 Swagger schema (the specification has no example payload for TrackingDetailsType); values are placeholders, not real data."
  }
}
```

</details>

#### ShipmentTracking NGSI-LD key-values Example

Here is an example of a ShipmentTracking in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentTracking:18eab0a2-0000-4000-8000-3e5d6667ecf1",
  "type": "ShipmentTracking",
  "tmfId": "18eab0a2-0000-4000-8000-3e5d6667ecf1",
  "carrier": "example carrier",
  "trackingCode": "example trackingCode",
  "carrierTrackingUrl": "example carrierTrackingUrl",
  "trackingDate": "2026-01-15T10:00:00Z",
  "status": "example status",
  "statusChangeDate": "2026-01-15T10:00:00Z",
  "statusChangeReason": "example statusChangeReason",
  "weight": 1.0,
  "estimatedDeliveryDate": "2026-01-15T10:00:00Z",
  "addressTo": {
    "streetNr": "1",
    "streetName": "Example Street",
    "streetType": "example streetType",
    "postcode": "00000",
    "locality": "Exampletown",
    "city": "Exampletown",
    "stateOrProvince": "example stateOrProvince",
    "country": "example country",
    "@type": "AddressType"
  },
  "source": "Synthetic example generated from the TMF684 Shipment Tracking Management 1.0.0 Swagger schema (the specification has no example payload for TrackingDetailsType); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShipmentTracking/context.jsonld"
  ]
}
```

</details>

#### ShipmentTracking NGSI-LD normalized Example

Here is an example of a ShipmentTracking in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ShipmentTracking:18eab0a2-0000-4000-8000-3e5d6667ecf1",
  "type": "ShipmentTracking",
  "tmfId": {
    "type": "Property",
    "value": "18eab0a2-0000-4000-8000-3e5d6667ecf1"
  },
  "carrier": {
    "type": "Property",
    "value": "example carrier"
  },
  "trackingCode": {
    "type": "Property",
    "value": "example trackingCode"
  },
  "carrierTrackingUrl": {
    "type": "Property",
    "value": "example carrierTrackingUrl"
  },
  "trackingDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "status": {
    "type": "Property",
    "value": "example status"
  },
  "statusChangeDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "statusChangeReason": {
    "type": "Property",
    "value": "example statusChangeReason"
  },
  "weight": {
    "type": "Property",
    "value": 1.0
  },
  "estimatedDeliveryDate": {
    "type": "Property",
    "value": "2026-01-15T10:00:00Z"
  },
  "addressTo": {
    "type": "Property",
    "value": {
      "streetNr": "1",
      "streetName": "Example Street",
      "streetType": "example streetType",
      "postcode": "00000",
      "locality": "Exampletown",
      "city": "Exampletown",
      "stateOrProvince": "example stateOrProvince",
      "country": "example country",
      "@type": "AddressType"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF684 Shipment Tracking Management 1.0.0 Swagger schema (the specification has no example payload for TrackingDetailsType); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/ShipmentTracking/context.jsonld"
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
