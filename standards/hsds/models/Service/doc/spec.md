<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Service
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The details of the services provided by organizations to a range of different groups. (Human Services Data Specification 3.3.1, object 'service': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json. Field names are kept verbatim (snake_case) except 'id' -&gt; 'hsdsId'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Service:&lt;HSDS id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Service'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hsdsId[uuid]`: The identifier for the service. Each service must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/id)
- `organization_id[uri]`: The identifier of the organization that provides this service. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/organization_id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/organization_id)
- `program_id[uri]`: The identifier of the program this service is delivered under. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Program entity (urn:ngsi-ld:Program:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/program_id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/program_id)
- `name[string]`: The official or public name of the service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/name)
- `alternate_name[string]`: An (optional) alternative name for this service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/alternate_name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/alternate_name)
- `description[string]`: A free text description of the service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/description](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/description)
- `url[uri]`: URL of the service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/url](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/url)
- `additional_urls[array]`: The details of additional URLs for the service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/additional_urls](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/additional_urls)
- `email[email]`: An email address which can be used to contact the service provider. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/email](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/email)
- `status[string]`: The current status of the service which can be active, inactive, defunct, or temporarily closed. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/status](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/status)
- `interpretation_services[string]`: A free text description of any interpretation services available for accessing this service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/interpretation_services](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/interpretation_services)
- `application_process[string]`: A free text description of the steps needed to access this service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/application_process](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/application_process)
- `fees_description[string]`: A free text description of any charges for service users to access this service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/fees_description](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/fees_description)
- `accreditations[string]`: A free text description of any accreditations. Accreditation is the formal evaluation of an organization or program against best practice standards set by an accrediting organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/accreditations](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/accreditations)
- `eligibility_description[string]`: A free text description of the type of person for whom this service is intended. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/eligibility_description](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/eligibility_description)
- `minimum_age[number]`: The minimum age of a person required to meet this eligibility requirement. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/minimum_age](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/minimum_age)
- `maximum_age[number]`: The maximum age of a person required to meet this eligibility requirement. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/maximum_age](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/maximum_age)
- `assured_date[string]`: The date that the information about the service was last checked. (HSDS tabular type: date.). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/assured_date](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/assured_date)
- `assurer_email[email]`: The contact e-mail address for the person or organization which last assured the service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/assurer_email](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/assurer_email)
- `alert[string]`: A description of any short term alerts concerning the service. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/alert](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/alert)
- `last_modified[date-time]`: The datetime when the service, or any related information about the service, has changed. Should have millisecond accuracy. (HSDS tabular type: datetime.). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/last_modified](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/last_modified)
- `phones[array]`: The details of the telephone numbers used to contact organizations, services, and locations. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/phones](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/phones)
- `operating_hours[array]`: An array of `Schedule` objects which detail when a service operates. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/operating_hours](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/operating_hours)
- `events[array]`: An array of `Schedule` objects which give details of events associated with the Service. These may or may not be aligned with the Service's regular operating hours. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/events](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/events)
- `service_areas[array]`: The details of the geographic area for which a service is available. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/service_areas](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/service_areas)
- `service_at_locations[array]`: A link between a service and a specific location. In HSDS this is embedded HSDS objects; here it holds the URN of the ServiceAtLocation entities (urn:ngsi-ld:ServiceAtLocation:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/service_at_locations](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/service_at_locations)
- `languages[array]`: The details of the languages that are spoken at locations or services. This does not include languages which can only be used with interpretation. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/languages](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/languages)
- `funding[array]`: The sources of funding for a service or organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/funding](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/funding)
- `cost_options[array]`: The costs of a service at certain points in time. This is an LGA Extension table. This table provides a structured version of the text information contained in the 'fees' field of the 'service' table. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/cost_options](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/cost_options)
- `required_documents[array]`: The details of any documents that are required in order to access or use services. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/required_documents](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/required_documents)
- `contacts[array]`: The details of the named contacts for services and organizations. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/contacts](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/contacts)
- `capacities[array]`: The details of capacities of this service. See `service_capacity`. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/capacities](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/capacities)
- `attributes[array]`: A link between a service and one or more classifications that describe the nature of the service provided. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/attributes](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/attributes)
- `metadata[array]`: A record of the changes that have been made to the data in order to maintain provenance information. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/metadata](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/metadata)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hsdsId`
- `id`
- `name`
- `organization_id`
- `status`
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
Service:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Service:<HSDS id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Service
      description: NGSI-LD Entity type. It must be equal to 'Service'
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
      description: The identifier for the service. Each service must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/id
      format: uuid
    organization_id:
      type: string
      format: uri
      description: The identifier of the organization that provides this service. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/organization_id
    program_id:
      type: string
      format: uri
      description: The identifier of the program this service is delivered under. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Program entity (urn:ngsi-ld:Program:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/program_id
    name:
      type: string
      description: The official or public name of the service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/name
    alternate_name:
      type: string
      description: An (optional) alternative name for this service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/alternate_name
    description:
      type: string
      description: A free text description of the service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/description
    url:
      type: string
      description: URL of the service
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/url
      format: uri
    additional_urls:
      type: array
      description: The details of additional URLs for the service
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/additional_urls
      items:
        title: url
        description: 'A URL with a label (HSDS object ''url'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/url.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the URL object. Each URL must have a unique identifier.
            format: uuid
          label:
            type: string
            title: Label
            description: The human-readable label for this url e.g. “Twitter” or “Website”.
          url:
            type: string
            format: uri
            title: URL
            description: The URL for this URL object. This must be formatted as a valid URI.
          organization_id:
            type: string
            format: uuid
            title: Organization Identifier
            description: The identifier for the organization associated with this URL object
          service_id:
            type: string
            format: uuid
            title: Service Identifier
            description: The identifier for the service associated with this URL object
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
        - url
    email:
      type: string
      description: An email address which can be used to contact the service provider.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/email
      format: email
    status:
      type: string
      description: The current status of the service which can be active, inactive, defunct, or temporarily closed.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/status
      enum:
      - active
      - inactive
      - defunct
      - temporarily closed
    interpretation_services:
      type: string
      description: A free text description of any interpretation services available for accessing this service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/interpretation_services
    application_process:
      type: string
      description: A free text description of the steps needed to access this service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/application_process
    fees_description:
      type: string
      description: A free text description of any charges for service users to access this service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/fees_description
    accreditations:
      type: string
      description: A free text description of any accreditations. Accreditation is the formal evaluation of an organization or program against best practice standards set by an accrediting organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/accreditations
    eligibility_description:
      type: string
      description: A free text description of the type of person for whom this service is intended.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/eligibility_description
    minimum_age:
      type: number
      description: The minimum age of a person required to meet this eligibility requirement
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/minimum_age
        units: years.
    maximum_age:
      type: number
      description: The maximum age of a person required to meet this eligibility requirement
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/maximum_age
        units: years.
    assured_date:
      type: string
      description: 'The date that the information about the service was last checked. (HSDS tabular type: date.)'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/assured_date
    assurer_email:
      type: string
      description: The contact e-mail address for the person or organization which last assured the service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/assurer_email
      format: email
    alert:
      type: string
      description: A description of any short term alerts concerning the service.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/alert
    last_modified:
      type: string
      format: date-time
      description: 'The datetime when the service, or any related information about the service, has changed. Should have millisecond accuracy. (HSDS tabular type: datetime.)'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/last_modified
    phones:
      type: array
      description: The details of the telephone numbers used to contact organizations, services, and locations.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/phones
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
    operating_hours:
      type: array
      description: An array of `Schedule` objects which detail when a service operates
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/operating_hours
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
    events:
      type: array
      description: An array of `Schedule` objects which give details of events associated with the Service. These may or may not be aligned with the Service's regular operating hours.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/events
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
    service_areas:
      type: array
      description: The details of the geographic area for which a service is available.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/service_areas
      items:
        title: service_area
        description: 'The details of the geographic area for which a service is available. (HSDS object ''service_area'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service_area.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the service area. Each service area must have a unique identifier.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the service for which this entry describes the service area
            format: uuid
          service_at_location_id:
            type: string
            title: Service At Location Identifier
            description: The identifier of the service at location object linked to this object.
            format: uuid
          name:
            type: string
            title: Name
            description: A free text geographic area where a service is available.
          description:
            type: string
            title: Description
            description: A more detailed free text description of this service area. Used to provide any additional information that cannot be communicated using the structured area and geometry fields.
          extent:
            type: string
            title: Extent
            description: A definition of the polygon defining the area.
          extent_type:
            type: string
            title: Extent Type
            description: The format of the extent field populated from an enum of geojson, topojson, kml,and (for legacy systems or early state during transformation) text.
          uri:
            type: string
            title: URI
            description: A URI which acts as a persistent identifier to identify an area.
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
    service_at_locations:
      type: array
      items:
        type: string
        format: uri
      description: A link between a service and a specific location. In HSDS this is embedded HSDS objects; here it holds the URN of the ServiceAtLocation entities (urn:ngsi-ld:ServiceAtLocation:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/service_at_locations
    languages:
      type: array
      description: The details of the languages that are spoken at locations or services. This does not include languages which can only be used with interpretation.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/languages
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
    funding:
      type: array
      description: The sources of funding for a service or organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/funding
      items:
        title: funding
        description: 'The sources of funding for a service or organization. (HSDS object ''funding'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/funding.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the funding. Each entry must have a unique identifier.
            format: uuid
          organization_id:
            type: string
            title: Organization Identifier
            description: The identifier of the organization in receipt of this funding.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            format: uuid
            description: The identifier of the service in receipt of this funding.
          source:
            type: string
            title: Source
            description: A free text description of the source of funds for this organization or service.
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
    cost_options:
      type: array
      description: The costs of a service at certain points in time. This is an LGA Extension table. This table provides a structured version of the text information contained in the 'fees' field of the 'service' table.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/cost_options
      items:
        title: cost_option
        description: 'The costs of a service at certain points in time. This is an LGA Extension. This object provides a structured version of the text information contained in the ''fees'' field of the ''service'' object. (HSDS object ''cost_option'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/cost_option.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the cost option. Each entry must have a unique identifier
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the services for which the entry describes the cost.
            format: uuid
          valid_from:
            type: string
            title: Valid From
            description: 'The date when this price is valid from. (HSDS tabular type: date.)'
          valid_to:
            type: string
            title: Valid To
            description: 'The date when this price is valid to. (HSDS tabular type: date.)'
          option:
            type: string
            title: Option
            description: Conditions associated with the cost option.
          currency:
            type: string
            title: Currency
            description: The 3 letter currency code of this cost option (expected to be gbp by Open Referral UK).
          amount:
            type: number
            title: Amount
            description: The cost of the option, expressed as an amount.
          amount_description:
            type: string
            title: Amount Description
            description: Specific details qualifying the cost amount.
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
    required_documents:
      type: array
      description: The details of any documents that are required in order to access or use services.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/required_documents
      items:
        title: required_document
        description: 'The details of any documents that are required in order to access or use services. (HSDS object ''required_document'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/required_document.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for the document. Each document must have a unique identifier.
            format: uuid
          service_id:
            type: string
            title: Service Identifier
            description: The identifier of the service for which this entry describes the required document.
            format: uuid
          document:
            type: string
            title: Document
            description: A free text description of the document required to apply for or receive the service.
          uri:
            type: string
            title: URI
            description: A web link to the document.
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
    contacts:
      type: array
      description: The details of the named contacts for services and organizations.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/contacts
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
    capacities:
      type: array
      description: The details of capacities of this service. See `service_capacity`.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/capacities
      items:
        title: service_capacity
        description: 'The details of service capacities for services. (HSDS object ''service_capacity'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service_capacity.json)'
        type: object
        properties:
          id:
            title: Identifier
            type: string
            format: uuid
            description: The identifier for the service_capacity object. Each service_capacity must have a unique identifier.
          service_id:
            title: Service Identifier
            type: string
            format: uuid
            description: The identifier for the Service object associated with this service capacity object. Only required in the tabular representation.
          unit:
            title: unit
            description: 'The details of units which are used to measure service capacity. (HSDS object ''unit'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/unit.json)'
            type: object
            properties:
              id:
                type: string
                format: uuid
                title: Identifier
                description: The identifier for the unit object. Each unit must have a unique identifier.
              name:
                type: string
                title: Name
                description: The human-readable name for this unit e.g. “Bed” or “Hours”
              scheme:
                type: string
                title: Scheme
                description: The scheme which formalizes the unit, if applicable e.g. “SI” for Standard International Units such as Kilogram, Litre, etc.
              identifier:
                type: string
                title: Unit Identifier
                description: The identifier of the unit taken from the scheme if applicable e.g. `kgm` for Kilogram.
              uri:
                type: string
                format: uri
                title: URI
                description: The URI to the definition of the unit, if applicable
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
                      items: {}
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
            - name
          unit_id:
            title: Unit ID
            type: string
            format: uuid
            description: The identifier for the unit object.
          available:
            title: Available
            type: number
            description: The number of units available as of the last update.
          maximum:
            title: Maximum
            type: number
            description: The maximum number of units that can be available for this service, if applicable
          description:
            title: Description
            type: string
            description: A Human-Friendly description of this service capacity e.g. “Beds available for people experiencing homelessness”
          updated:
            title: Date Updated
            type: string
            format: date-time
            description: 'The datetime when this service_capacit y object was last updated or changed. Should have millisecond accuracy. (HSDS tabular type: datetime.)'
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
        - unit
        - available
        - updated
    attributes:
      type: array
      description: A link between a service and one or more classifications that describe the nature of the service provided.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/attributes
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
      description: A record of the changes that have been made to the data in order to maintain provenance information.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json#/properties/metadata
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
  type: object
  description: 'The details of the services provided by organizations to a range of different groups. (Human Services Data Specification 3.3.1, object ''service'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json. Field names are kept verbatim (snake_case) except ''id'' -> ''hsdsId''.)'
  required:
  - id
  - type
  - hsdsId
  - name
  - status
  - organization_id
  x-version: 0.0.1
  x-model-tags: HSDS,OpenReferral,HumanServices,SocialServices
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Service/schema.json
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

#### Service NGSI-v2 key-values Example

Here is an example of a Service in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:ac148810-d857-441c-9679-408f346de14b",
  "type": "Service",
  "hsdsId": "ac148810-d857-441c-9679-408f346de14b",
  "organization_id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "program_id": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "name": "Community Counselling",
  "alternate_name": "MyCity Counselling Services",
  "description": "Counselling services provided by trained professionals, for people with mental health conditions such as anxiety, depression or eating disorders and for people experiencing difficult life events.",
  "url": "https://example.org/counselling",
  "email": "counselling@example.org",
  "status": "active",
  "interpretation_services": "Interpretation services are available in Urdu, Polish and Slovak.",
  "application_process": "NHS patients ask their GP for a referral letter; other people call reception to arrange an appointment.",
  "fees_description": "Free for NHS patients. Other people pay a flat rate of GBP 50 per hour of counselling.",
  "accreditations": "All practitioners are accredited by a professional standards body.",
  "eligibility_description": "People aged 12 and over who live in the MyCity area.",
  "minimum_age": 12,
  "assured_date": "2026-10-01",
  "last_modified": "2026-10-01T09:00:00Z",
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
  "operating_hours": [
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
  "service_areas": [
    {
      "id": "381c64f1-a724-4884-9c21-ac96c21cca3e",
      "name": "MyCity area",
      "description": "All residents of the MyCity area, including all postcodes starting with AB1, AB2 and AB3.",
      "extent_type": "text",
      "extent": "Postcode districts AB1, AB2, AB3"
    }
  ],
  "service_at_locations": [
    "urn:ngsi-ld:ServiceAtLocation:e94c9f38-1e8f-4564-91d4-d53501ab1765"
  ],
  "languages": [
    {
      "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
      "name": "Urdu",
      "code": "ur",
      "note": "Translation services provided via bilingual staff when they are available"
    }
  ],
  "cost_options": [
    {
      "id": "6b2b1f7c-5d1e-4c55-8a4b-2f0d3c9e7a10",
      "option": "Non-NHS patients",
      "currency": "GBP",
      "amount": 50,
      "amount_description": "Per hour of counselling",
      "valid_from": "2026-01-01"
    }
  ],
  "required_documents": [
    {
      "id": "0c8e5a3d-7f4b-4c2e-9e1a-5b6d7c8e9f01",
      "document": "GP referral letter (NHS patients)"
    }
  ],
  "contacts": [
    {
      "id": "1e7efce3-639b-4880-940c-b95cd30cdb50",
      "title": "Reception Manager",
      "department": "Reception",
      "email": "reception@example.org",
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
      ]
    }
  ],
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
}
```

</details>

#### Service NGSI-v2 normalized Example

Here is an example of a Service in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:ac148810-d857-441c-9679-408f346de14b",
  "type": "Service",
  "hsdsId": {
    "type": "Text",
    "value": "ac148810-d857-441c-9679-408f346de14b"
  },
  "organization_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "program_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
  },
  "name": {
    "type": "Text",
    "value": "Community Counselling"
  },
  "alternate_name": {
    "type": "Text",
    "value": "MyCity Counselling Services"
  },
  "description": {
    "type": "Text",
    "value": "Counselling services provided by trained professionals, for people with mental health conditions such as anxiety, depression or eating disorders and for people experiencing difficult life events."
  },
  "url": {
    "type": "URL",
    "value": "https://example.org/counselling"
  },
  "email": {
    "type": "Text",
    "value": "counselling@example.org"
  },
  "status": {
    "type": "Text",
    "value": "active"
  },
  "interpretation_services": {
    "type": "Text",
    "value": "Interpretation services are available in Urdu, Polish and Slovak."
  },
  "application_process": {
    "type": "Text",
    "value": "NHS patients ask their GP for a referral letter; other people call reception to arrange an appointment."
  },
  "fees_description": {
    "type": "Text",
    "value": "Free for NHS patients. Other people pay a flat rate of GBP 50 per hour of counselling."
  },
  "accreditations": {
    "type": "Text",
    "value": "All practitioners are accredited by a professional standards body."
  },
  "eligibility_description": {
    "type": "Text",
    "value": "People aged 12 and over who live in the MyCity area."
  },
  "minimum_age": {
    "type": "Number",
    "value": 12
  },
  "assured_date": {
    "type": "Text",
    "value": "2026-10-01"
  },
  "last_modified": {
    "type": "DateTime",
    "value": "2026-10-01T09:00:00Z"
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
  "operating_hours": {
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
  "service_areas": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "381c64f1-a724-4884-9c21-ac96c21cca3e",
        "name": "MyCity area",
        "description": "All residents of the MyCity area, including all postcodes starting with AB1, AB2 and AB3.",
        "extent_type": "text",
        "extent": "Postcode districts AB1, AB2, AB3"
      }
    ]
  },
  "service_at_locations": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceAtLocation:e94c9f38-1e8f-4564-91d4-d53501ab1765"
    ]
  },
  "languages": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
        "name": "Urdu",
        "code": "ur",
        "note": "Translation services provided via bilingual staff when they are available"
      }
    ]
  },
  "cost_options": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "6b2b1f7c-5d1e-4c55-8a4b-2f0d3c9e7a10",
        "option": "Non-NHS patients",
        "currency": "GBP",
        "amount": 50,
        "amount_description": "Per hour of counselling",
        "valid_from": "2026-01-01"
      }
    ]
  },
  "required_documents": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "0c8e5a3d-7f4b-4c2e-9e1a-5b6d7c8e9f01",
        "document": "GP referral letter (NHS patients)"
      }
    ]
  },
  "contacts": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1e7efce3-639b-4880-940c-b95cd30cdb50",
        "title": "Reception Manager",
        "department": "Reception",
        "email": "reception@example.org",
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
        ]
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  }
}
```

</details>

#### Service NGSI-LD key-values Example

Here is an example of a Service in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:ac148810-d857-441c-9679-408f346de14b",
  "type": "Service",
  "hsdsId": "ac148810-d857-441c-9679-408f346de14b",
  "organization_id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "program_id": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "name": "Community Counselling",
  "alternate_name": "MyCity Counselling Services",
  "description": "Counselling services provided by trained professionals, for people with mental health conditions such as anxiety, depression or eating disorders and for people experiencing difficult life events.",
  "url": "https://example.org/counselling",
  "email": "counselling@example.org",
  "status": "active",
  "interpretation_services": "Interpretation services are available in Urdu, Polish and Slovak.",
  "application_process": "NHS patients ask their GP for a referral letter; other people call reception to arrange an appointment.",
  "fees_description": "Free for NHS patients. Other people pay a flat rate of GBP 50 per hour of counselling.",
  "accreditations": "All practitioners are accredited by a professional standards body.",
  "eligibility_description": "People aged 12 and over who live in the MyCity area.",
  "minimum_age": 12,
  "assured_date": "2026-10-01",
  "last_modified": "2026-10-01T09:00:00Z",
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
  "operating_hours": [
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
  "service_areas": [
    {
      "id": "381c64f1-a724-4884-9c21-ac96c21cca3e",
      "name": "MyCity area",
      "description": "All residents of the MyCity area, including all postcodes starting with AB1, AB2 and AB3.",
      "extent_type": "text",
      "extent": "Postcode districts AB1, AB2, AB3"
    }
  ],
  "service_at_locations": [
    "urn:ngsi-ld:ServiceAtLocation:e94c9f38-1e8f-4564-91d4-d53501ab1765"
  ],
  "languages": [
    {
      "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
      "name": "Urdu",
      "code": "ur",
      "note": "Translation services provided via bilingual staff when they are available"
    }
  ],
  "cost_options": [
    {
      "id": "6b2b1f7c-5d1e-4c55-8a4b-2f0d3c9e7a10",
      "option": "Non-NHS patients",
      "currency": "GBP",
      "amount": 50,
      "amount_description": "Per hour of counselling",
      "valid_from": "2026-01-01"
    }
  ],
  "required_documents": [
    {
      "id": "0c8e5a3d-7f4b-4c2e-9e1a-5b6d7c8e9f01",
      "document": "GP referral letter (NHS patients)"
    }
  ],
  "contacts": [
    {
      "id": "1e7efce3-639b-4880-940c-b95cd30cdb50",
      "title": "Reception Manager",
      "department": "Reception",
      "email": "reception@example.org",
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
      ]
    }
  ],
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Service/context.jsonld"
  ]
}
```

</details>

#### Service NGSI-LD normalized Example

Here is an example of a Service in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Service:ac148810-d857-441c-9679-408f346de14b",
  "type": "Service",
  "hsdsId": {
    "type": "Property",
    "value": "ac148810-d857-441c-9679-408f346de14b"
  },
  "organization_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "program_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
  },
  "name": {
    "type": "Property",
    "value": "Community Counselling"
  },
  "alternate_name": {
    "type": "Property",
    "value": "MyCity Counselling Services"
  },
  "description": {
    "type": "Property",
    "value": "Counselling services provided by trained professionals, for people with mental health conditions such as anxiety, depression or eating disorders and for people experiencing difficult life events."
  },
  "url": {
    "type": "Property",
    "value": "https://example.org/counselling"
  },
  "email": {
    "type": "Property",
    "value": "counselling@example.org"
  },
  "status": {
    "type": "Property",
    "value": "active"
  },
  "interpretation_services": {
    "type": "Property",
    "value": "Interpretation services are available in Urdu, Polish and Slovak."
  },
  "application_process": {
    "type": "Property",
    "value": "NHS patients ask their GP for a referral letter; other people call reception to arrange an appointment."
  },
  "fees_description": {
    "type": "Property",
    "value": "Free for NHS patients. Other people pay a flat rate of GBP 50 per hour of counselling."
  },
  "accreditations": {
    "type": "Property",
    "value": "All practitioners are accredited by a professional standards body."
  },
  "eligibility_description": {
    "type": "Property",
    "value": "People aged 12 and over who live in the MyCity area."
  },
  "minimum_age": {
    "type": "Property",
    "value": 12
  },
  "assured_date": {
    "type": "Property",
    "value": "2026-10-01"
  },
  "last_modified": {
    "type": "Property",
    "value": "2026-10-01T09:00:00Z"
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
  "operating_hours": {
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
  "service_areas": {
    "type": "Property",
    "value": [
      {
        "id": "381c64f1-a724-4884-9c21-ac96c21cca3e",
        "name": "MyCity area",
        "description": "All residents of the MyCity area, including all postcodes starting with AB1, AB2 and AB3.",
        "extent_type": "text",
        "extent": "Postcode districts AB1, AB2, AB3"
      }
    ]
  },
  "service_at_locations": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceAtLocation:e94c9f38-1e8f-4564-91d4-d53501ab1765"
    ]
  },
  "languages": {
    "type": "Property",
    "value": [
      {
        "id": "2989d3ed-c547-48f8-8f9d-432d81c7892e",
        "name": "Urdu",
        "code": "ur",
        "note": "Translation services provided via bilingual staff when they are available"
      }
    ]
  },
  "cost_options": {
    "type": "Property",
    "value": [
      {
        "id": "6b2b1f7c-5d1e-4c55-8a4b-2f0d3c9e7a10",
        "option": "Non-NHS patients",
        "currency": "GBP",
        "amount": 50,
        "amount_description": "Per hour of counselling",
        "valid_from": "2026-01-01"
      }
    ]
  },
  "required_documents": {
    "type": "Property",
    "value": [
      {
        "id": "0c8e5a3d-7f4b-4c2e-9e1a-5b6d7c8e9f01",
        "document": "GP referral letter (NHS patients)"
      }
    ]
  },
  "contacts": {
    "type": "Property",
    "value": [
      {
        "id": "1e7efce3-639b-4880-940c-b95cd30cdb50",
        "title": "Reception Manager",
        "department": "Reception",
        "email": "reception@example.org",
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
        ]
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Service/context.jsonld"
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
