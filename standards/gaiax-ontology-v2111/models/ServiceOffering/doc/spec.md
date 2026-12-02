<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ServiceOffering
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/ServiceOffering. A digital service available for order. Subclass of GaiaXEntity per the Gaia-X ontology; inherited properties are documented on the GaiaXEntity model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ServiceOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `aggregationOfResources[array]`: Resources related to the entity that can exist independently of it. Links to one or more Resource entities.
- `providedBy[uri]`: The participant providing the service. Links to a LegalPerson entity.
- `dependsOn[array]`: Service offerings related to the service. Links to one or more ServiceOffering entities.
- `serviceOfferingTermsAndConditions[array]`: One or more Terms and Conditions applying to that service. Links to one or more TermsAndConditions entities.
- `servicePolicy[array]`: One or more policies expressed using a DSL (e.g., Rego or ODRL). Links to one or more AccessUsagePolicy entities.
- `dataProtectionRegime[array]`: One or more data protection regimes applying to the service offering. Controlled-vocabulary value (PersonalDataProtectionRegime), enumeration not resolved in this pass.
- `dataAccountExport[array]`: One or more methods to export data out of the service. Links to one or more DataAccountExport entities.
- `keyword[array]`: Keywords that describe/tag the service.
- `provisionType[string]`: Provision type of the service. Controlled-vocabulary value (ProvisionTypes), enumeration not resolved in this pass.
- `endpoint[uri]`: Endpoint through which the Service Offering can be accessed. Links to an Endpoint entity.
- `hostedOn[array]`: Resource(s) where the service is hosted and instantiated. Links to one or more VirtualResource or PhysicalResource entities.
- `serviceScope[string]`: Plain text describing the service scope.
- `legalDocuments[array]`: Legal documents in relation to the service or the customer. Links to one or more LegalDocument entities.
- `subContractors[array]`: Sub-contractors processing customer data. Links to one or more SubContractor entities.
- `customerInstructions[array]`: Customer instructions describing customer data guidance. Links to one or more CustomerInstructions entities.
- `dataPortability[array]`: Data portability documents describing measures. Links to one or more DataPortability entities.
- `possiblePersonalDataTransfers[array]`: Data transfer documents describing the extent of transfers. Links to one or more DataTransfer entities.
- `requiredMeasures[array]`: Technical and organizational measures. Links to one or more Measure entities.
- `cryptographicSecurityStandards[array]`: Cryptographic security standards protecting data. Controlled-vocabulary value (CryptographicSecurityStandards), enumeration not resolved in this pass.
- `providerContactInformation[uri]`: Contact information for reaching the service provider. Links to a ContactInformation entity.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `providedBy`
- `serviceOfferingTermsAndConditions`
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
ServiceOffering:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ServiceOffering
      description: NGSI-LD Entity type. It must be equal to 'ServiceOffering'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    aggregationOfResources:
      type: array
      items:
        type: string
        format: uri
      description: Resources related to the entity that can exist independently of it. Links to one or more Resource entities.
      x-ngsi:
        type: Relationship
    providedBy:
      type: string
      format: uri
      description: The participant providing the service. Links to a LegalPerson entity.
      x-ngsi:
        type: Relationship
    dependsOn:
      type: array
      items:
        type: string
        format: uri
      description: Service offerings related to the service. Links to one or more ServiceOffering entities.
      x-ngsi:
        type: Relationship
    serviceOfferingTermsAndConditions:
      type: array
      items:
        type: string
        format: uri
      description: One or more Terms and Conditions applying to that service. Links to one or more TermsAndConditions entities.
      x-ngsi:
        type: Relationship
    servicePolicy:
      type: array
      items:
        type: string
        format: uri
      description: One or more policies expressed using a DSL (e.g., Rego or ODRL). Links to one or more AccessUsagePolicy entities.
      x-ngsi:
        type: Relationship
    dataProtectionRegime:
      type: array
      items:
        type: string
      description: One or more data protection regimes applying to the service offering. Controlled-vocabulary value (PersonalDataProtectionRegime), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    dataAccountExport:
      type: array
      items:
        type: string
        format: uri
      description: One or more methods to export data out of the service. Links to one or more DataAccountExport entities.
      x-ngsi:
        type: Relationship
    keyword:
      type: array
      items:
        type: string
      description: Keywords that describe/tag the service.
      x-ngsi:
        type: Property
    provisionType:
      type: string
      description: Provision type of the service. Controlled-vocabulary value (ProvisionTypes), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    endpoint:
      type: string
      format: uri
      description: Endpoint through which the Service Offering can be accessed. Links to an Endpoint entity.
      x-ngsi:
        type: Relationship
    hostedOn:
      type: array
      items:
        type: string
        format: uri
      description: Resource(s) where the service is hosted and instantiated. Links to one or more VirtualResource or PhysicalResource entities.
      x-ngsi:
        type: Relationship
    serviceScope:
      type: string
      description: Plain text describing the service scope.
      x-ngsi:
        type: Property
    legalDocuments:
      type: array
      items:
        type: string
        format: uri
      description: Legal documents in relation to the service or the customer. Links to one or more LegalDocument entities.
      x-ngsi:
        type: Relationship
    subContractors:
      type: array
      items:
        type: string
        format: uri
      description: Sub-contractors processing customer data. Links to one or more SubContractor entities.
      x-ngsi:
        type: Relationship
    customerInstructions:
      type: array
      items:
        type: string
        format: uri
      description: Customer instructions describing customer data guidance. Links to one or more CustomerInstructions entities.
      x-ngsi:
        type: Relationship
    dataPortability:
      type: array
      items:
        type: string
        format: uri
      description: Data portability documents describing measures. Links to one or more DataPortability entities.
      x-ngsi:
        type: Relationship
    possiblePersonalDataTransfers:
      type: array
      items:
        type: string
        format: uri
      description: Data transfer documents describing the extent of transfers. Links to one or more DataTransfer entities.
      x-ngsi:
        type: Relationship
    requiredMeasures:
      type: array
      items:
        type: string
        format: uri
      description: Technical and organizational measures. Links to one or more Measure entities.
      x-ngsi:
        type: Relationship
    cryptographicSecurityStandards:
      type: array
      items:
        type: string
      description: Cryptographic security standards protecting data. Controlled-vocabulary value (CryptographicSecurityStandards), enumeration not resolved in this pass.
      x-ngsi:
        type: Property
    providerContactInformation:
      type: string
      format: uri
      description: Contact information for reaching the service provider. Links to a ContactInformation entity.
      x-ngsi:
        type: Relationship
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/ServiceOffering. A digital service available for order. Subclass of GaiaXEntity per the Gaia-X ontology; inherited properties are documented on the GaiaXEntity model and not repeated here.
  required:
  - id
  - type
  - providedBy
  - serviceOfferingTermsAndConditions
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,ServiceOffering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ServiceOffering/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ServiceOffering NGSI-v2 key-values Example

Here is an example of a ServiceOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOffering:001",
  "type": "ServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "aggregationOfResources": [
    "urn:ngsi-ld:Resource:001"
  ],
  "providedBy": "urn:ngsi-ld:LegalPerson:001",
  "dependsOn": [
    "urn:ngsi-ld:ServiceOffering:002"
  ],
  "serviceOfferingTermsAndConditions": [
    "urn:ngsi-ld:TermsAndConditions:001"
  ],
  "servicePolicy": [
    "urn:ngsi-ld:AccessUsagePolicy:001"
  ],
  "dataProtectionRegime": [
    "GDPR2016"
  ],
  "dataAccountExport": [
    "urn:ngsi-ld:DataAccountExport:001"
  ],
  "keyword": [
    "cloud",
    "storage"
  ],
  "provisionType": "on-demand",
  "endpoint": "urn:ngsi-ld:Endpoint:001",
  "hostedOn": [
    "urn:ngsi-ld:PhysicalResource:001"
  ],
  "serviceScope": "Object storage service offering across EU regions.",
  "legalDocuments": [
    "urn:ngsi-ld:LegalDocument:001"
  ],
  "subContractors": [
    "urn:ngsi-ld:SubContractor:001"
  ],
  "customerInstructions": [
    "urn:ngsi-ld:CustomerInstructions:001"
  ],
  "dataPortability": [
    "urn:ngsi-ld:DataPortability:001"
  ],
  "possiblePersonalDataTransfers": [
    "urn:ngsi-ld:DataTransfer:001"
  ],
  "requiredMeasures": [
    "urn:ngsi-ld:Measure:001"
  ],
  "cryptographicSecurityStandards": [
    "FIPS-140-2"
  ],
  "providerContactInformation": "urn:ngsi-ld:ContactInformation:001"
}
```

</details>

#### ServiceOffering NGSI-v2 normalized Example

Here is an example of a ServiceOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOffering:001",
  "type": "ServiceOffering",
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/ServiceOffering/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "aggregationOfResources": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Resource:001"
    ]
  },
  "providedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:LegalPerson:001"
  },
  "dependsOn": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ServiceOffering:002"
    ]
  },
  "serviceOfferingTermsAndConditions": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:TermsAndConditions:001"
    ]
  },
  "servicePolicy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:AccessUsagePolicy:001"
    ]
  },
  "dataProtectionRegime": {
    "type": "StructuredValue",
    "value": [
      "GDPR2016"
    ]
  },
  "dataAccountExport": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:DataAccountExport:001"
    ]
  },
  "keyword": {
    "type": "StructuredValue",
    "value": [
      "cloud",
      "storage"
    ]
  },
  "provisionType": {
    "type": "Text",
    "value": "on-demand"
  },
  "endpoint": {
    "type": "URL",
    "value": "urn:ngsi-ld:Endpoint:001"
  },
  "hostedOn": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PhysicalResource:001"
    ]
  },
  "serviceScope": {
    "type": "Text",
    "value": "Object storage service offering across EU regions."
  },
  "legalDocuments": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:LegalDocument:001"
    ]
  },
  "subContractors": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:SubContractor:001"
    ]
  },
  "customerInstructions": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:CustomerInstructions:001"
    ]
  },
  "dataPortability": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:DataPortability:001"
    ]
  },
  "possiblePersonalDataTransfers": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:DataTransfer:001"
    ]
  },
  "requiredMeasures": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Measure:001"
    ]
  },
  "cryptographicSecurityStandards": {
    "type": "StructuredValue",
    "value": [
      "FIPS-140-2"
    ]
  },
  "providerContactInformation": {
    "type": "URL",
    "value": "urn:ngsi-ld:ContactInformation:001"
  }
}
```

</details>

#### ServiceOffering NGSI-LD key-values Example

Here is an example of a ServiceOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOffering:001",
  "type": "ServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/ServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "aggregationOfResources": [
    "urn:ngsi-ld:Resource:001"
  ],
  "providedBy": "urn:ngsi-ld:LegalPerson:001",
  "dependsOn": [
    "urn:ngsi-ld:ServiceOffering:002"
  ],
  "serviceOfferingTermsAndConditions": [
    "urn:ngsi-ld:TermsAndConditions:001"
  ],
  "servicePolicy": [
    "urn:ngsi-ld:AccessUsagePolicy:001"
  ],
  "dataProtectionRegime": [
    "GDPR2016"
  ],
  "dataAccountExport": [
    "urn:ngsi-ld:DataAccountExport:001"
  ],
  "keyword": [
    "cloud",
    "storage"
  ],
  "provisionType": "on-demand",
  "endpoint": "urn:ngsi-ld:Endpoint:001",
  "hostedOn": [
    "urn:ngsi-ld:PhysicalResource:001"
  ],
  "serviceScope": "Object storage service offering across EU regions.",
  "legalDocuments": [
    "urn:ngsi-ld:LegalDocument:001"
  ],
  "subContractors": [
    "urn:ngsi-ld:SubContractor:001"
  ],
  "customerInstructions": [
    "urn:ngsi-ld:CustomerInstructions:001"
  ],
  "dataPortability": [
    "urn:ngsi-ld:DataPortability:001"
  ],
  "possiblePersonalDataTransfers": [
    "urn:ngsi-ld:DataTransfer:001"
  ],
  "requiredMeasures": [
    "urn:ngsi-ld:Measure:001"
  ],
  "cryptographicSecurityStandards": [
    "FIPS-140-2"
  ],
  "providerContactInformation": "urn:ngsi-ld:ContactInformation:001",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ServiceOffering/context.jsonld"
  ]
}
```

</details>

#### ServiceOffering NGSI-LD normalized Example

Here is an example of a ServiceOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ServiceOffering:001",
  "type": "ServiceOffering",
  "dateCreated": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2026-08-20T10:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/ServiceOffering/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "aggregationOfResources": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Resource:001"
    ]
  },
  "providedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:LegalPerson:001"
  },
  "dependsOn": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ServiceOffering:002"
    ]
  },
  "serviceOfferingTermsAndConditions": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:TermsAndConditions:001"
    ]
  },
  "servicePolicy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:AccessUsagePolicy:001"
    ]
  },
  "dataProtectionRegime": {
    "type": "Property",
    "value": [
      "GDPR2016"
    ]
  },
  "dataAccountExport": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:DataAccountExport:001"
    ]
  },
  "keyword": {
    "type": "Property",
    "value": [
      "cloud",
      "storage"
    ]
  },
  "provisionType": {
    "type": "Property",
    "value": "on-demand"
  },
  "endpoint": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Endpoint:001"
  },
  "hostedOn": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PhysicalResource:001"
    ]
  },
  "serviceScope": {
    "type": "Property",
    "value": "Object storage service offering across EU regions."
  },
  "legalDocuments": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:LegalDocument:001"
    ]
  },
  "subContractors": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:SubContractor:001"
    ]
  },
  "customerInstructions": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:CustomerInstructions:001"
    ]
  },
  "dataPortability": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:DataPortability:001"
    ]
  },
  "possiblePersonalDataTransfers": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:DataTransfer:001"
    ]
  },
  "requiredMeasures": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Measure:001"
    ]
  },
  "cryptographicSecurityStandards": {
    "type": "Property",
    "value": [
      "FIPS-140-2"
    ]
  },
  "providerContactInformation": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:ContactInformation:001"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/ServiceOffering/context.jsonld"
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
