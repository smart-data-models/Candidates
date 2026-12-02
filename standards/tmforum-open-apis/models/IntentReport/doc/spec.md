<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: IntentReport
====================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **IntentReport is the mechanism to report back to Intent owner on an Intents status (TM Forum TMF921 Intent Management 5.0.0, OpenAPI component IntentReport; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:IntentReport:&lt;tmfId&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'IntentReport'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `tmfType[string]`: Renamed from TMF '@type' (JSON-LD keyword). TMF class name of the instance: 'IntentReport' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type)
- `tmfBaseType[string]`: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType)
- `tmfSchemaLocation[string]`: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation)
- `href[string]`: Hyperlink reference. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href)
- `tmfId[string]`: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IntentReport:&lt;tmfId&gt;. unique identifier. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id)
- `description[string]`: The description of the intent report. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/description](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/description)
- `validFor[object]`: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/validFor](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/validFor)
  - `startDateTime[date-time]`: Start of the time period, using IETC-RFC-3339 format
  - `endDateTime[date-time]`: End of the time period, using IETC-RFC-3339 format
- `intent[uri]`: Intent Ref (if Intent already exists) or Value (if Intent be created or its details be presented). In TMF this is a IntentRefOrValue object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:&lt;tmf id&gt;). Inline values and reference metadata (href, name, @referredType) are not kept. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/intent](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/intent)
- `name[string]`: The name of the intent report. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/name](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/name)
- `expression[*]`: An Intent expression. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/expression](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/expression)
- `creationDate[date-time]`: Date and time of the creation of this intent report. Model: [https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/creationDate](https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/creationDate)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `tmfType`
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
IntentReport:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:IntentReport:<tmfId>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - IntentReport
      description: NGSI-LD Entity type. It must be equal to 'IntentReport'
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
    tmfType:
      type: string
      description: 'Renamed from TMF ''@type'' (JSON-LD keyword). TMF class name of the instance: ''IntentReport'' or a sub-class / extension name. When sub-classing, this defines the sub-class Extensible name'
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@type
    tmfBaseType:
      type: string
      description: Renamed from TMF '@baseType' (JSON-LD keyword). When sub-classing, this defines the super-class
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@baseType
    tmfSchemaLocation:
      type: string
      description: Renamed from TMF '@schemaLocation' (JSON-LD keyword). A URI to a JSON-Schema file that defines additional attributes and relationships
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Extensible/properties/@schemaLocation
    href:
      type: string
      description: Hyperlink reference
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/href
    tmfId:
      type: string
      description: Renamed from TMF 'id' (NGSI-LD reserved term); the NGSI-LD id is urn:ngsi-ld:IntentReport:<tmfId>. unique identifier
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/Addressable/properties/id
    description:
      type: string
      description: The description of the intent report.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/description
    validFor:
      type: object
      description: A period of time, either as a deadline (endDateTime only) a startDateTime only, or both
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/validFor
      properties:
        startDateTime:
          description: Start of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
        endDateTime:
          description: End of the time period, using IETC-RFC-3339 format
          type: string
          format: date-time
          examples:
          - '1985-04-12T23:20:50.52Z'
    intent:
      type: string
      format: uri
      description: Intent Ref (if Intent already exists) or Value (if Intent be created or its details be presented). In TMF this is a IntentRefOrValue object; here the NGSI-LD id of the referenced Intent entity (urn:ngsi-ld:Intent:<tmf id>). Inline values and reference metadata (href, name, @referredType) are not kept.
      x-ngsi:
        type: Relationship
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/intent
    name:
      type: string
      description: The name of the intent report.
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/name
    expression:
      allOf:
      - '@type':
          type: string
          description: When sub-classing, this defines the sub-class Extensible name
        '@baseType':
          type: string
          description: When sub-classing, this defines the super-class
        '@schemaLocation':
          type: string
          description: A URI to a JSON-Schema file that defines additional attributes and relationships
      - iri:
          type: string
          description: Internationalized Resource Identifier of the intent Expression
      description: An Intent expression
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/expression
    creationDate:
      type: string
      format: date-time
      description: Date and time of the creation of this intent report
      x-ngsi:
        type: Property
        model: https://github.com/tmforum-apis/TMF921_Intent/blob/v5.0.0/TMF921_Intent_Management_v5.0.0.oas.yaml#/components/schemas/IntentReport/properties/creationDate
  type: object
  description: IntentReport is the mechanism to report back to Intent owner on an Intents status (TM Forum TMF921 Intent Management 5.0.0, OpenAPI component IntentReport; attribute names kept verbatim except the NGSI-LD reserved terms / JSON-LD keywords renamed with a tmf prefix (id, @type, @baseType, @schemaLocation, ...); deprecated attributes left out.)
  required:
  - id
  - type
  - tmfType
  x-version: 0.0.1
  x-model-tags: TMForum,OpenAPI,ODA,Telecom
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IntentReport/schema.json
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

#### IntentReport NGSI-v2 key-values Example

Here is an example of a IntentReport in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IntentReport:20021",
  "type": "IntentReport",
  "tmfId": "20021",
  "creationDate": "2023-10-23T00:30:01.00Z",
  "description": "An Intent report example",
  "name": "MyIntent Report",
  "expression": {
    "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-intentReport-1",
    "expressionValue": {
      "@context": {
        "voc": "https://tmforum.org/vocab/intent/v1",
        "icm": "http://tio.models.tmforum.org/tio/v3.4.0/IntentCommonModel/",
        "imo": "http://tio.models.tmforum.org/tio/v3.4.0/IntentManagmentOntology/"
      },
      "@graph": [
        {
          "@id": "_:k0",
          "http://www.w3.org/2006/time#inXSDDateTimeStamp": {
            "@type": "xsd:dateTime",
            "@value": "'2023-10-23T00:30:01.00Z'"
          }
        },
        {
          "@id": "_:k1",
          "voc:name": {
            "@type": "String",
            "@value": "Intent Report"
          }
        },
        {
          "@id": "_:k2",
          "voc:description": {
            "@type": "String",
            "@value": "report related to Intent 20011"
          }
        },
        {
          "@id": "_:k3",
          "icm:target": {
            "@type": "Intent",
            "@value": "20011"
          }
        }
      ]
    },
    "@baseType": "Expression",
    "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Common/JsonLdExpression.schema.json",
    "@type": "JsonLdExpression"
  },
  "intent": "urn:ngsi-ld:Intent:20011",
  "validFor": {
    "startDateTime": "2023-10-23T00:30:01.00Z",
    "endDateTime": "2024-10-19T23:30:00.00Z"
  },
  "tmfType": "IntentReport",
  "source": "Adapted from the example payload 'IntentReport_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
}
```

</details>

#### IntentReport NGSI-v2 normalized Example

Here is an example of a IntentReport in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IntentReport:20021",
  "type": "IntentReport",
  "tmfId": {
    "type": "Text",
    "value": "20021"
  },
  "creationDate": {
    "type": "DateTime",
    "value": "2023-10-23T00:30:01.00Z"
  },
  "description": {
    "type": "Text",
    "value": "An Intent report example"
  },
  "name": {
    "type": "Text",
    "value": "MyIntent Report"
  },
  "expression": {
    "type": "StructuredValue",
    "value": {
      "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-intentReport-1",
      "expressionValue": {
        "@context": {
          "voc": "https://tmforum.org/vocab/intent/v1",
          "icm": "http://tio.models.tmforum.org/tio/v3.4.0/IntentCommonModel/",
          "imo": "http://tio.models.tmforum.org/tio/v3.4.0/IntentManagmentOntology/"
        },
        "@graph": [
          {
            "@id": "_:k0",
            "http://www.w3.org/2006/time#inXSDDateTimeStamp": {
              "@type": "xsd:dateTime",
              "@value": "'2023-10-23T00:30:01.00Z'"
            }
          },
          {
            "@id": "_:k1",
            "voc:name": {
              "@type": "String",
              "@value": "Intent Report"
            }
          },
          {
            "@id": "_:k2",
            "voc:description": {
              "@type": "String",
              "@value": "report related to Intent 20011"
            }
          },
          {
            "@id": "_:k3",
            "icm:target": {
              "@type": "Intent",
              "@value": "20011"
            }
          }
        ]
      },
      "@baseType": "Expression",
      "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Common/JsonLdExpression.schema.json",
      "@type": "JsonLdExpression"
    }
  },
  "intent": {
    "type": "URL",
    "value": "urn:ngsi-ld:Intent:20011"
  },
  "validFor": {
    "type": "StructuredValue",
    "value": {
      "startDateTime": "2023-10-23T00:30:01.00Z",
      "endDateTime": "2024-10-19T23:30:00.00Z"
    }
  },
  "tmfType": {
    "type": "Text",
    "value": "IntentReport"
  },
  "source": {
    "type": "Text",
    "value": "Adapted from the example payload 'IntentReport_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  }
}
```

</details>

#### IntentReport NGSI-LD key-values Example

Here is an example of a IntentReport in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IntentReport:20021",
  "type": "IntentReport",
  "tmfId": "20021",
  "creationDate": "2023-10-23T00:30:01.00Z",
  "description": "An Intent report example",
  "name": "MyIntent Report",
  "expression": {
    "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-intentReport-1",
    "expressionValue": {
      "@context": {
        "voc": "https://tmforum.org/vocab/intent/v1",
        "icm": "http://tio.models.tmforum.org/tio/v3.4.0/IntentCommonModel/",
        "imo": "http://tio.models.tmforum.org/tio/v3.4.0/IntentManagmentOntology/"
      },
      "@graph": [
        {
          "@id": "_:k0",
          "http://www.w3.org/2006/time#inXSDDateTimeStamp": {
            "@type": "xsd:dateTime",
            "@value": "'2023-10-23T00:30:01.00Z'"
          }
        },
        {
          "@id": "_:k1",
          "voc:name": {
            "@type": "String",
            "@value": "Intent Report"
          }
        },
        {
          "@id": "_:k2",
          "voc:description": {
            "@type": "String",
            "@value": "report related to Intent 20011"
          }
        },
        {
          "@id": "_:k3",
          "icm:target": {
            "@type": "Intent",
            "@value": "20011"
          }
        }
      ]
    },
    "@baseType": "Expression",
    "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Common/JsonLdExpression.schema.json",
    "@type": "JsonLdExpression"
  },
  "intent": "urn:ngsi-ld:Intent:20011",
  "validFor": {
    "startDateTime": "2023-10-23T00:30:01.00Z",
    "endDateTime": "2024-10-19T23:30:00.00Z"
  },
  "tmfType": "IntentReport",
  "source": "Adapted from the example payload 'IntentReport_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IntentReport/context.jsonld"
  ]
}
```

</details>

#### IntentReport NGSI-LD normalized Example

Here is an example of a IntentReport in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:IntentReport:20021",
  "type": "IntentReport",
  "tmfId": {
    "type": "Property",
    "value": "20021"
  },
  "creationDate": {
    "type": "Property",
    "value": "2023-10-23T00:30:01.00Z"
  },
  "description": {
    "type": "Property",
    "value": "An Intent report example"
  },
  "name": {
    "type": "Property",
    "value": "MyIntent Report"
  },
  "expression": {
    "type": "Property",
    "value": {
      "iri": "https://mycsp.com:8080/tmf-api/rdfs/expression-intentReport-1",
      "expressionValue": {
        "@context": {
          "voc": "https://tmforum.org/vocab/intent/v1",
          "icm": "http://tio.models.tmforum.org/tio/v3.4.0/IntentCommonModel/",
          "imo": "http://tio.models.tmforum.org/tio/v3.4.0/IntentManagmentOntology/"
        },
        "@graph": [
          {
            "@id": "_:k0",
            "http://www.w3.org/2006/time#inXSDDateTimeStamp": {
              "@type": "xsd:dateTime",
              "@value": "'2023-10-23T00:30:01.00Z'"
            }
          },
          {
            "@id": "_:k1",
            "voc:name": {
              "@type": "String",
              "@value": "Intent Report"
            }
          },
          {
            "@id": "_:k2",
            "voc:description": {
              "@type": "String",
              "@value": "report related to Intent 20011"
            }
          },
          {
            "@id": "_:k3",
            "icm:target": {
              "@type": "Intent",
              "@value": "20011"
            }
          }
        ]
      },
      "@baseType": "Expression",
      "@schemaLocation": "https://mycsp.com:8080/tmf-api/schema/Common/JsonLdExpression.schema.json",
      "@type": "JsonLdExpression"
    }
  },
  "intent": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Intent:20011"
  },
  "validFor": {
    "type": "Property",
    "value": {
      "startDateTime": "2023-10-23T00:30:01.00Z",
      "endDateTime": "2024-10-19T23:30:00.00Z"
    }
  },
  "tmfType": {
    "type": "Property",
    "value": "IntentReport"
  },
  "source": {
    "type": "Property",
    "value": "Adapted from the example payload 'IntentReport_retrieve_example_response' of the TMF921 Intent Management 5.0.0 OpenAPI specification (TM Forum, Apache-2.0); illustrative data, not real operator data. Changes: people's names, e-mails and phone numbers replaced by fictitious ones, href/@schemaLocation URLs left out, references to entities of this candidate turned into NGSI-LD ids."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/tmforum-open-apis/models/IntentReport/context.jsonld"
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
