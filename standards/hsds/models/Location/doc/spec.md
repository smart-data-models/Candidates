<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Location
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The locations where organizations operate. Locations may be virtual, and one organization may have many locations. (Human Services Data Specification 3.3.1, object 'location': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json. Field names are kept verbatim (snake_case) except 'id' -&gt; 'hsdsId'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Location:&lt;HSDS id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Location'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hsdsId[uuid]`: The identifier of the location. Each location must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/id)
- `location_type[string]`: The type of location, which may be either `physical`, `postal`, or `virtual`. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/location_type](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/location_type)
- `url[uri]`: If location_type is virtual, then this field represents the URL of a virtual location. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/url](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/url)
- `organization_id[uri]`: The organization identifier for a location. This is the organization that is responsible for maintaining information about this location. The identifier of the organization should be given here. Details of the services the organization delivers at this location should be provided in the services_at_location table. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/organization_id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/organization_id)
- `name[string]`: The name of the location. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/name)
- `alternate_name[string]`: An (optional) alternative name of the location. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/alternate_name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/alternate_name)
- `description[string]`: A free text description of the location. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/description](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/description)
- `transportation[string]`: A free text description of the access to public or private transportation to and from the location. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/transportation](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/transportation)
- `latitude[number]`: The latitude of the location expressed in decimal degrees in WGS84 datum. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/latitude](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/latitude)
- `longitude[number]`: The longitude of the location expressed in decimal degrees in WGS84 datum. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/longitude](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/longitude)
- `external_identifier[string]`: A third party identifier for the location, which can be drawn from other services e.g. UK UPRN. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/external_identifier](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/external_identifier)
- `external_identifier_type[string]`: The scheme used for the location's external_identifier e.g. UK UPRN. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/external_identifier_type](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/external_identifier_type)
- `languages[array]`: The languages that are spoken at locations or services. This does not include languages which can only be used with interpretation. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/languages](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/languages)
- `addresses[array]`: The addresses of locations where organizations operate. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/addresses](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/addresses)
- `contacts[array]`: The details of the named contacts for services and organizations. Note that in the HSDS data package format, if an individual is the contact for multiple services, their details may be duplicated multiple times in this table, each time with a new identifier, and with the rows containing different service ids. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/contacts](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/contacts)
- `accessibility[array]`: The details of the arrangements for access to locations for people who have disabilities. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/accessibility](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/accessibility)
- `phones[array]`: The details of the telephone numbers used to contact organizations, services, and locations. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/phones](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/phones)
- `schedules[array]`: The details of when a service or location is open. Entries are RFC 5545 RRULES. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/schedules](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/schedules)
- `attributes[array]`: A link between a service and one or more classifications that describe the nature of the service provided. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/attributes](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/attributes)
- `metadata[array]`: The metadata table contains a record of the changes that have been made to the data in order to maintain provenance information. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/metadata](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/metadata)
- `location[object]`: Geojson reference to the item. Not an HSDS field (Smart Data Models addition): a GeoJSON Point [longitude, latitude] built from the HSDS latitude/longitude (WGS84 decimal degrees) of the location, so that NGSI-LD geo-queries work. The HSDS latitude and longitude fields are kept unchanged.
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hsdsId`
- `id`
- `location_type`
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
Location:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Location:<HSDS id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Location
      description: NGSI-LD Entity type. It must be equal to 'Location'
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
    hsdsId:
      type: string
      description: The identifier of the location. Each location must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/id
      format: uuid
    location_type:
      type: string
      description: The type of location, which may be either `physical`, `postal`, or `virtual`.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/location_type
      enum:
      - physical
      - postal
      - virtual
    url:
      type: string
      description: If location_type is virtual, then this field represents the URL of a virtual location.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/url
      format: uri
    organization_id:
      type: string
      format: uri
      description: The organization identifier for a location. This is the organization that is responsible for maintaining information about this location. The identifier of the organization should be given here. Details of the services the organization delivers at this location should be provided in the services_at_location table. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/organization_id
    name:
      type: string
      description: The name of the location.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/name
    alternate_name:
      type: string
      description: An (optional) alternative name of the location.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/alternate_name
    description:
      type: string
      description: A free text description of the location.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/description
    transportation:
      type: string
      description: A free text description of the access to public or private transportation to and from the location.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/transportation
    latitude:
      type: number
      description: The latitude of the location expressed in decimal degrees in WGS84 datum.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/latitude
    longitude:
      type: number
      description: The longitude of the location expressed in decimal degrees in WGS84 datum.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/longitude
    external_identifier:
      type: string
      description: A third party identifier for the location, which can be drawn from other services e.g. UK UPRN.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/external_identifier
    external_identifier_type:
      type: string
      description: The scheme used for the location's external_identifier e.g. UK UPRN.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/external_identifier_type
    languages:
      type: array
      description: The languages that are spoken at locations or services. This does not include languages which can only be used with interpretation.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/languages
      items:
        title: language
        description: 'The languages that are spoken at locations or services. This does not include languages which can only be used with interpretation. (HSDS object ''language'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/language.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the language. Each entry must have a unique identifier.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the service for which the entry describes the languages in which services are delivered.
            format: uuid
          location_id:
            type: string
            title: Location Identifier
            description: The identifier of the location for which the entry describes the languages in which services are delivered.
            format: uuid
          phone_id:
            type: string
            title: Phone Identifier
            format: uuid
            description: The identifier of the phone for which the entry describes the languages in which services delivered.
          name:
            type: string
            title: Name
            description: The name of the language in which the service is delivered.
          code:
            type: string
            title: Code
            description: The ISO 639-1 or ISO 639-3 code for the language.
          note:
            type: string
            title: Note
            description: A free text description of any additional context or services provided for this language.
          attributes:
            type: array
            title: Attributes
            description: A link between a service and one or more classifications that describe the nature of the service provided.
            items:
              title: attribute
              description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                  format: uuid
                link_id:
                  type: string
                  title: Link Identifier
                  description: The identifier of the entity to which this taxonomy term applies.
                  format: uuid
                taxonomy_term_id:
                  type: string
                  title: Taxonomy Term Identifier
                  description: The identifier of this taxonomy term from the taxonomy table.
                  format: uuid
                link_type:
                  type: string
                  title: Link Type
                  description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                link_entity:
                  type: string
                  title: Link Entity
                  description: The table of the Link Identifier.
                value:
                  type: string
                  title: Value
                  description: The value (if any) of an attribute.
                taxonomy_term:
                  title: Taxonomy Term
                  description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                      format: uuid
                    code:
                      type: string
                      title: Code
                      description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
                    name:
                      type: string
                      title: Name
                      description: The taxonomy term itself.
                    description:
                      type: string
                      title: Description
                      description: A free text description of the term.
                    parent_id:
                      type: string
                      title: Parent Identifier
                      description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                      format: uuid
                    taxonomy:
                      type: string
                      title: Taxonomy
                      description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
                    taxonomy_detail:
                      title: Taxonomy
                      description: Taxonomies from which taxonomy terms are taken
                      $ref: '#/$defs/taxonomy'
                    language:
                      type: string
                      title: Language
                      description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
                    taxonomy_id:
                      type: string
                      title: Taxonomy Identifier
                      description: The identifier of the taxonomy containing the term.
                      format: uuid
                    term_uri:
                      type: string
                      title: Term URI
                      description: URI of the term.
                      format: uri
                    metadata:
                      type: array
                      title: Metadata
                      description: A record of the changes that have been made to the data in order to maintain provenance information.
                      items: {}
                  required:
                  - id
                  - name
                  - description
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
                label:
                  type: string
                  title: Label
                  description: A free text label of the attribute.
              required:
              - id
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
        required:
        - id
    addresses:
      type: array
      description: The addresses of locations where organizations operate.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/addresses
      items:
        title: address
        description: 'The addresses of locations where organizations operate. (HSDS object ''address'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/address.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier of the postal address. Each postal address must have a unique identifier.
            format: uuid
          location_id:
            type: string
            title: Location Identifier
            description: The identifier of the location for this postal address.
            format: uuid
          attention:
            type: string
            title: Attention
            description: The name of the person or entity whose attention should be sought at the location. These are often included as a care of component of an address.
          address_1:
            type: string
            title: Address line 1
            description: The first line(s) of the address, including office, building number and street.
          address_2:
            type: string
            title: Address line 2
            description: A second (additional) line of address information.
          city:
            type: string
            title: City
            description: The city in which the address is located.
          region:
            type: string
            title: Region
            description: The region in which the address is located (optional).
          state_province:
            type: string
            title: State Or Province
            description: The state or province in which the address is located.
          postal_code:
            type: string
            title: Postal Code
            description: The postal code for the address.
          country:
            type: string
            title: Country
            description: The country in which the address is located. This should be given as an ISO 3361-1 country code (two letter abbreviation).
          address_type:
            type: string
            title: Address Type
            description: The type of address which may be `physical`, `postal`, or `virtual`.
            enum:
            - physical
            - postal
            - virtual
          attributes:
            type: array
            title: Attributes
            description: A link between a service and one or more classifications that describe the nature of the service provided.
            items:
              title: attribute
              description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                  format: uuid
                link_id:
                  type: string
                  title: Link Identifier
                  description: The identifier of the entity to which this taxonomy term applies.
                  format: uuid
                taxonomy_term_id:
                  type: string
                  title: Taxonomy Term Identifier
                  description: The identifier of this taxonomy term from the taxonomy table.
                  format: uuid
                link_type:
                  type: string
                  title: Link Type
                  description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                link_entity:
                  type: string
                  title: Link Entity
                  description: The table of the Link Identifier.
                value:
                  type: string
                  title: Value
                  description: The value (if any) of an attribute.
                taxonomy_term:
                  title: Taxonomy Term
                  description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                      format: uuid
                    code:
                      type: string
                      title: Code
                      description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
                    name:
                      type: string
                      title: Name
                      description: The taxonomy term itself.
                    description:
                      type: string
                      title: Description
                      description: A free text description of the term.
                    parent_id:
                      type: string
                      title: Parent Identifier
                      description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                      format: uuid
                    taxonomy:
                      type: string
                      title: Taxonomy
                      description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
                    taxonomy_detail:
                      title: Taxonomy
                      description: Taxonomies from which taxonomy terms are taken
                      $ref: '#/$defs/taxonomy'
                    language:
                      type: string
                      title: Language
                      description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
                    taxonomy_id:
                      type: string
                      title: Taxonomy Identifier
                      description: The identifier of the taxonomy containing the term.
                      format: uuid
                    term_uri:
                      type: string
                      title: Term URI
                      description: URI of the term.
                      format: uri
                    metadata:
                      type: array
                      title: Metadata
                      description: A record of the changes that have been made to the data in order to maintain provenance information.
                      items: {}
                  required:
                  - id
                  - name
                  - description
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
                label:
                  type: string
                  title: Label
                  description: A free text label of the attribute.
              required:
              - id
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
        required:
        - id
        - address_1
        - city
        - state_province
        - postal_code
        - country
        - address_type
    contacts:
      type: array
      description: The details of the named contacts for services and organizations. Note that in the HSDS data package format, if an individual is the contact for multiple services, their details may be duplicated multiple times in this table, each time with a new identifier, and with the rows containing different service ids.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/contacts
      items:
        title: contact
        description: 'The details of the named contacts for services and organizations. (HSDS object ''contact'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/contact.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the contact. Each contact must have a unique identifier.
            format: uuid
          organization_id:
            type: string
            title: Organization Identifier
            description: The identifier of the organization for which this is a contact.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the service for which this is a contact.
            format: uuid
          service_at_location_id:
            type: string
            title: Service At Location Identifier
            format: uuid
            description: The identifier of the ‘service at location’ entry, when this contact is specific to a service in a particular location.
          location_id:
            type: string
            title: Location Identifier
            format: uuid
            description: The identifier for the location of the contact.
          name:
            type: string
            title: Name
            description: The name of the contact.
          title:
            type: string
            title: Title
            description: The job title of the contact.
          department:
            type: string
            title: Department
            description: The department that the contact is a part of.
          email:
            type: string
            title: Email
            description: The email address of the contact.
            format: email
          phones:
            type: array
            title: Phones
            description: The details of the telephone numbers used to contact organizations, services, and locations.
            items:
              title: phone
              description: 'The details of the telephone numbers used to contact organizations, services, and locations. (HSDS object ''phone'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/phone.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for the phone number. Each entry must have a unique identifier.
                  format: uuid
                location_id:
                  type: string
                  title: Location Identifier
                  description: The identifier of the location where this phone number is located.
                  format: uuid
                service_id:
                  type: string
                  title: Service Identifier
                  description: The identifier of the service for which this is the phone number.
                  format: uuid
                organization_id:
                  type: string
                  title: Organization Identifier
                  description: The identifier of the organization for which this is the phone number.
                  format: uuid
                contact_id:
                  type: string
                  title: Contact Identifier
                  description: The identifier of the contact for which this is the phone number.
                  format: uuid
                service_at_location_id:
                  type: string
                  title: Service At Location Identifier
                  description: The identifier of the ‘service at location’ table entry, when this phone number is specific to a service in a particular location.
                  format: uuid
                number:
                  type: string
                  title: Number
                  description: The phone number.
                extension:
                  type: number
                  title: Extension
                  description: The extension of the phone number.
                type:
                  type: string
                  title: Type
                  description: Indicates the type of phone service, drawing from the RFC6350 list of types (text (for SMS), voice, fax, cell, video, pager, textphone).
                description:
                  type: string
                  title: Description
                  description: A free text description providing extra information about the phone service
                languages:
                  type: array
                  title: Languages
                  description: The details of the languages that are spoken at locations or services. This does not include languages which can only be used with interpretation.
                  items:
                    title: language
                    description: 'The languages that are spoken at locations or services. This does not include languages which can only be used with interpretation. (HSDS object ''language'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/language.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for the language. Each entry must have a unique identifier.
                        format: uuid
                      service_id:
                        type: string
                        title: Service Identifier
                        description: The identifier of the service for which the entry describes the languages in which services are delivered.
                        format: uuid
                      location_id:
                        type: string
                        title: Location Identifier
                        description: The identifier of the location for which the entry describes the languages in which services are delivered.
                        format: uuid
                      phone_id:
                        type: string
                        title: Phone Identifier
                        format: uuid
                        description: The identifier of the phone for which the entry describes the languages in which services delivered.
                      name:
                        type: string
                        title: Name
                        description: The name of the language in which the service is delivered.
                      code:
                        type: string
                        title: Code
                        description: The ISO 639-1 or ISO 639-3 code for the language.
                      note:
                        type: string
                        title: Note
                        description: A free text description of any additional context or services provided for this language.
                      attributes:
                        type: array
                        title: Attributes
                        description: A link between a service and one or more classifications that describe the nature of the service provided.
                        items:
                          $ref: '#/$defs/attribute'
                      metadata:
                        type: array
                        title: Metadata
                        description: A record of the changes that have been made to the data in order to maintain provenance information.
                        items:
                          $ref: '#/$defs/metadata'
                    required:
                    - id
                attributes:
                  type: array
                  title: Attributes
                  description: A link between a service and one or more classifications that describe the nature of the service provided.
                  items:
                    title: attribute
                    description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                        format: uuid
                      link_id:
                        type: string
                        title: Link Identifier
                        description: The identifier of the entity to which this taxonomy term applies.
                        format: uuid
                      taxonomy_term_id:
                        type: string
                        title: Taxonomy Term Identifier
                        description: The identifier of this taxonomy term from the taxonomy table.
                        format: uuid
                      link_type:
                        type: string
                        title: Link Type
                        description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                      link_entity:
                        type: string
                        title: Link Entity
                        description: The table of the Link Identifier.
                      value:
                        type: string
                        title: Value
                        description: The value (if any) of an attribute.
                      taxonomy_term:
                        title: Taxonomy Term
                        description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                        $ref: '#/$defs/taxonomy_term'
                      metadata:
                        type: array
                        title: Metadata
                        description: A record of the changes that have been made to the data in order to maintain provenance information.
                        items:
                          $ref: '#/$defs/metadata'
                      label:
                        type: string
                        title: Label
                        description: A free text label of the attribute.
                    required:
                    - id
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
              required:
              - id
              - number
          attributes:
            type: array
            title: Attributes
            description: A link between a service and one or more classifications that describe the nature of the service provided.
            items:
              title: attribute
              description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                  format: uuid
                link_id:
                  type: string
                  title: Link Identifier
                  description: The identifier of the entity to which this taxonomy term applies.
                  format: uuid
                taxonomy_term_id:
                  type: string
                  title: Taxonomy Term Identifier
                  description: The identifier of this taxonomy term from the taxonomy table.
                  format: uuid
                link_type:
                  type: string
                  title: Link Type
                  description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                link_entity:
                  type: string
                  title: Link Entity
                  description: The table of the Link Identifier.
                value:
                  type: string
                  title: Value
                  description: The value (if any) of an attribute.
                taxonomy_term:
                  title: Taxonomy Term
                  description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                      format: uuid
                    code:
                      type: string
                      title: Code
                      description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
                    name:
                      type: string
                      title: Name
                      description: The taxonomy term itself.
                    description:
                      type: string
                      title: Description
                      description: A free text description of the term.
                    parent_id:
                      type: string
                      title: Parent Identifier
                      description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                      format: uuid
                    taxonomy:
                      type: string
                      title: Taxonomy
                      description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
                    taxonomy_detail:
                      title: Taxonomy
                      description: Taxonomies from which taxonomy terms are taken
                      $ref: '#/$defs/taxonomy'
                    language:
                      type: string
                      title: Language
                      description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
                    taxonomy_id:
                      type: string
                      title: Taxonomy Identifier
                      description: The identifier of the taxonomy containing the term.
                      format: uuid
                    term_uri:
                      type: string
                      title: Term URI
                      description: URI of the term.
                      format: uri
                    metadata:
                      type: array
                      title: Metadata
                      description: A record of the changes that have been made to the data in order to maintain provenance information.
                      items: {}
                  required:
                  - id
                  - name
                  - description
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
                label:
                  type: string
                  title: Label
                  description: A free text label of the attribute.
              required:
              - id
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
        required:
        - id
    accessibility:
      type: array
      description: The details of the arrangements for access to locations for people who have disabilities
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/accessibility
      items:
        title: accessibility
        description: 'The details of the arrangements for access to locations for people who have disabilities. (HSDS object ''accessibility'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/accessibility.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for this accessibility information. Each entry must have a unique identifier.
            format: uuid
          location_id:
            type: string
            title: Location Identifier
            description: The identifier for the location of the accessibility provision.
            format: uuid
          description:
            type: string
            title: Description
            description: A free text description of the assistance or infrastructure that facilitates access to clients with disabilities.
          details:
            type: string
            title: Details
            description: Any further details relating to the relevant accessibility arrangements at this location.
          url:
            type: string
            title: URL
            description: The URL of a page giving more information about the accessibility of the location.
            format: uri
          attributes:
            type: array
            title: Attributes
            description: A link between a service and one or more classifications that describe the nature of the service provided.
            items:
              title: attribute
              description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                  format: uuid
                link_id:
                  type: string
                  title: Link Identifier
                  description: The identifier of the entity to which this taxonomy term applies.
                  format: uuid
                taxonomy_term_id:
                  type: string
                  title: Taxonomy Term Identifier
                  description: The identifier of this taxonomy term from the taxonomy table.
                  format: uuid
                link_type:
                  type: string
                  title: Link Type
                  description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                link_entity:
                  type: string
                  title: Link Entity
                  description: The table of the Link Identifier.
                value:
                  type: string
                  title: Value
                  description: The value (if any) of an attribute.
                taxonomy_term:
                  title: Taxonomy Term
                  description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                      format: uuid
                    code:
                      type: string
                      title: Code
                      description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
                    name:
                      type: string
                      title: Name
                      description: The taxonomy term itself.
                    description:
                      type: string
                      title: Description
                      description: A free text description of the term.
                    parent_id:
                      type: string
                      title: Parent Identifier
                      description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                      format: uuid
                    taxonomy:
                      type: string
                      title: Taxonomy
                      description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
                    taxonomy_detail:
                      title: Taxonomy
                      description: Taxonomies from which taxonomy terms are taken
                      $ref: '#/$defs/taxonomy'
                    language:
                      type: string
                      title: Language
                      description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
                    taxonomy_id:
                      type: string
                      title: Taxonomy Identifier
                      description: The identifier of the taxonomy containing the term.
                      format: uuid
                    term_uri:
                      type: string
                      title: Term URI
                      description: URI of the term.
                      format: uri
                    metadata:
                      type: array
                      title: Metadata
                      description: A record of the changes that have been made to the data in order to maintain provenance information.
                      items: {}
                  required:
                  - id
                  - name
                  - description
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
                label:
                  type: string
                  title: Label
                  description: A free text label of the attribute.
              required:
              - id
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
        required:
        - id
    phones:
      type: array
      description: The details of the telephone numbers used to contact organizations, services, and locations.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/phones
      items:
        title: phone
        description: 'The details of the telephone numbers used to contact organizations, services, and locations. (HSDS object ''phone'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/phone.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the phone number. Each entry must have a unique identifier.
            format: uuid
          location_id:
            type: string
            title: Location Identifier
            description: The identifier of the location where this phone number is located.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the service for which this is the phone number.
            format: uuid
          organization_id:
            type: string
            title: Organization Identifier
            description: The identifier of the organization for which this is the phone number.
            format: uuid
          contact_id:
            type: string
            title: Contact Identifier
            description: The identifier of the contact for which this is the phone number.
            format: uuid
          service_at_location_id:
            type: string
            title: Service At Location Identifier
            description: The identifier of the ‘service at location’ table entry, when this phone number is specific to a service in a particular location.
            format: uuid
          number:
            type: string
            title: Number
            description: The phone number.
          extension:
            type: number
            title: Extension
            description: The extension of the phone number.
          type:
            type: string
            title: Type
            description: Indicates the type of phone service, drawing from the RFC6350 list of types (text (for SMS), voice, fax, cell, video, pager, textphone).
          description:
            type: string
            title: Description
            description: A free text description providing extra information about the phone service
          languages:
            type: array
            title: Languages
            description: The details of the languages that are spoken at locations or services. This does not include languages which can only be used with interpretation.
            items:
              title: language
              description: 'The languages that are spoken at locations or services. This does not include languages which can only be used with interpretation. (HSDS object ''language'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/language.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for the language. Each entry must have a unique identifier.
                  format: uuid
                service_id:
                  type: string
                  title: Service Identifier
                  description: The identifier of the service for which the entry describes the languages in which services are delivered.
                  format: uuid
                location_id:
                  type: string
                  title: Location Identifier
                  description: The identifier of the location for which the entry describes the languages in which services are delivered.
                  format: uuid
                phone_id:
                  type: string
                  title: Phone Identifier
                  format: uuid
                  description: The identifier of the phone for which the entry describes the languages in which services delivered.
                name:
                  type: string
                  title: Name
                  description: The name of the language in which the service is delivered.
                code:
                  type: string
                  title: Code
                  description: The ISO 639-1 or ISO 639-3 code for the language.
                note:
                  type: string
                  title: Note
                  description: A free text description of any additional context or services provided for this language.
                attributes:
                  type: array
                  title: Attributes
                  description: A link between a service and one or more classifications that describe the nature of the service provided.
                  items:
                    title: attribute
                    description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                        format: uuid
                      link_id:
                        type: string
                        title: Link Identifier
                        description: The identifier of the entity to which this taxonomy term applies.
                        format: uuid
                      taxonomy_term_id:
                        type: string
                        title: Taxonomy Term Identifier
                        description: The identifier of this taxonomy term from the taxonomy table.
                        format: uuid
                      link_type:
                        type: string
                        title: Link Type
                        description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                      link_entity:
                        type: string
                        title: Link Entity
                        description: The table of the Link Identifier.
                      value:
                        type: string
                        title: Value
                        description: The value (if any) of an attribute.
                      taxonomy_term:
                        title: Taxonomy Term
                        description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                        $ref: '#/$defs/taxonomy_term'
                      metadata:
                        type: array
                        title: Metadata
                        description: A record of the changes that have been made to the data in order to maintain provenance information.
                        items:
                          $ref: '#/$defs/metadata'
                      label:
                        type: string
                        title: Label
                        description: A free text label of the attribute.
                    required:
                    - id
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
              required:
              - id
          attributes:
            type: array
            title: Attributes
            description: A link between a service and one or more classifications that describe the nature of the service provided.
            items:
              title: attribute
              description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                  format: uuid
                link_id:
                  type: string
                  title: Link Identifier
                  description: The identifier of the entity to which this taxonomy term applies.
                  format: uuid
                taxonomy_term_id:
                  type: string
                  title: Taxonomy Term Identifier
                  description: The identifier of this taxonomy term from the taxonomy table.
                  format: uuid
                link_type:
                  type: string
                  title: Link Type
                  description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                link_entity:
                  type: string
                  title: Link Entity
                  description: The table of the Link Identifier.
                value:
                  type: string
                  title: Value
                  description: The value (if any) of an attribute.
                taxonomy_term:
                  title: Taxonomy Term
                  description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                      format: uuid
                    code:
                      type: string
                      title: Code
                      description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
                    name:
                      type: string
                      title: Name
                      description: The taxonomy term itself.
                    description:
                      type: string
                      title: Description
                      description: A free text description of the term.
                    parent_id:
                      type: string
                      title: Parent Identifier
                      description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                      format: uuid
                    taxonomy:
                      type: string
                      title: Taxonomy
                      description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
                    taxonomy_detail:
                      title: Taxonomy
                      description: Taxonomies from which taxonomy terms are taken
                      $ref: '#/$defs/taxonomy'
                    language:
                      type: string
                      title: Language
                      description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
                    taxonomy_id:
                      type: string
                      title: Taxonomy Identifier
                      description: The identifier of the taxonomy containing the term.
                      format: uuid
                    term_uri:
                      type: string
                      title: Term URI
                      description: URI of the term.
                      format: uri
                    metadata:
                      type: array
                      title: Metadata
                      description: A record of the changes that have been made to the data in order to maintain provenance information.
                      items: {}
                  required:
                  - id
                  - name
                  - description
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
                label:
                  type: string
                  title: Label
                  description: A free text label of the attribute.
              required:
              - id
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
        required:
        - id
        - number
    schedules:
      type: array
      description: The details of when a service or location is open. Entries are RFC 5545 RRULES.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/schedules
      items:
        title: schedule
        description: 'The details of when a service or location is open. Entries are RFC 5545 RRULES. (HSDS object ''schedule'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/schedule.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the schedule. Each entry must have a unique identifier.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the service for which this is the regular schedule
            format: uuid
          location_id:
            type: string
            title: Location Identifier
            description: The identifier of the location for which this is the regular schedule
            format: uuid
          service_at_location_id:
            type: string
            title: Service At Location Identifier
            description: The identifier of the ‘service at location’ table entry, when this schedule is specific to a service in a particular location.
            format: uuid
          valid_from:
            type: string
            title: Valid From
            description: 'The date from which the schedule information is valid. It must be in the ISO 8601 format of YYYY-MM-DD, (HSDS tabular type: date.)'
          valid_to:
            type: string
            title: Valid To
            description: 'The last date on which the schedule information is valid. It must be in the ISO 8601 format of YYYY-MM-DD. (HSDS tabular type: date.)'
          dtstart:
            type: string
            title: Date Start
            description: 'iCal - The date of the first event is the schedule. Necessary when using the ‘interval’ feature, optional otherwise. (HSDS tabular type: date.)'
          timezone:
            type: number
            title: Timezone
            description: The timezone that all dates are expressed as, expressed as a UTC offset. Dates are assumed to be UTC otherwise.
          until:
            type: string
            title: Until
            description: 'iCal - The date of the last occurrence of the recurring event. (HSDS tabular type: date.)'
          count:
            type: number
            title: Count
            description: iCal - The number of times that the event occurs. Use this instead of ‘until’, if appropriate.
          wkst:
            type: string
            title: Week Start
            description: 'iCal - The two-letter code for the day on which the week starts: `MO`, `TU`, `WE`, `TH`, `FR`, `FR`, `SA`, `SU`'
            enum:
            - MO
            - TU
            - WE
            - TH
            - FR
            - SA
            - SU
          freq:
            type: string
            title: Frequency
            description: iCal - How often the frequency repeats. Values can be `WEEKLY` or `MONTHLY`
            enum:
            - WEEKLY
            - MONTHLY
          interval:
            type: number
            title: Interval
            description: iCal - How often the frequency repeats. For example, and Interval of 2 for a WEEKLY Frequency would represent fortnightly.
          byday:
            type: string
            title: By Day
            description: iCal - Comma separated days of the week. Where freq is MONTHLY each part can be preceded by a positive or negative integer to represent which occurrence in a month; e.g. 2MO is the second Monday in a month. -1FR is the last Friday
          byweekno:
            type: string
            title: By Week Number
            description: iCal - Comma separated numeric weeks of the year, where freq is WEEKLY. Can be negative to represent weeks before the end of the year; e.g. -5 is the 5th to last week in a year.
          bymonthday:
            type: string
            title: By Month Day
            description: iCal - Comma separated numeric days of the month, where frequency is MONTHLY. Can be negative to represent days before the end of the month; e.g. -5 is the 5th to last day in a month.
          byyearday:
            type: string
            title: By Year Day
            description: iCal - Comma separated numeric days of the month, where frequency is YEARLY. Can be negative to represent days before the end of the year; e.g. -1 is the last day in a year.
          description:
            type: string
            title: Description
            description: A free text description of the availability of the service.
          opens_at:
            type: string
            title: Opens At
            description: 'The time when a service or location opens. This should use HH:MM format and should include timezone information, either adding the suffix ‘Z’ when the date is in UTC, or including an offset from UTC (e.g. 09:00-05:00 for 9am EST.) (HSDS tabular type: time.)'
          closes_at:
            type: string
            title: Closes At
            description: 'The time when a service or location closes. This should use HH:MM format and should include timezone information, either adding the suffix ‘Z’ when the date is in UTC, or including an offset from UTC (e.g. 09:00-05:00 for 9am EST.). (HSDS tabular type: time.)'
          schedule_link:
            type: string
            title: Schedule Link
            description: URL of a link for the schedule which may show each individual session and may provide a booking facility.
            format: uri
          attending_type:
            type: string
            title: Attending Type
            description: A free text description of how to attend this service.
          notes:
            type: string
            title: Notes
            description: Free text notes on the schedule.
          group:
            type: string
            title: Group
            description: A string label acting as a group identifier, allowing different schedules to be grouped together. For example, two schedules with the group `regular-hours` would be grouped separately from two schedules with the label `holiday-schedule`. The value of this field does not need to be readable or meaningful to humans, but it is recommended to make it so.
          attributes:
            type: array
            title: Attributes
            description: A link between a service and one or more classifications that describe the nature of the service provided.
            items:
              title: attribute
              description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
                  format: uuid
                link_id:
                  type: string
                  title: Link Identifier
                  description: The identifier of the entity to which this taxonomy term applies.
                  format: uuid
                taxonomy_term_id:
                  type: string
                  title: Taxonomy Term Identifier
                  description: The identifier of this taxonomy term from the taxonomy table.
                  format: uuid
                link_type:
                  type: string
                  title: Link Type
                  description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
                link_entity:
                  type: string
                  title: Link Entity
                  description: The table of the Link Identifier.
                value:
                  type: string
                  title: Value
                  description: The value (if any) of an attribute.
                taxonomy_term:
                  title: Taxonomy Term
                  description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                      format: uuid
                    code:
                      type: string
                      title: Code
                      description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
                    name:
                      type: string
                      title: Name
                      description: The taxonomy term itself.
                    description:
                      type: string
                      title: Description
                      description: A free text description of the term.
                    parent_id:
                      type: string
                      title: Parent Identifier
                      description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                      format: uuid
                    taxonomy:
                      type: string
                      title: Taxonomy
                      description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
                    taxonomy_detail:
                      title: Taxonomy
                      description: Taxonomies from which taxonomy terms are taken
                      $ref: '#/$defs/taxonomy'
                    language:
                      type: string
                      title: Language
                      description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
                    taxonomy_id:
                      type: string
                      title: Taxonomy Identifier
                      description: The identifier of the taxonomy containing the term.
                      format: uuid
                    term_uri:
                      type: string
                      title: Term URI
                      description: URI of the term.
                      format: uri
                    metadata:
                      type: array
                      title: Metadata
                      description: A record of the changes that have been made to the data in order to maintain provenance information.
                      items: {}
                  required:
                  - id
                  - name
                  - description
                metadata:
                  type: array
                  title: Metadata
                  description: A record of the changes that have been made to the data in order to maintain provenance information.
                  items:
                    title: metadata
                    description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                    type: object
                    properties:
                      id:
                        type: string
                        title: Identifier
                        description: The identifier for this metadata. Each entry must have a unique identifier.
                        format: uuid
                      resource_id:
                        type: string
                        title: Resource Identifier
                        description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                        format: uuid
                      resource_type:
                        type: string
                        title: Resource Type
                        description: The type of entity being referenced.
                      last_action_date:
                        type: string
                        title: Last Action Date
                        description: 'The date when data was changed. (HSDS tabular type: date.)'
                      last_action_type:
                        type: string
                        title: Last Action Type
                        description: The kind of change made to the data.
                      field_name:
                        type: string
                        title: Field Name
                        description: The name of field that has been modified.
                      previous_value:
                        type: string
                        title: Previous Value
                        description: The previous value of the field that has been modified.
                      replacement_value:
                        type: string
                        title: Replacement Value
                        description: The new value of the field that has been modified.
                      updated_by:
                        type: string
                        title: Updated By
                        description: The name of the person who modified the field.
                    required:
                    - id
                    - last_action_date
                    - last_action_type
                    - field_name
                    - previous_value
                    - replacement_value
                    - updated_by
                label:
                  type: string
                  title: Label
                  description: A free text label of the attribute.
              required:
              - id
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
        required:
        - id
    attributes:
      type: array
      description: A link between a service and one or more classifications that describe the nature of the service provided.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/attributes
      items:
        title: attribute
        description: 'A link between a service and one or more classifications that describe the nature of the service provided. (HSDS object ''attribute'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/attribute.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier of the attribute entry. Each attribute entry should have a unique identifier.
            format: uuid
          link_id:
            type: string
            title: Link Identifier
            description: The identifier of the entity to which this taxonomy term applies.
            format: uuid
          taxonomy_term_id:
            type: string
            title: Taxonomy Term Identifier
            description: The identifier of this taxonomy term from the taxonomy table.
            format: uuid
          link_type:
            type: string
            title: Link Type
            description: A code taken from an enumerated open codelist to indicate what the taxonomy term describes, e.g. the service eligibility or intended audience.
          link_entity:
            type: string
            title: Link Entity
            description: The table of the Link Identifier.
          value:
            type: string
            title: Value
            description: The value (if any) of an attribute.
          taxonomy_term:
            title: Taxonomy Term
            description: Each service can be categorized according to one or more taxonomy terms. The taxonomy_term object contains a list of taxonomy terms, their names, and, for hierarchical taxonomies, their structure.
            type: object
            properties:
              id:
                type: string
                title: Identifier
                description: The identifier for this taxonomy term. Each taxonomy term must have a unique identifier, within the scope of the dataset.
                format: uuid
              code:
                type: string
                title: Code
                description: The term identfier as used in the taxonomy. This and the taxonomy_id combined define the term.
              name:
                type: string
                title: Name
                description: The taxonomy term itself.
              description:
                type: string
                title: Description
                description: A free text description of the term.
              parent_id:
                type: string
                title: Parent Identifier
                description: If this is a child term in a hierarchical taxonomy, give the identifier of the parent category. For top-level categories, this is not required.
                format: uuid
              taxonomy:
                type: string
                title: Taxonomy
                description: If this is an established taxonomy, a free text description of which taxonomy is in use. If possible, provide a URI.
              taxonomy_detail:
                title: Taxonomy
                description: Taxonomies from which taxonomy terms are taken
                type: object
                properties:
                  id:
                    type: string
                    title: Identifier
                    description: The identifier of the taxonomy. Each entry must have a unique identifier
                    format: uuid
                  name:
                    type: string
                    title: Name
                    description: The name of the taxonomy from which terms are sourced.
                  description:
                    type: string
                    title: Description
                    description: A free text description of the taxonomy.
                  uri:
                    type: string
                    title: URI
                    description: The URI of the taxonomy.
                    format: uri
                  version:
                    type: string
                    title: Version
                    description: The version of the taxonomy.
                  metadata:
                    type: array
                    title: Metadata
                    description: A record of the changes that have been made to the data in order to maintain provenance information.
                    items:
                      $ref: '#/$defs/metadata'
                required:
                - id
                - name
                - description
              language:
                type: string
                title: Language
                description: An ISO 639-1, ISO 639-2, or ISO 639-3 [language code](http://www.loc.gov/standards/iso639-2/php/code_list.php) to represent the language of the term. The three-letter codes from ISO 639-2 and ISO 639-3 provide greater accuracy when describing variants of languages, which may be relevant to particular communities.
              taxonomy_id:
                type: string
                title: Taxonomy Identifier
                description: The identifier of the taxonomy containing the term.
                format: uuid
              term_uri:
                type: string
                title: Term URI
                description: URI of the term.
                format: uri
              metadata:
                type: array
                title: Metadata
                description: A record of the changes that have been made to the data in order to maintain provenance information.
                items:
                  title: metadata
                  description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
                  type: object
                  properties:
                    id:
                      type: string
                      title: Identifier
                      description: The identifier for this metadata. Each entry must have a unique identifier.
                      format: uuid
                    resource_id:
                      type: string
                      title: Resource Identifier
                      description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                      format: uuid
                    resource_type:
                      type: string
                      title: Resource Type
                      description: The type of entity being referenced.
                    last_action_date:
                      type: string
                      title: Last Action Date
                      description: 'The date when data was changed. (HSDS tabular type: date.)'
                    last_action_type:
                      type: string
                      title: Last Action Type
                      description: The kind of change made to the data.
                    field_name:
                      type: string
                      title: Field Name
                      description: The name of field that has been modified.
                    previous_value:
                      type: string
                      title: Previous Value
                      description: The previous value of the field that has been modified.
                    replacement_value:
                      type: string
                      title: Replacement Value
                      description: The new value of the field that has been modified.
                    updated_by:
                      type: string
                      title: Updated By
                      description: The name of the person who modified the field.
                  required:
                  - id
                  - last_action_date
                  - last_action_type
                  - field_name
                  - previous_value
                  - replacement_value
                  - updated_by
            required:
            - id
            - name
            - description
          metadata:
            type: array
            title: Metadata
            description: A record of the changes that have been made to the data in order to maintain provenance information.
            items:
              title: metadata
              description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
              type: object
              properties:
                id:
                  type: string
                  title: Identifier
                  description: The identifier for this metadata. Each entry must have a unique identifier.
                  format: uuid
                resource_id:
                  type: string
                  title: Resource Identifier
                  description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
                  format: uuid
                resource_type:
                  type: string
                  title: Resource Type
                  description: The type of entity being referenced.
                last_action_date:
                  type: string
                  title: Last Action Date
                  description: 'The date when data was changed. (HSDS tabular type: date.)'
                last_action_type:
                  type: string
                  title: Last Action Type
                  description: The kind of change made to the data.
                field_name:
                  type: string
                  title: Field Name
                  description: The name of field that has been modified.
                previous_value:
                  type: string
                  title: Previous Value
                  description: The previous value of the field that has been modified.
                replacement_value:
                  type: string
                  title: Replacement Value
                  description: The new value of the field that has been modified.
                updated_by:
                  type: string
                  title: Updated By
                  description: The name of the person who modified the field.
              required:
              - id
              - last_action_date
              - last_action_type
              - field_name
              - previous_value
              - replacement_value
              - updated_by
          label:
            type: string
            title: Label
            description: A free text label of the attribute.
        required:
        - id
    metadata:
      type: array
      description: The metadata table contains a record of the changes that have been made to the data in order to maintain provenance information.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json#/properties/metadata
      items:
        title: metadata
        description: 'A record of the changes that have been made to the data in order to maintain provenance information. (HSDS object ''metadata'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/metadata.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for this metadata. Each entry must have a unique identifier.
            format: uuid
          resource_id:
            type: string
            title: Resource Identifier
            description: The identifier of the resource (service, program, location, address, or contact) that this metadata describes.
            format: uuid
          resource_type:
            type: string
            title: Resource Type
            description: The type of entity being referenced.
          last_action_date:
            type: string
            title: Last Action Date
            description: 'The date when data was changed. (HSDS tabular type: date.)'
          last_action_type:
            type: string
            title: Last Action Type
            description: The kind of change made to the data.
          field_name:
            type: string
            title: Field Name
            description: The name of field that has been modified.
          previous_value:
            type: string
            title: Previous Value
            description: The previous value of the field that has been modified.
          replacement_value:
            type: string
            title: Replacement Value
            description: The new value of the field that has been modified.
          updated_by:
            type: string
            title: Updated By
            description: The name of the person who modified the field.
        required:
        - id
        - last_action_date
        - last_action_type
        - field_name
        - previous_value
        - replacement_value
        - updated_by
    location:
      type: object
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
      description: 'Geojson reference to the item. Not an HSDS field (Smart Data Models addition): a GeoJSON Point [longitude, latitude] built from the HSDS latitude/longitude (WGS84 decimal degrees) of the location, so that NGSI-LD geo-queries work. The HSDS latitude and longitude fields are kept unchanged.'
      x-ngsi:
        type: GeoProperty
  type: object
  description: 'The locations where organizations operate. Locations may be virtual, and one organization may have many locations. (Human Services Data Specification 3.3.1, object ''location'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/location.json. Field names are kept verbatim (snake_case) except ''id'' -> ''hsdsId''.)'
  required:
  - id
  - type
  - hsdsId
  - location_type
  x-version: 0.0.1
  x-model-tags: HSDS,OpenReferral,HumanServices,SocialServices
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Location/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-SA-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Location NGSI-v2 key-values Example

Here is an example of a Location in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5",
  "type": "Location",
  "hsdsId": "3a19ff88-4620-4d17-9830-ac1d859eb5d5",
  "location_type": "physical",
  "url": "https://example.org/civic-center",
  "organization_id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "name": "MyCity Civic Center",
  "alternate_name": "Civic Center",
  "description": "MyCity Civic Center is on Main Street and hosts a number of civic and community services.",
  "transportation": "Served by bus route 1 and a short walk from Main Street metro station.",
  "latitude": 53.4794,
  "longitude": -2.2453,
  "addresses": [
    {
      "id": "74706e55-df26-4b84-80fe-ecc30b5befb4",
      "address_1": "1-30 Main Street",
      "city": "MyCity",
      "region": "MyRegion",
      "state_province": "MyCounty",
      "postal_code": "AB1 2CD",
      "country": "GB",
      "address_type": "physical"
    }
  ],
  "accessibility": [
    {
      "id": "afcf296e-1cb2-4139-9c88-33d587d1a50b",
      "description": "Induction loops for hearing aids. Wheelchair access on all levels.",
      "details": "Switch hearing aids to T-coil to use the induction loop."
    }
  ],
  "phones": [
    {
      "id": "1554f2e2-a373-45db-a3fa-9fc48a61c15e",
      "number": "+44 1632 960001",
      "extension": 100,
      "type": "voice",
      "description": "Main reception phone number, answered from 08:00 until 18:00 local time.",
      "languages": [
        {
          "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
          "name": "Urdu",
          "code": "ur",
          "note": "Translation services provided via bilingual staff when they are available"
        }
      ]
    }
  ],
  "schedules": [
    {
      "id": "48102e86-bb50-41c4-8f1e-e269368c41d1",
      "valid_from": "2026-01-01",
      "valid_to": "2026-12-31",
      "dtstart": "2026-01-05",
      "freq": "WEEKLY",
      "interval": 1,
      "wkst": "MO",
      "byday": "MO,TU,WE,TH,FR",
      "opens_at": "10:00",
      "closes_at": "18:00",
      "timezone": 0,
      "description": "The service is available from 10 am to 6 pm on weekdays. It is not available on public holidays.",
      "attending_type": "In person or remotely via video conferencing"
    }
  ],
  "metadata": [
    {
      "id": "6cd71e9f-1013-49d9-8370-26b8f59d3e5a",
      "resource_id": "3a19ff88-4620-4d17-9830-ac1d859eb5d5",
      "resource_type": "location",
      "last_action_date": "2026-10-01",
      "last_action_type": "update",
      "field_name": "name",
      "previous_value": "MyCity Civic Centre",
      "replacement_value": "MyCity Civic Center",
      "updated_by": "MyCity directory team"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -2.2453,
      53.4794
    ]
  },
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
}
```

</details>

#### Location NGSI-v2 normalized Example

Here is an example of a Location in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5",
  "type": "Location",
  "hsdsId": {
    "type": "Text",
    "value": "3a19ff88-4620-4d17-9830-ac1d859eb5d5"
  },
  "location_type": {
    "type": "Text",
    "value": "physical"
  },
  "url": {
    "type": "URL",
    "value": "https://example.org/civic-center"
  },
  "organization_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "name": {
    "type": "Text",
    "value": "MyCity Civic Center"
  },
  "alternate_name": {
    "type": "Text",
    "value": "Civic Center"
  },
  "description": {
    "type": "Text",
    "value": "MyCity Civic Center is on Main Street and hosts a number of civic and community services."
  },
  "transportation": {
    "type": "Text",
    "value": "Served by bus route 1 and a short walk from Main Street metro station."
  },
  "latitude": {
    "type": "Number",
    "value": 53.4794
  },
  "longitude": {
    "type": "Number",
    "value": -2.2453
  },
  "addresses": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "74706e55-df26-4b84-80fe-ecc30b5befb4",
        "address_1": "1-30 Main Street",
        "city": "MyCity",
        "region": "MyRegion",
        "state_province": "MyCounty",
        "postal_code": "AB1 2CD",
        "country": "GB",
        "address_type": "physical"
      }
    ]
  },
  "accessibility": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "afcf296e-1cb2-4139-9c88-33d587d1a50b",
        "description": "Induction loops for hearing aids. Wheelchair access on all levels.",
        "details": "Switch hearing aids to T-coil to use the induction loop."
      }
    ]
  },
  "phones": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1554f2e2-a373-45db-a3fa-9fc48a61c15e",
        "number": "+44 1632 960001",
        "extension": 100,
        "type": "voice",
        "description": "Main reception phone number, answered from 08:00 until 18:00 local time.",
        "languages": [
          {
            "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
            "name": "Urdu",
            "code": "ur",
            "note": "Translation services provided via bilingual staff when they are available"
          }
        ]
      }
    ]
  },
  "schedules": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "48102e86-bb50-41c4-8f1e-e269368c41d1",
        "valid_from": "2026-01-01",
        "valid_to": "2026-12-31",
        "dtstart": "2026-01-05",
        "freq": "WEEKLY",
        "interval": 1,
        "wkst": "MO",
        "byday": "MO,TU,WE,TH,FR",
        "opens_at": "10:00",
        "closes_at": "18:00",
        "timezone": 0,
        "description": "The service is available from 10 am to 6 pm on weekdays. It is not available on public holidays.",
        "attending_type": "In person or remotely via video conferencing"
      }
    ]
  },
  "metadata": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "6cd71e9f-1013-49d9-8370-26b8f59d3e5a",
        "resource_id": "3a19ff88-4620-4d17-9830-ac1d859eb5d5",
        "resource_type": "location",
        "last_action_date": "2026-10-01",
        "last_action_type": "update",
        "field_name": "name",
        "previous_value": "MyCity Civic Centre",
        "replacement_value": "MyCity Civic Center",
        "updated_by": "MyCity directory team"
      }
    ]
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        -2.2453,
        53.4794
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  }
}
```

</details>

#### Location NGSI-LD key-values Example

Here is an example of a Location in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5",
  "type": "Location",
  "hsdsId": "3a19ff88-4620-4d17-9830-ac1d859eb5d5",
  "location_type": "physical",
  "url": "https://example.org/civic-center",
  "organization_id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "name": "MyCity Civic Center",
  "alternate_name": "Civic Center",
  "description": "MyCity Civic Center is on Main Street and hosts a number of civic and community services.",
  "transportation": "Served by bus route 1 and a short walk from Main Street metro station.",
  "latitude": 53.4794,
  "longitude": -2.2453,
  "addresses": [
    {
      "id": "74706e55-df26-4b84-80fe-ecc30b5befb4",
      "address_1": "1-30 Main Street",
      "city": "MyCity",
      "region": "MyRegion",
      "state_province": "MyCounty",
      "postal_code": "AB1 2CD",
      "country": "GB",
      "address_type": "physical"
    }
  ],
  "accessibility": [
    {
      "id": "afcf296e-1cb2-4139-9c88-33d587d1a50b",
      "description": "Induction loops for hearing aids. Wheelchair access on all levels.",
      "details": "Switch hearing aids to T-coil to use the induction loop."
    }
  ],
  "phones": [
    {
      "id": "1554f2e2-a373-45db-a3fa-9fc48a61c15e",
      "number": "+44 1632 960001",
      "extension": 100,
      "type": "voice",
      "description": "Main reception phone number, answered from 08:00 until 18:00 local time.",
      "languages": [
        {
          "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
          "name": "Urdu",
          "code": "ur",
          "note": "Translation services provided via bilingual staff when they are available"
        }
      ]
    }
  ],
  "schedules": [
    {
      "id": "48102e86-bb50-41c4-8f1e-e269368c41d1",
      "valid_from": "2026-01-01",
      "valid_to": "2026-12-31",
      "dtstart": "2026-01-05",
      "freq": "WEEKLY",
      "interval": 1,
      "wkst": "MO",
      "byday": "MO,TU,WE,TH,FR",
      "opens_at": "10:00",
      "closes_at": "18:00",
      "timezone": 0,
      "description": "The service is available from 10 am to 6 pm on weekdays. It is not available on public holidays.",
      "attending_type": "In person or remotely via video conferencing"
    }
  ],
  "metadata": [
    {
      "id": "6cd71e9f-1013-49d9-8370-26b8f59d3e5a",
      "resource_id": "3a19ff88-4620-4d17-9830-ac1d859eb5d5",
      "resource_type": "location",
      "last_action_date": "2026-10-01",
      "last_action_type": "update",
      "field_name": "name",
      "previous_value": "MyCity Civic Centre",
      "replacement_value": "MyCity Civic Center",
      "updated_by": "MyCity directory team"
    }
  ],
  "location": {
    "type": "Point",
    "coordinates": [
      -2.2453,
      53.4794
    ]
  },
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Location/context.jsonld"
  ]
}
```

</details>

#### Location NGSI-LD normalized Example

Here is an example of a Location in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5",
  "type": "Location",
  "hsdsId": {
    "type": "Property",
    "value": "3a19ff88-4620-4d17-9830-ac1d859eb5d5"
  },
  "location_type": {
    "type": "Property",
    "value": "physical"
  },
  "url": {
    "type": "Property",
    "value": "https://example.org/civic-center"
  },
  "organization_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "name": {
    "type": "Property",
    "value": "MyCity Civic Center"
  },
  "alternate_name": {
    "type": "Property",
    "value": "Civic Center"
  },
  "description": {
    "type": "Property",
    "value": "MyCity Civic Center is on Main Street and hosts a number of civic and community services."
  },
  "transportation": {
    "type": "Property",
    "value": "Served by bus route 1 and a short walk from Main Street metro station."
  },
  "latitude": {
    "type": "Property",
    "value": 53.4794
  },
  "longitude": {
    "type": "Property",
    "value": -2.2453
  },
  "addresses": {
    "type": "Property",
    "value": [
      {
        "id": "74706e55-df26-4b84-80fe-ecc30b5befb4",
        "address_1": "1-30 Main Street",
        "city": "MyCity",
        "region": "MyRegion",
        "state_province": "MyCounty",
        "postal_code": "AB1 2CD",
        "country": "GB",
        "address_type": "physical"
      }
    ]
  },
  "accessibility": {
    "type": "Property",
    "value": [
      {
        "id": "afcf296e-1cb2-4139-9c88-33d587d1a50b",
        "description": "Induction loops for hearing aids. Wheelchair access on all levels.",
        "details": "Switch hearing aids to T-coil to use the induction loop."
      }
    ]
  },
  "phones": {
    "type": "Property",
    "value": [
      {
        "id": "1554f2e2-a373-45db-a3fa-9fc48a61c15e",
        "number": "+44 1632 960001",
        "extension": 100,
        "type": "voice",
        "description": "Main reception phone number, answered from 08:00 until 18:00 local time.",
        "languages": [
          {
            "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
            "name": "Urdu",
            "code": "ur",
            "note": "Translation services provided via bilingual staff when they are available"
          }
        ]
      }
    ]
  },
  "schedules": {
    "type": "Property",
    "value": [
      {
        "id": "48102e86-bb50-41c4-8f1e-e269368c41d1",
        "valid_from": "2026-01-01",
        "valid_to": "2026-12-31",
        "dtstart": "2026-01-05",
        "freq": "WEEKLY",
        "interval": 1,
        "wkst": "MO",
        "byday": "MO,TU,WE,TH,FR",
        "opens_at": "10:00",
        "closes_at": "18:00",
        "timezone": 0,
        "description": "The service is available from 10 am to 6 pm on weekdays. It is not available on public holidays.",
        "attending_type": "In person or remotely via video conferencing"
      }
    ]
  },
  "metadata": {
    "type": "Property",
    "value": [
      {
        "id": "6cd71e9f-1013-49d9-8370-26b8f59d3e5a",
        "resource_id": "3a19ff88-4620-4d17-9830-ac1d859eb5d5",
        "resource_type": "location",
        "last_action_date": "2026-10-01",
        "last_action_type": "update",
        "field_name": "name",
        "previous_value": "MyCity Civic Centre",
        "replacement_value": "MyCity Civic Center",
        "updated_by": "MyCity directory team"
      }
    ]
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        -2.2453,
        53.4794
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Location/context.jsonld"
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
