<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Userinfo
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Userinfo (TM Forum TMF691 Federated ID 4.0, Swagger definition Userinfo; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Userinfo:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Userinfo'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `birthdate[string]`: End-User's birthday, represented as an [ISO8601-2004] YYYY-MM-DD format. The year MAY be 0000, indicating that it is omitted. To represent only the year, YYYY format is allowed. Note that depending on the underlying platform's date related function, providing just year can result in varying month and day, so the implementers need to take this factor into account to correctly process the dates. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/birthdate](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/birthdate)
- `email[string]`: End-User's preferred e-mail address. Its value MUST conform to the [RFC5322] addr-spec syntax. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/email](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/email)
- `email_verified[boolean]`: True if the user's email has been verified. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/email_verified](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/email_verified)
- `family_name[string]`: Surname(s) or last name(s) of the End-User. Note that in some cultures, people can have multiple family names or no family name; all can be present, with the names being separated by space characters. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/family_name](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/family_name)
- `gender[string]`: End-User's gender. Values defined by this specification are female and male. Other values MAY be used when neither of the defined values are applicable. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/gender](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/gender)
- `given_name[string]`: Given name(s) or first name(s) of the End-User. Note that in some cultures, people can have multiple given names; all can be present, with the names being separated by space characters. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/given_name](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/given_name)
- `locale[string]`: End-User's locale, represented as a [RFC5646] language tag. This is typically an [ISO639-1] language code in lowercase and an [ISO3166-1] country code in uppercase, separated by a dash. For example, en-US or fr-CA. As a compatibility note, some implementations have used an underscore as the separator rather than a dash, for example, en_US. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/locale](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/locale)
- `middle_name[string]`: Middle name(s) of the End-User. Note that in some cultures, people can have multiple middle names; all can be present, with the names being separated by space characters. Also note that in some cultures, middle names are not used. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/middle_name](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/middle_name)
- `name[string]`: End-User's full name in displayable form including all name parts, possibly including titles and suffixes, ordered according to the End-User's locale and preferences. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/name](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/name)
- `nickname[string]`: Casual name of the End-User that may or may not be the same as the given_name. For instance, a nickname value of Mike might be returned alongside a given_name value of Michael. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/nickname](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/nickname)
- `phone_number[string]`: End-User's preferred telephone number. [E.164] is RECOMMENDED as the format of this Claim, for example, +1 (425) 555-1212 or +56 82) 687 2400. If the phone number contains an extension, it is RECOMMENDED that the extension be represented using the [RFC3966] extension syntax, for example, +1 (604) 555-1234;ext=5678. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/phone_number](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/phone_number)
- `phone_number_verified[boolean]`: True if the user's phone number has been verified. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/phone_number_verified](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/phone_number_verified)
- `picture[string]`: URL of the End-User's profile picture. This URL MUST refer to an image file (for example, a PNG, JPEG, or GIF image file), rather than to a Web page containing an image. Note that this URL SHOULD specifically reference a profile photo of the End-User suitable for displaying when describing the End-User, rather than an arbitrary photo taken by the End-User. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/picture](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/picture)
- `preferred_username[string]`: Shorthand name by which the End-User wishes to be referred to at the RP, such as janedoe or j.doe. This value MAY be any valid JSON string including special characters such as @, /, or whitespace. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/preferred_username](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/preferred_username)
- `profile[string]`: URL of the End-User's profile page. The contents of this Web page SHOULD be about the End-User. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/profile](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/profile)
- `sub[string]`: Subject - Unique Identifier for the End-User. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/sub](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/sub)
- `website[string]`: URL of the End-User's Web page or blog. This Web page SHOULD contain information published by the End-User or an organization that the End-User is affiliated with. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/website](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/website)
- `zoneinfo[string]`: String from zoneinfo time zone database representing the End-User's time zone. For example, Europe/Paris or America/Los_Angeles. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/zoneinfo](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/zoneinfo)
- `address[object]`: Structure including the End-User's preferred postal address. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/address](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/address)
  - `id[string]`: Unique identifier of the place
  - `href[string]`: Unique reference of the place
  - `city[string]`: City that the address is in
  - `country[string]`: Country that the address is in
  - `locality[string]`: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb, a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]
  - `name[string]`: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
  - `postcode[string]`: descriptor for a postal delivery area, used to speed and simplify the delivery of mail (also know as zipcode)
  - `stateOrProvince[string]`: the State or Province that the address is in
  - `streetName[string]`: Name of the street or other street type
  - `streetNr[string]`: Number identifying a specific property on a public street. It may be combined with streetNrLast for ranged addresses
  - `streetNrLast[string]`: Last number in a range of street numbers allocated to a property
  - `streetNrLastSuffix[string]`: Last street number suffix for a ranged address
  - `streetNrSuffix[string]`: the first street number suffix
  - `streetSuffix[string]`: A modifier denoting a relative direction
  - `streetType[string]`: alley, avenue, boulevard, brae, crescent, drive, highway, lane, terrace, parade, place, tarn, way, wharf
  - `geographicLocation[object]`: A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute.
  - `geographicSubAddress[array]`
- `legalId[array]`: Identification documentation of the contact. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/legalId](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/legalId)
- `userAssets[array]`: List of additional profile information. Model: [https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/userAssets](https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/userAssets)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `name`
- `sub`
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
Userinfo:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Userinfo:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Userinfo
      description: NGSI-LD Entity type. It must be equal to 'Userinfo'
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
    birthdate:
      examples:
      - '1970-11-02'
      type: string
      description: End-User's birthday, represented as an [ISO8601-2004] YYYY-MM-DD format. The year MAY be 0000, indicating that it is omitted. To represent only the year, YYYY format is allowed. Note that depending on the underlying platform's date related function, providing just year can result in varying month and day, so the implementers need to take this factor into account to correctly process the dates
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/birthdate
    email:
      examples:
      - jane.doe@email.com
      type: string
      description: End-User's preferred e-mail address. Its value MUST conform to the [RFC5322] addr-spec syntax
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/email
    email_verified:
      default: false
      type: boolean
      description: True if the user's email has been verified.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/email_verified
    family_name:
      examples:
      - Doe
      type: string
      description: Surname(s) or last name(s) of the End-User. Note that in some cultures, people can have multiple family names or no family name; all can be present, with the names being separated by space characters
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/family_name
    gender:
      examples:
      - female
      type: string
      description: End-User's gender. Values defined by this specification are female and male. Other values MAY be used when neither of the defined values are applicable
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/gender
    given_name:
      examples:
      - Jane
      type: string
      description: Given name(s) or first name(s) of the End-User. Note that in some cultures, people can have multiple given names; all can be present, with the names being separated by space characters
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/given_name
    locale:
      examples:
      - en
      type: string
      description: End-User's locale, represented as a [RFC5646] language tag. This is typically an [ISO639-1] language code in lowercase and an [ISO3166-1] country code in uppercase, separated by a dash. For example, en-US or fr-CA. As a compatibility note, some implementations have used an underscore as the separator rather than a dash, for example, en_US
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/locale
    middle_name:
      examples:
      - Mary
      type: string
      description: Middle name(s) of the End-User. Note that in some cultures, people can have multiple middle names; all can be present, with the names being separated by space characters. Also note that in some cultures, middle names are not used
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/middle_name
    name:
      examples:
      - Jane Mary Doe
      type: string
      description: End-User's full name in displayable form including all name parts, possibly including titles and suffixes, ordered according to the End-User's locale and preferences
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/name
    nickname:
      examples:
      - JaneDoe
      type: string
      description: Casual name of the End-User that may or may not be the same as the given_name. For instance, a nickname value of Mike might be returned alongside a given_name value of Michael
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/nickname
    phone_number:
      examples:
      - +1 (425) 555-1212
      type: string
      description: End-User's preferred telephone number. [E.164] is RECOMMENDED as the format of this Claim, for example, +1 (425) 555-1212 or +56 82) 687 2400. If the phone number contains an extension, it is RECOMMENDED that the extension be represented using the [RFC3966] extension syntax, for example, +1 (604) 555-1234;ext=5678
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/phone_number
    phone_number_verified:
      default: false
      type: boolean
      description: True if the user's phone number has been verified.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/phone_number_verified
    picture:
      examples:
      - https://some.url.com/janeDoe.jpg
      type: string
      description: URL of the End-User's profile picture. This URL MUST refer to an image file (for example, a PNG, JPEG, or GIF image file), rather than to a Web page containing an image. Note that this URL SHOULD specifically reference a profile photo of the End-User suitable for displaying when describing the End-User, rather than an arbitrary photo taken by the End-User
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/picture
    preferred_username:
      examples:
      - janeDoe
      type: string
      description: Shorthand name by which the End-User wishes to be referred to at the RP, such as janedoe or j.doe. This value MAY be any valid JSON string including special characters such as @, /, or whitespace
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/preferred_username
    profile:
      examples:
      - https://my.blog.com/janeDoe
      type: string
      description: URL of the End-User's profile page. The contents of this Web page SHOULD be about the End-User
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/profile
    sub:
      examples:
      - a066ffd5-f685-43bc-ad57-bfb7639decb0
      type: string
      description: Subject - Unique Identifier for the End-User
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/sub
    website:
      examples:
      - https://janedoe.com
      type: string
      description: URL of the End-User's Web page or blog. This Web page SHOULD contain information published by the End-User or an organization that the End-User is affiliated with
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/website
    zoneinfo:
      examples:
      - America/Los_Angeles
      type: string
      description: String from zoneinfo time zone database representing the End-User's time zone. For example, Europe/Paris or America/Los_Angeles
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/zoneinfo
    address:
      type: object
      description: Structure including the End-User's preferred postal address
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/address
      properties:
        id:
          type: string
          description: Unique identifier of the place
        href:
          type: string
          description: Unique reference of the place
        city:
          type: string
          description: City that the address is in
        country:
          type: string
          description: Country that the address is in
        locality:
          type: string
          description: An area of defined or undefined boundaries within a local authority or other legislatively defined area, usually rural or semi rural in nature. [ANZLIC-STREET], or a suburb, a bounded locality within a city, town or shire principally of urban character [ANZLICSTREET]
        name:
          type: string
          description: A user-friendly name for the place, such as [Paris Store], [London Store], [Main Home]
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
        geographicLocation:
          type: object
          description: A GeographicLocation is a pure-virtual super-class to the GeoJSON-aligned geometries of Point (addresses and locations), MultiPoint, LineString (streets, highways and boundaries), MultiLineString and Polygon (countries, provinces, tracts of land). Use the @type attribute to specify which of these is being specified by the geometry attribute.
          required:
          - '@type'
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
              description: The name of the GeoJSON structure used in the geometry attribute
            '@referredType':
              type: string
              description: The actual type of the target instance when needed for disambiguation.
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
    legalId:
      type: array
      items:
        type: object
        description: Represents our registration of information used as proof of identity by an individual (passport, national identity card, drivers license, social security number, birth certificate)
        properties:
          identificationId:
            type: string
            description: Identifier
          identificationType:
            type: string
            description: Identification type (passport, national identity card, drivers license, social security number, birth certificate)
          issuingAuthority:
            type: string
            description: 'Authority which has issued the identifier, such as: social security, town hall'
          issuingDate:
            type: string
            format: date-time
            description: Date at which the identifier was issued
          attachment:
            type: object
            description: An attachment by value or by reference. An attachment complements the description of an element, for example through a document, a video, a picture.
            properties:
              id:
                examples:
                - 4aafacbd-11ff-4dc8-b445-305f2215715f
                type: string
                description: Unique identifier for this particular attachment
              href:
                examples:
                - http://host/Attachment/4aafacbd-11ff-4dc8-b445-305f2215715f
                type: string
                format: uri
                description: URI for this Attachment
              attachmentType:
                examples:
                - video
                type: string
                description: Attachment type such as video, picture
              content:
                type: string
                format: base64
                description: The actual contents of the attachment object, if embedded, encoded as base64
              description:
                examples:
                - Photograph of the Product
                type: string
                description: A narrative text describing the content of the attachment
              mimeType:
                type: string
                description: Attachment mime type such as extension file for video, picture and document
              name:
                type: string
                description: The name of the attachment
              url:
                examples:
                - http://host/Content/4aafacbd-11ff-4dc8-b445-305f2215715f
                type: string
                format: uri
                description: Uniform Resource Locator, is a web page address (a subset of URI)
              size:
                type: object
                description: The size of the attachment.
                properties:
                  amount:
                    default: 1
                    type: number
                    format: float
                    description: Numeric value in a given unit
                  units:
                    type: string
                    description: Unit
              validFor:
                type: object
                description: The period of time for which the attachment is valid
                properties:
                  endDateTime:
                    examples:
                    - '1985-04-12T23:20:50.52Z'
                    type: string
                    format: date-time
                    description: End of the time period, using IETC-RFC-3339 format
                  startDateTime:
                    examples:
                    - '1985-04-12T23:20:50.52Z'
                    type: string
                    format: date-time
                    description: Start of the time period, using IETC-RFC-3339 format
              '@baseType':
                type: string
                description: When sub-classing, this defines the super-class
              '@schemaLocation':
                type: string
                format: uri
                description: A URI to a JSON-Schema file that defines additional attributes and relationships
              '@type':
                type: string
                description: When sub-classing, this defines the sub-class Extensible name
              '@referredType':
                type: string
                description: The actual type of the target instance when needed for disambiguation.
          validFor:
            type: object
            description: The period for which the identification information is valid.
            properties:
              endDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: End of the time period, using IETC-RFC-3339 format
              startDateTime:
                examples:
                - '1985-04-12T23:20:50.52Z'
                type: string
                format: date-time
                description: Start of the time period, using IETC-RFC-3339 format
      description: Identification documentation of the contact
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/legalId
    userAssets:
      type: array
      items:
        type: object
        required:
        - entityType
        - id
        properties:
          id:
            examples:
            - f066ffd5-e685-43bc-ad57-bfb7639decb1
            type: string
            description: Unique identifier of referenced entity within the entity/asset pair (customerId, accountId, mobile line number, ...)
          assetType:
            type: string
            description: 'Second level to define the type of managed element for product/service/resource managed entities (e.g.: mobile line subscription, video platform license, mobile equipment, etc). Allows identifying the specific asset within the server referenced. Supported values are implementation and application specific. Other values can be added if those listed are not enough'
          entityType:
            type: string
            description: 'Type of managed entity (e.g.: product, resource, service, customer, account)'
          role:
            examples:
            - owner
            type: string
            description: 'Represents the part played by an individual in relation to being granted a set of entitlements for manageable assets (e.g.: owner, user, viewer, ...)'
          entitlement:
            type: array
            items:
              type: object
              description: An Entitlement defines access levels to operate over a given function that can be included in an asset.
              properties:
                id:
                  type: string
                  description: Identifier of the entitlement.
                action:
                  type: string
                  description: Level of access granted as part of the permission.
                function:
                  type: string
                  description: Specific function that can be managed over a given asset.
            description: information about individual entitlements to define access levels to operate over different functions that can be defined in an asset
      description: List of additional profile information
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF691_FederatedIdentity/blob/a3aefdac28a013ac1bb2d7872ec92b0b513e99f2/TMF691-FederatedIdentity-v4.0.0.swagger.json#/definitions/Userinfo/properties/userAssets
  type: object
  description: Userinfo (TM Forum TMF691 Federated ID 4.0, Swagger definition Userinfo; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - name
  - sub
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Userinfo/schema.json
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

#### Userinfo NGSI-v2 key-values Example

Here is an example of a Userinfo in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Userinfo:76d6a3ba-0000-4000-8000-0bec1b857057",
  "type": "Userinfo",
  "birthdate": "1990-01-01",
  "email": "contact@example.com",
  "email_verified": true,
  "family_name": "Doe",
  "given_name": "Jane",
  "locale": "en",
  "name": "Jane Doe",
  "phone_number": "+44 7700 900103",
  "phone_number_verified": true,
  "preferred_username": "jdoe",
  "profile": "https://example.com/janeDoe",
  "sub": "a066ffd5-f685-43bc-ad57-bfb7639decb0",
  "website": "https://example.com",
  "zoneinfo": "America/Los_Angeles",
  "source": "Synthetic example generated from the TMF691 Federated ID 4.0 Swagger schema (the specification has no example payload for Userinfo); values are placeholders, not real data."
}
```

</details>

#### Userinfo NGSI-v2 normalized Example

Here is an example of a Userinfo in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Userinfo:76d6a3ba-0000-4000-8000-0bec1b857057",
  "type": "Userinfo",
  "birthdate": {
    "type": "Text",
    "value": "1990-01-01"
  },
  "email": {
    "type": "Text",
    "value": "contact@example.com"
  },
  "email_verified": {
    "type": "Boolean",
    "value": true
  },
  "family_name": {
    "type": "Text",
    "value": "Doe"
  },
  "given_name": {
    "type": "Text",
    "value": "Jane"
  },
  "locale": {
    "type": "Text",
    "value": "en"
  },
  "name": {
    "type": "Text",
    "value": "Jane Doe"
  },
  "phone_number": {
    "type": "Text",
    "value": "+44 7700 900103"
  },
  "phone_number_verified": {
    "type": "Boolean",
    "value": true
  },
  "preferred_username": {
    "type": "Text",
    "value": "jdoe"
  },
  "profile": {
    "type": "URL",
    "value": "https://example.com/janeDoe"
  },
  "sub": {
    "type": "Text",
    "value": "a066ffd5-f685-43bc-ad57-bfb7639decb0"
  },
  "website": {
    "type": "URL",
    "value": "https://example.com"
  },
  "zoneinfo": {
    "type": "Text",
    "value": "America/Los_Angeles"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example generated from the TMF691 Federated ID 4.0 Swagger schema (the specification has no example payload for Userinfo); values are placeholders, not real data."
  }
}
```

</details>

#### Userinfo NGSI-LD key-values Example

Here is an example of a Userinfo in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Userinfo:76d6a3ba-0000-4000-8000-0bec1b857057",
  "type": "Userinfo",
  "birthdate": "1990-01-01",
  "email": "contact@example.com",
  "email_verified": true,
  "family_name": "Doe",
  "given_name": "Jane",
  "locale": "en",
  "name": "Jane Doe",
  "phone_number": "+44 7700 900103",
  "phone_number_verified": true,
  "preferred_username": "jdoe",
  "profile": "https://example.com/janeDoe",
  "sub": "a066ffd5-f685-43bc-ad57-bfb7639decb0",
  "website": "https://example.com",
  "zoneinfo": "America/Los_Angeles",
  "source": "Synthetic example generated from the TMF691 Federated ID 4.0 Swagger schema (the specification has no example payload for Userinfo); values are placeholders, not real data.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Userinfo/context.jsonld"
  ]
}
```

</details>

#### Userinfo NGSI-LD normalized Example

Here is an example of a Userinfo in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Userinfo:76d6a3ba-0000-4000-8000-0bec1b857057",
  "type": "Userinfo",
  "birthdate": {
    "type": "Property",
    "value": "1990-01-01"
  },
  "email": {
    "type": "Property",
    "value": "contact@example.com"
  },
  "email_verified": {
    "type": "Property",
    "value": true
  },
  "family_name": {
    "type": "Property",
    "value": "Doe"
  },
  "given_name": {
    "type": "Property",
    "value": "Jane"
  },
  "locale": {
    "type": "Property",
    "value": "en"
  },
  "name": {
    "type": "Property",
    "value": "Jane Doe"
  },
  "phone_number": {
    "type": "Property",
    "value": "+44 7700 900103"
  },
  "phone_number_verified": {
    "type": "Property",
    "value": true
  },
  "preferred_username": {
    "type": "Property",
    "value": "jdoe"
  },
  "profile": {
    "type": "Property",
    "value": "https://example.com/janeDoe"
  },
  "sub": {
    "type": "Property",
    "value": "a066ffd5-f685-43bc-ad57-bfb7639decb0"
  },
  "website": {
    "type": "Property",
    "value": "https://example.com"
  },
  "zoneinfo": {
    "type": "Property",
    "value": "America/Los_Angeles"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example generated from the TMF691 Federated ID 4.0 Swagger schema (the specification has no example payload for Userinfo); values are placeholders, not real data."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/Userinfo/context.jsonld"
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
