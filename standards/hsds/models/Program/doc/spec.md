<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Program
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-SA-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The details of collections of related services. (Human Services Data Specification 3.3.1, object 'program': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json. Field names are kept verbatim (snake_case) except 'id' -&gt; 'hsdsId'.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Program:&lt;HSDS id&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Program'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `hsdsId[uuid]`: The identifier for the program. Each program must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/id)
- `organization_id[uri]`: The identifier for the organization which the program belongs to. Each program must belong to a single organization, and the identifier for that organization should be given here. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:&lt;HSDS id&gt;). Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/organization_id](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/organization_id)
- `name[string]`: The name of the program. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/name)
- `alternate_name[string]`: The (optional) alternative name for the program. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/alternate_name](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/alternate_name)
- `description[string]`: A free text description of the program. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/description](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/description)
- `attributes[array]`: A link between a service and one or more classifications that describe the nature of the service provided. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/attributes](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/attributes)
- `metadata[array]`: A record of the changes that have been made to the data in order to maintain provenance information. Model: [https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/metadata](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/metadata)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `description`
- `hsdsId`
- `id`
- `name`
- `organization_id`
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
Program:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity (NGSI-LD): urn:ngsi-ld:Program:<HSDS id>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Program
      description: NGSI-LD Entity type. It must be equal to 'Program'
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
      description: The identifier for the program. Each program must have a unique identifier. HSDS field 'id', renamed because 'id' is reserved in NGSI-LD.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/id
      format: uuid
    organization_id:
      type: string
      format: uri
      description: The identifier for the organization which the program belongs to. Each program must belong to a single organization, and the identifier for that organization should be given here. In HSDS this is an HSDS identifier (uuid); here it holds the URN of the Organization entity (urn:ngsi-ld:Organization:<HSDS id>).
      x-ngsi:
        type: Relationship
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/organization_id
    name:
      type: string
      description: The name of the program.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/name
    alternate_name:
      type: string
      description: The (optional) alternative name for the program.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/alternate_name
    description:
      type: string
      description: A free text description of the program
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/description
    attributes:
      type: array
      description: A link between a service and one or more classifications that describe the nature of the service provided.
      x-ngsi:
        type: Property
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/attributes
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
        model: https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json#/properties/metadata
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
  description: 'The details of collections of related services. (Human Services Data Specification 3.3.1, object ''program'': https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/program.json. Field names are kept verbatim (snake_case) except ''id'' -> ''hsdsId''.)'
  required:
  - id
  - type
  - hsdsId
  - name
  - description
  - organization_id
  x-version: 0.0.1
  x-model-tags: HSDS,OpenReferral,HumanServices,SocialServices
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Program/schema.json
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

#### Program NGSI-v2 key-values Example

Here is an example of a Program in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "type": "Program",
  "hsdsId": "e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "organization_id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "name": "Community Mental Health Support",
  "alternate_name": "MyCity Mental Health Group",
  "description": "Comprehensive mental health services available to residents of MyCity, including CBT and counselling. This is not an emergency service and should not be used as an alternative to hospital and GP services.",
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
}
```

</details>

#### Program NGSI-v2 normalized Example

Here is an example of a Program in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "type": "Program",
  "hsdsId": {
    "type": "Text",
    "value": "e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
  },
  "organization_id": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "name": {
    "type": "Text",
    "value": "Community Mental Health Support"
  },
  "alternate_name": {
    "type": "Text",
    "value": "MyCity Mental Health Group"
  },
  "description": {
    "type": "Text",
    "value": "Comprehensive mental health services available to residents of MyCity, including CBT and counselling. This is not an emergency service and should not be used as an alternative to hospital and GP services."
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  }
}
```

</details>

#### Program NGSI-LD key-values Example

Here is an example of a Program in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "type": "Program",
  "hsdsId": "e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "organization_id": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610",
  "name": "Community Mental Health Support",
  "alternate_name": "MyCity Mental Health Group",
  "description": "Comprehensive mental health services available to residents of MyCity, including CBT and counselling. This is not an emergency service and should not be used as an alternative to hospital and GP services.",
  "source": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Program/context.jsonld"
  ]
}
```

</details>

#### Program NGSI-LD normalized Example

Here is an example of a Program in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Program:e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42",
  "type": "Program",
  "hsdsId": {
    "type": "Property",
    "value": "e7ec2e57-4540-43fa-b2c7-6be5a0ef7f42"
  },
  "organization_id": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:d9d5e0f5-d3ce-4f73-9a2f-4dd0ecc6c610"
  },
  "name": {
    "type": "Property",
    "value": "Community Mental Health Support"
  },
  "alternate_name": {
    "type": "Property",
    "value": "MyCity Mental Health Group"
  },
  "description": {
    "type": "Property",
    "value": "Comprehensive mental health services available to residents of MyCity, including CBT and counselling. This is not an emergency service and should not be used as an alternative to hospital and GP services."
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example adapted from the HSDS 3.3.1 example data (examples/service_full.json, Human Services Data Specification: an Open Referral resource, https://openreferral.org/, CC-BY-SA 4.0). Fictitious organization, service and place ('MyCity'); coordinates are illustrative; phone numbers are from the UK Ofcom range reserved for drama (01632 960xxx); no personal names."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/hsds/models/Program/context.jsonld"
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
