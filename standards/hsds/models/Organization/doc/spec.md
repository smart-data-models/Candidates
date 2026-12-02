<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Organization
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The details about each organization delivering services. Each service should be linked to the organization responsible for its delivery. One organization may deliver many services. (Human Services Data Specification 3.3.1, object 'organization': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json. Field names are kept verbatim (snake_case) except 'id' -&gt; 'hsdsId'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Organization:&lt;HSDS id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Organization'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hsdsId[uuid]`: The identifier for the organization. Each organization must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/id)
- `name[string]`: The official or public name of the organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/name)
- `alternate_name[string]`: An (optional) alternative or commonly used name for the organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/alternate_name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/alternate_name)
- `description[string]`: A free text description containing a brief summary about the organization. It can contain markup such as HTML or Markdown. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/description](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/description)
- `email[email]`: The contact e-mail address for the organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/email](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/email)
- `website[uri]`: The URL (website address) of the organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/website](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/website)
- `additional_websites[array]`: The details of additional websites for the organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/additional_websites](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/additional_websites)
- `year_incorporated[number]`: The year in which the organization was legally formed. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/year_incorporated](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/year_incorporated)
- `legal_status[string]`: The legal conditions that an organization is operating under. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/legal_status](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/legal_status)
- `logo[string]`: A URL to an image associated with the organization which can be presented alongside its name. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/logo](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/logo)
- `uri[uri]`: A persistent identifier to uniquely identify the organization such as those provided by Open Corporates or some other relevant URI provider. This is not for listing the website of the organization: that can be done through the website field of the Organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/uri](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/uri)
- `parent_organization_id[uri]`: The identifier of the organization's parent organization. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/parent_organization_id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/parent_organization_id)
- `funding[array]`: The sources of funding for a service or organization. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/funding](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/funding)
- `contacts[array]`: The details of the named contacts for services and organizations. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/contacts](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/contacts)
- `phones[array]`: The details of the telephone numbers are used to contact organizations, services, and locations. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/phones](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/phones)
- `locations[array]`: The details of the locations where organizations operate. Locations may be virtual, and one organization may have many locations. In HSDS this is embedded HSDS objects; here it holds the URN of the Location entities (urn:ngsi-ld:Location:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/locations](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/locations)
- `programs[array]`: The details of collection of related services. In HSDS this is embedded HSDS objects; here it holds the URN of the Program entities (urn:ngsi-ld:Program:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/programs](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/programs)
- `organization_identifiers[array]`: The details of the third party identifiers for organizations, such as: company registration number, charity number, tax registration number. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/organization_identifiers](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/organization_identifiers)
- `attributes[array]`: A link between a service and one or more classifications that describe the nature of the service provided. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/attributes](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/attributes)
- `metadata[array]`: A record of the changes that have been made to the data in order to maintain provenance information. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/metadata](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/metadata)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `description`
- `hsdsId`
- `id`
- `name`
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
Organization:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Organization:<HSDS id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Organization
      description: NGSI-LD Entity type. It must be equal to 'Organization'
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
      description: The identifier for the organization. Each organization must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/id
      format: uuid
    name:
      type: string
      description: The official or public name of the organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/name
    alternate_name:
      type: string
      description: An (optional) alternative or commonly used name for the organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/alternate_name
    description:
      type: string
      description: A free text description containing a brief summary about the organization. It can contain markup such as HTML or Markdown.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/description
    email:
      type: string
      description: The contact e-mail address for the organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/email
      format: email
    website:
      type: string
      format: uri
      description: The URL (website address) of the organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/website
    additional_websites:
      description: The details of additional websites for the organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/additional_websites
      type: array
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
    year_incorporated:
      type: number
      description: The year in which the organization was legally formed.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/year_incorporated
    legal_status:
      type: string
      description: The legal conditions that an organization is operating under.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/legal_status
    logo:
      type: string
      description: A URL to an image associated with the organization which can be presented alongside its name.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/logo
    uri:
      type: string
      description: 'A persistent identifier to uniquely identify the organization such as those provided by Open Corporates or some other relevant URI provider. This is not for listing the website of the organization: that can be done through the website field of the Organization.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/uri
      format: uri
    parent_organization_id:
      type: string
      format: uri
      description: The identifier of the organization's parent organization. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/parent_organization_id
    funding:
      type: array
      description: The sources of funding for a service or organization.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/funding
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
    contacts:
      type: array
      description: The details of the named contacts for services and organizations.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/contacts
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
    phones:
      type: array
      description: The details of the telephone numbers are used to contact organizations, services, and locations.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/phones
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
    locations:
      type: array
      items:
        type: string
        format: uri
      description: The details of the locations where organizations operate. Locations may be virtual, and one organization may have many locations. In HSDS this is embedded HSDS objects; here it holds the URN of the Location entities (urn:ngsi-ld:Location:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/locations
    programs:
      type: array
      items:
        type: string
        format: uri
      description: The details of collection of related services. In HSDS this is embedded HSDS objects; here it holds the URN of the Program entities (urn:ngsi-ld:Program:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/programs
    organization_identifiers:
      type: array
      description: 'The details of the third party identifiers for organizations, such as: company registration number, charity number, tax registration number.'
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/organization_identifiers
      items:
        title: organization_identifier
        description: 'The details of the third party identifiers for organizations, such as: company registration number, charity number, tax registration number. (HSDS object ''organization_identifier'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization_identifier.json)'
        type: object
        properties:
          id:
            type: string
            title: Identifier
            description: The identifier for this organization identifier entry. Each entry must have a unique identifier.
            format: uuid
          organization_id:
            type: string
            title: Organization Identifier
            description: The identifier of the organization. This should match the uuid of an organization object.
            format: uuid
          identifier_scheme:
            type: string
            title: Identifier Scheme
            description: The scheme of the third party identifier, according to http://org-id.guide/.
          identifier_type:
            type: string
            title: Identifier Type
            description: A human-readable equivalent of the identifier_scheme. This may be used in cases where org-id.guide does not list an appropriate identifier scheme.
          identifier:
            type: string
            title: Third Party Identifier
            description: The third-party identifier value.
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
        - identifier_type
        - identifier
    attributes:
      type: array
      description: A link between a service and one or more classifications that describe the nature of the service provided.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/attributes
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
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json#/properties/metadata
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
  description: 'The details about each organization delivering services. Each service should be linked to the organization responsible for its delivery. One organization may deliver many services. (Human Services Data Specification 3.3.1, object ''organization'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/organization.json. Field names are kept verbatim (snake_case) except ''id'' -> ''hsdsId''.)'
  required:
  - id
  - type
  - hsdsId
  - name
  - description
  x-version: 0.0.1
  x-model-tags: HSDS,OpenReferral,HumanServices,SocialServices
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Organization/schema.json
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

#### Organization NGSI-v2 key-values Example

Here is an example of a Organization in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "type": "Organization",
  "hsdsId": "d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "name": "Example Organization Inc.",
  "alternate_name": "Example Org",
  "description": "Example Org is a non-profit organization dedicated to providing services to qualified beneficiaries.",
  "email": "info@example.org",
  "website": "https://example.org",
  "year_incorporated": 2011,
  "legal_status": "Limited Company",
  "parent_organization_id": "urn:ngsi-ld:Organization:cd09a387-91f4-4555-94ec-e799c35344cd",
  "funding": [
    {
      "id": "1f2df32c-bf08-4b8e-bd6f-e834014b19bc",
      "source": "Funded partially by the MyCity local government and by grants from charitable funding bodies."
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
  "locations": [
    "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5"
  ],
  "programs": [
    "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
  ],
  "organization_identifiers": [
    {
      "id": "9f1f6e8e-3b0f-4a8a-9d2a-6a3c1f0b7d11",
      "identifier_scheme": "GB-COH",
      "identifier_type": "Company number",
      "identifier": "00000000"
    }
  ],
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
}
```

</details>

#### Organization NGSI-v2 normalized Example

Here is an example of a Organization in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "type": "Organization",
  "hsdsId": {
    "type": "Text",
    "value": "d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "name": {
    "type": "Text",
    "value": "Example Organization Inc."
  },
  "alternate_name": {
    "type": "Text",
    "value": "Example Org"
  },
  "description": {
    "type": "Text",
    "value": "Example Org is a non-profit organization dedicated to providing services to qualified beneficiaries."
  },
  "email": {
    "type": "Text",
    "value": "info@example.org"
  },
  "website": {
    "type": "URL",
    "value": "https://example.org"
  },
  "year_incorporated": {
    "type": "Number",
    "value": 2011
  },
  "legal_status": {
    "type": "Text",
    "value": "Limited Company"
  },
  "parent_organization_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:cd09a387-91f4-4555-94ec-e799c35344cd"
  },
  "funding": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "1f2df32c-bf08-4b8e-bd6f-e834014b19bc",
        "source": "Funded partially by the MyCity local government and by grants from charitable funding bodies."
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
  "locations": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5"
    ]
  },
  "programs": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
    ]
  },
  "organization_identifiers": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "9f1f6e8e-3b0f-4a8a-9d2a-6a3c1f0b7d11",
        "identifier_scheme": "GB-COH",
        "identifier_type": "Company number",
        "identifier": "00000000"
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

#### Organization NGSI-LD key-values Example

Here is an example of a Organization in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "type": "Organization",
  "hsdsId": "d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "name": "Example Organization Inc.",
  "alternate_name": "Example Org",
  "description": "Example Org is a non-profit organization dedicated to providing services to qualified beneficiaries.",
  "email": "info@example.org",
  "website": "https://example.org",
  "year_incorporated": 2011,
  "legal_status": "Limited Company",
  "parent_organization_id": "urn:ngsi-ld:Organization:cd09a387-91f4-4555-94ec-e799c35344cd",
  "funding": [
    {
      "id": "1f2df32c-bf08-4b8e-bd6f-e834014b19bc",
      "source": "Funded partially by the MyCity local government and by grants from charitable funding bodies."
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
  "locations": [
    "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5"
  ],
  "programs": [
    "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
  ],
  "organization_identifiers": [
    {
      "id": "9f1f6e8e-3b0f-4a8a-9d2a-6a3c1f0b7d11",
      "identifier_scheme": "GB-COH",
      "identifier_type": "Company number",
      "identifier": "00000000"
    }
  ],
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Organization/context.jsonld"
  ]
}
```

</details>

#### Organization NGSI-LD normalized Example

Here is an example of a Organization in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "type": "Organization",
  "hsdsId": {
    "type": "Property",
    "value": "d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "name": {
    "type": "Property",
    "value": "Example Organization Inc."
  },
  "alternate_name": {
    "type": "Property",
    "value": "Example Org"
  },
  "description": {
    "type": "Property",
    "value": "Example Org is a non-profit organization dedicated to providing services to qualified beneficiaries."
  },
  "email": {
    "type": "Property",
    "value": "info@example.org"
  },
  "website": {
    "type": "Property",
    "value": "https://example.org"
  },
  "year_incorporated": {
    "type": "Property",
    "value": 2011
  },
  "legal_status": {
    "type": "Property",
    "value": "Limited Company"
  },
  "parent_organization_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:cd09a387-91f4-4555-94ec-e799c35344cd"
  },
  "funding": {
    "type": "Property",
    "value": [
      {
        "id": "1f2df32c-bf08-4b8e-bd6f-e834014b19bc",
        "source": "Funded partially by the MyCity local government and by grants from charitable funding bodies."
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
  "locations": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Location:3a19ff88-4620-4d17-9830-ac1d859eb5d5"
    ]
  },
  "programs": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
    ]
  },
  "organization_identifiers": {
    "type": "Property",
    "value": [
      {
        "id": "9f1f6e8e-3b0f-4a8a-9d2a-6a3c1f0b7d11",
        "identifier_scheme": "GB-COH",
        "identifier_type": "Company number",
        "identifier": "00000000"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Organization/context.jsonld"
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
