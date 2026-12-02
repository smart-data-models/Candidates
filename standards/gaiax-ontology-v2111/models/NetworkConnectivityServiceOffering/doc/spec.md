<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: NetworkConnectivityServiceOffering
==========================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/gaiax-ontology-v2111)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://w3id.org/gaia-x/2.1.11#class/NetworkConnectivityServiceOffering. Network-level connectivity service offering (no formal definition provided by the source ontology beyond its class hierarchy position). Subclass of ConnectivityServiceOffering per the Gaia-X ontology; inherited properties are documented on the ConnectivityServiceOffering model and not repeated here.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity
- `type[string]`: NGSI-LD Entity type. It must be equal to 'NetworkConnectivityServiceOffering'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `serviceType[string]`: Type of Service Offering.
- `publicIpAddressProvisioning[string]`: Defines how public IP addresses are provided (e.g. Floating: floating IPs are supported). Controlled-vocabulary value (PublicIpAddressProvisioningTypes), enumeration not resolved in this pass.
- `ipVersion[string]`: Version of IP address supported (IPv4: only IPv4 addresses are supported; IPv6: both IPv4 and IPv6 are supported). Controlled-vocabulary value (IpVersionTypes), enumeration not resolved in this pass.
- `tenantSeparation[string]`: How compute resources of different tenants are separated. Default value: hw-virtualized. Controlled-vocabulary value (TenantSeparation), enumeration not resolved in this pass.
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
NetworkConnectivityServiceOffering:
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
      - NetworkConnectivityServiceOffering
      description: NGSI-LD Entity type. It must be equal to 'NetworkConnectivityServiceOffering'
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
    serviceType:
      type: string
      enum:
      - virtual
      - bare-metal
      - mixed
      description: Type of Service Offering.
      x-ngsi:
        type: Property
    publicIpAddressProvisioning:
      type: string
      description: 'Defines how public IP addresses are provided (e.g. Floating: floating IPs are supported). Controlled-vocabulary value (PublicIpAddressProvisioningTypes), enumeration not resolved in this pass.'
      x-ngsi:
        type: Property
    ipVersion:
      type: string
      description: 'Version of IP address supported (IPv4: only IPv4 addresses are supported; IPv6: both IPv4 and IPv6 are supported). Controlled-vocabulary value (IpVersionTypes), enumeration not resolved in this pass.'
      x-ngsi:
        type: Property
    tenantSeparation:
      type: string
      description: 'How compute resources of different tenants are separated. Default value: hw-virtualized. Controlled-vocabulary value (TenantSeparation), enumeration not resolved in this pass.'
      x-ngsi:
        type: Property
  type: object
  description: https://w3id.org/gaia-x/2.1.11#class/NetworkConnectivityServiceOffering. Network-level connectivity service offering (no formal definition provided by the source ontology beyond its class hierarchy position). Subclass of ConnectivityServiceOffering per the Gaia-X ontology; inherited properties are documented on the ConnectivityServiceOffering model and not repeated here.
  required:
  - id
  - type
  x-version: 0.0.1
  x-model-tags: GaiaX,Ontology,Network,ServiceOffering
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/NetworkConnectivityServiceOffering/schema.json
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

#### NetworkConnectivityServiceOffering NGSI-v2 key-values Example

Here is an example of a NetworkConnectivityServiceOffering in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetworkConnectivityServiceOffering:001",
  "type": "NetworkConnectivityServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/NetworkConnectivityServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "serviceType": "virtual",
  "publicIpAddressProvisioning": "Floating",
  "ipVersion": "IPv6",
  "tenantSeparation": "hw-virtualized"
}
```

</details>

#### NetworkConnectivityServiceOffering NGSI-v2 normalized Example

Here is an example of a NetworkConnectivityServiceOffering in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetworkConnectivityServiceOffering:001",
  "type": "NetworkConnectivityServiceOffering",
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
    "value": "https://docs.gaia-x.eu/ontology/v2111/classes/NetworkConnectivityServiceOffering/"
  },
  "dataProvider": {
    "type": "Text",
    "value": "Gaia-X AISBL"
  },
  "serviceType": {
    "type": "Text",
    "value": "virtual"
  },
  "publicIpAddressProvisioning": {
    "type": "Text",
    "value": "Floating"
  },
  "ipVersion": {
    "type": "Text",
    "value": "IPv6"
  },
  "tenantSeparation": {
    "type": "Text",
    "value": "hw-virtualized"
  }
}
```

</details>

#### NetworkConnectivityServiceOffering NGSI-LD key-values Example

Here is an example of a NetworkConnectivityServiceOffering in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetworkConnectivityServiceOffering:001",
  "type": "NetworkConnectivityServiceOffering",
  "dateCreated": "2026-08-20T10:00:00Z",
  "dateModified": "2026-08-20T10:00:00Z",
  "source": "https://docs.gaia-x.eu/ontology/v2111/classes/NetworkConnectivityServiceOffering/",
  "dataProvider": "Gaia-X AISBL",
  "serviceType": "virtual",
  "publicIpAddressProvisioning": "Floating",
  "ipVersion": "IPv6",
  "tenantSeparation": "hw-virtualized",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/NetworkConnectivityServiceOffering/context.jsonld"
  ]
}
```

</details>

#### NetworkConnectivityServiceOffering NGSI-LD normalized Example

Here is an example of a NetworkConnectivityServiceOffering in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:NetworkConnectivityServiceOffering:001",
  "type": "NetworkConnectivityServiceOffering",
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
    "object": "https://docs.gaia-x.eu/ontology/v2111/classes/NetworkConnectivityServiceOffering/"
  },
  "dataProvider": {
    "type": "Property",
    "value": "Gaia-X AISBL"
  },
  "serviceType": {
    "type": "Property",
    "value": "virtual"
  },
  "publicIpAddressProvisioning": {
    "type": "Property",
    "value": "Floating"
  },
  "ipVersion": {
    "type": "Property",
    "value": "IPv6"
  },
  "tenantSeparation": {
    "type": "Property",
    "value": "hw-virtualized"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gaiax-ontology-v2111/models/NetworkConnectivityServiceOffering/context.jsonld"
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
