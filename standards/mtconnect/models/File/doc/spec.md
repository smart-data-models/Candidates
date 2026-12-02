<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: File
============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **AbstractFile type that provides information about the File instance and its URL. (MTConnect 2.8, SysML model class File; JSON Schema MTConnectAssets_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity, urn:ngsi-ld:File:&lt;...&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'File'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `assetId[string]`: Unique identifier for an Asset. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#assetId](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#assetId)
- `deviceUuid[string]`: Associated piece of equipment's UUID that supplied the Asset's data. It references to Device::uuid defined in Device Information Model. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#deviceUuid](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#deviceUuid)
- `removed[boolean]`: Indicator that the Asset has been removed from the piece of equipment. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#removed](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#removed)
- `timestamp[date-time]`: Time the Asset data was last modified. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#timestamp](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#timestamp)
- `hash[string]`: Condensed message digest from a secure one-way hash function. FIPS PUB 180-4. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#hash](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#hash)
- `Description[string]`: Textual description for Asset. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#Description](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#Description)
- `model[string]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#model.](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#model.)
- `serialNumber[string]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#serialNumber.](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#serialNumber.)
- `station[string]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#station.](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#station.)
- `name[string]`: Name of the file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#name](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#name)
- `mediaType[string]`: Mime type of the file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#mediaType](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#mediaType)
- `applicationCategory[string]`: Category of application that will use this file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#applicationCategory](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#applicationCategory)
- `applicationType[string]`: Type of application that will use this file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#applicationType](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#applicationType)
- `size[integer]`: Size of the file in bytes. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#size](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#size)
- `versionId[string]`: Version identifier of the file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#versionId](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#versionId)
- `state[string]`: State of the file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#state](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#state)
- `Signature[string]`: Secure hash of the file. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#Signature](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#Signature)
- `PublicKey[string]`: Public key used to verify the signature. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#PublicKey](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#PublicKey)
- `CreationTime[date-time]`: Time the file was created. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#CreationTime](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#CreationTime)
- `ModificationTime[date-time]`: Time the file was modified. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#ModificationTime](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#ModificationTime)
- `FileLocation[object]`: URL reference to the file location. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/FileLocation/](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/FileLocation/)
  - `href[string]`: URL reference to the file. href is of type xlink:href from the W3C XLink specification.
  - `xlink:type[string]`: Type of href for the xlink href type. MUST be locator referring to a URL .
- `manufacturers[array]`: . Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#manufacturers.](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#manufacturers.)
- `Destinations[object]`: Destination entities: target Devices for this File. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#hasDestination](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#hasDestination)
  - `Destination[array]`
- `FileProperties[object]`: FileProperty entities: key-value metadata about the File. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/AbstractFile/#hasFileProperty](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/AbstractFile/#hasFileProperty)
  - `FileProperty[array]`
- `FileComments[object]`: FileComment entities: remarks for human interpretation associated with the File. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/AbstractFile/#hasFileComment](https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/AbstractFile/#hasFileComment)
  - `FileComment[array]`
- `isAssetOf[uri]`: Device that supplied the data of this Asset (the Device whose uuid is deviceUuid). Reference to a Device entity. Model: [https://model.mtconnect.org/Version2.8/AssetInformationModel/Asset/#isAssetOf](https://model.mtconnect.org/Version2.8/AssetInformationModel/Asset/#isAssetOf)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `CreationTime`
- `FileLocation`
- `applicationCategory`
- `applicationType`
- `assetId`
- `id`
- `mediaType`
- `name`
- `size`
- `state`
- `timestamp`
- `type`
- `versionId`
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
File:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity, urn:ngsi-ld:File:<...>.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - File
      description: NGSI-LD Entity type. It must be equal to 'File'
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
    assetId:
      description: Unique identifier for an Asset.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#assetId
      type: string
    deviceUuid:
      description: Associated piece of equipment's UUID that supplied the Asset's data. It references to Device::uuid defined in Device Information Model.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#deviceUuid
      type: string
    removed:
      description: Indicator that the Asset has been removed from the piece of equipment.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#removed
      type: boolean
    timestamp:
      description: Time the Asset data was last modified.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#timestamp
      type: string
      format: date-time
    hash:
      description: Condensed message digest from a secure one-way hash function. FIPS PUB 180-4
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#hash
      type: string
    Description:
      description: Textual description for Asset.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#Description
      type: string
    model:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#model.
      type: string
    serialNumber:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#serialNumber.
      type: string
    station:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#station.
      type: string
    name:
      description: Name of the file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#name
      type: string
    mediaType:
      description: Mime type of the file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#mediaType
      type: string
    applicationCategory:
      description: Category of application that will use this file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#applicationCategory
      type: string
      oneOf:
      - type: string
        enum:
        - ASSEMBLY
        - DEVICE
        - HANDLING
        - MAINTENANCE
        - PART
        - PROCESS
        - INSPECTION
        - SETUP
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    applicationType:
      description: Type of application that will use this file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#applicationType
      type: string
      oneOf:
      - type: string
        enum:
        - DESIGN
        - DATA
        - DOCUMENTATION
        - INSTRUCTIONS
        - LOG
        - PRODUCTION_PROGRAM
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    size:
      description: Size of the file in bytes
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#size
        units: byte
      type: integer
    versionId:
      description: Version identifier of the file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#versionId
      type: string
    state:
      description: State of the file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#state
      type: string
      oneOf:
      - type: string
        enum:
        - EXPERIMENTAL
        - PRODUCTION
        - REVISION
      - type: string
        pattern: ^[a-ln-zA-LN-Z]:[A-Z_][A-Z0-9_]*$
    Signature:
      description: Secure hash of the file.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#Signature
      type: string
    PublicKey:
      description: Public key used to verify the signature.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#PublicKey
      type: string
    CreationTime:
      description: Time the file was created.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#CreationTime
      type: string
      format: date-time
    ModificationTime:
      description: Time the file was modified.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#ModificationTime
      type: string
      format: date-time
    FileLocation:
      type: object
      description: URL reference to the file location.
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/FileLocation/
      properties:
        href:
          type: string
          description: URL reference to the file. href is of type xlink:href from the W3C XLink specification.
        xlink:type:
          type: string
          description: Type of href for the xlink href type. MUST be locator referring to a URL .
      required:
      - href
      additionalProperties: false
    manufacturers:
      description: ''
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#manufacturers.
      type: array
      items:
        type: string
    Destinations:
      description: 'Destination entities: target Devices for this File.'
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/File/#hasDestination
      type: object
      properties:
        Destination:
          type: array
          items:
            type: object
            description: Reference to the target Device for this File.
            properties:
              deviceUuid:
                type: string
                description: Uuid of the target device or application.
            required:
            - deviceUuid
            additionalProperties: false
      additionalProperties: false
    FileProperties:
      description: 'FileProperty entities: key-value metadata about the File.'
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/AbstractFile/#hasFileProperty
      type: object
      properties:
        FileProperty:
          type: array
          items:
            type: object
            description: Key-value pair providing additional metadata about a File.
            properties:
              name:
                type: string
                description: Name of the FileProperty.
              value:
                type: string
                description: The value of the FileProperty.
            required:
            - name
            - value
            additionalProperties: false
      additionalProperties: false
    FileComments:
      description: 'FileComment entities: remarks for human interpretation associated with the File.'
      x-ngsi:
        type: Property
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Files/AbstractFile/#hasFileComment
      type: object
      properties:
        FileComment:
          type: array
          items:
            type: object
            description: Remark or interpretation for human interpretation associated with a File or FileArchetype.
            properties:
              timestamp:
                type: string
                description: Time the comment was made.
              value:
                type: string
                description: Text of the comment about the file.
            required:
            - timestamp
            - value
            additionalProperties: false
      additionalProperties: false
    isAssetOf:
      type: string
      format: uri
      description: Device that supplied the data of this Asset (the Device whose uuid is deviceUuid). Reference to a Device entity.
      x-ngsi:
        type: Relationship
        model: https://model.mtconnect.org/Version2.8/AssetInformationModel/Asset/#isAssetOf
  type: object
  description: AbstractFile type that provides information about the File instance and its URL. (MTConnect 2.8, SysML model class File; JSON Schema MTConnectAssets_2.8.schema.json; property names kept verbatim, deprecated properties and codes left out.)
  required:
  - id
  - type
  - assetId
  - timestamp
  - name
  - mediaType
  - applicationCategory
  - applicationType
  - size
  - versionId
  - state
  - CreationTime
  - FileLocation
  x-version: 0.0.1
  x-model-tags: MTConnect,Manufacturing,MachineTool,Industry40,Asset,File
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/File/schema.json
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

#### File NGSI-v2 key-values Example

Here is an example of a File in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:File:O1234-bracket-rev3",
  "type": "File",
  "assetId": "O1234-bracket-rev3",
  "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "timestamp": "2026-11-12T16:20:00Z",
  "name": "O1234.nc",
  "mediaType": "text/plain",
  "applicationCategory": "PART",
  "applicationType": "PRODUCTION_PROGRAM",
  "size": 48213,
  "versionId": "rev3",
  "state": "PRODUCTION",
  "CreationTime": "2026-11-10T11:05:00Z",
  "ModificationTime": "2026-11-12T16:18:41Z",
  "FileLocation": {
    "href": "https://files.example.com/programs/O1234.nc"
  },
  "Destinations": {
    "Destination": [
      {
        "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
      }
    ]
  },
  "FileProperties": {
    "FileProperty": [
      {
        "name": "PartNumber",
        "value": "BRK-2207"
      }
    ]
  },
  "FileComments": {
    "FileComment": [
      {
        "timestamp": "2026-11-12T16:18:41Z",
        "value": "Finishing feed reduced on pocket 2."
      }
    ]
  },
  "isAssetOf": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
}
```

</details>

#### File NGSI-v2 normalized Example

Here is an example of a File in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:File:O1234-bracket-rev3",
  "type": "File",
  "assetId": {
    "type": "Text",
    "value": "O1234-bracket-rev3"
  },
  "deviceUuid": {
    "type": "Text",
    "value": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "timestamp": {
    "type": "DateTime",
    "value": "2026-11-12T16:20:00Z"
  },
  "name": {
    "type": "Text",
    "value": "O1234.nc"
  },
  "mediaType": {
    "type": "Text",
    "value": "text/plain"
  },
  "applicationCategory": {
    "type": "Text",
    "value": "PART"
  },
  "applicationType": {
    "type": "Text",
    "value": "PRODUCTION_PROGRAM"
  },
  "size": {
    "type": "Number",
    "value": 48213
  },
  "versionId": {
    "type": "Text",
    "value": "rev3"
  },
  "state": {
    "type": "Text",
    "value": "PRODUCTION"
  },
  "CreationTime": {
    "type": "DateTime",
    "value": "2026-11-10T11:05:00Z"
  },
  "ModificationTime": {
    "type": "DateTime",
    "value": "2026-11-12T16:18:41Z"
  },
  "FileLocation": {
    "type": "StructuredValue",
    "value": {
      "href": "https://files.example.com/programs/O1234.nc"
    }
  },
  "Destinations": {
    "type": "StructuredValue",
    "value": {
      "Destination": [
        {
          "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
        }
      ]
    }
  },
  "FileProperties": {
    "type": "StructuredValue",
    "value": {
      "FileProperty": [
        {
          "name": "PartNumber",
          "value": "BRK-2207"
        }
      ]
    }
  },
  "FileComments": {
    "type": "StructuredValue",
    "value": {
      "FileComment": [
        {
          "timestamp": "2026-11-12T16:18:41Z",
          "value": "Finishing feed reduced on pocket 2."
        }
      ]
    }
  },
  "isAssetOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  }
}
```

</details>

#### File NGSI-LD key-values Example

Here is an example of a File in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:File:O1234-bracket-rev3",
  "type": "File",
  "assetId": "O1234-bracket-rev3",
  "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "timestamp": "2026-11-12T16:20:00Z",
  "name": "O1234.nc",
  "mediaType": "text/plain",
  "applicationCategory": "PART",
  "applicationType": "PRODUCTION_PROGRAM",
  "size": 48213,
  "versionId": "rev3",
  "state": "PRODUCTION",
  "CreationTime": "2026-11-10T11:05:00Z",
  "ModificationTime": "2026-11-12T16:18:41Z",
  "FileLocation": {
    "href": "https://files.example.com/programs/O1234.nc"
  },
  "Destinations": {
    "Destination": [
      {
        "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
      }
    ]
  },
  "FileProperties": {
    "FileProperty": [
      {
        "name": "PartNumber",
        "value": "BRK-2207"
      }
    ]
  },
  "FileComments": {
    "FileComment": [
      {
        "timestamp": "2026-11-12T16:18:41Z",
        "value": "Finishing feed reduced on pocket 2."
      }
    ]
  },
  "isAssetOf": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701",
  "source": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/File/context.jsonld"
  ]
}
```

</details>

#### File NGSI-LD normalized Example

Here is an example of a File in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:File:O1234-bracket-rev3",
  "type": "File",
  "assetId": {
    "type": "Property",
    "value": "O1234-bracket-rev3"
  },
  "deviceUuid": {
    "type": "Property",
    "value": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "timestamp": {
    "type": "Property",
    "value": "2026-11-12T16:20:00Z"
  },
  "name": {
    "type": "Property",
    "value": "O1234.nc"
  },
  "mediaType": {
    "type": "Property",
    "value": "text/plain"
  },
  "applicationCategory": {
    "type": "Property",
    "value": "PART"
  },
  "applicationType": {
    "type": "Property",
    "value": "PRODUCTION_PROGRAM"
  },
  "size": {
    "type": "Property",
    "value": 48213
  },
  "versionId": {
    "type": "Property",
    "value": "rev3"
  },
  "state": {
    "type": "Property",
    "value": "PRODUCTION"
  },
  "CreationTime": {
    "type": "Property",
    "value": "2026-11-10T11:05:00Z"
  },
  "ModificationTime": {
    "type": "Property",
    "value": "2026-11-12T16:18:41Z"
  },
  "FileLocation": {
    "type": "Property",
    "value": {
      "href": "https://files.example.com/programs/O1234.nc"
    }
  },
  "Destinations": {
    "type": "Property",
    "value": {
      "Destination": [
        {
          "deviceUuid": "3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
        }
      ]
    }
  },
  "FileProperties": {
    "type": "Property",
    "value": {
      "FileProperty": [
        {
          "name": "PartNumber",
          "value": "BRK-2207"
        }
      ]
    }
  },
  "FileComments": {
    "type": "Property",
    "value": {
      "FileComment": [
        {
          "timestamp": "2026-11-12T16:18:41Z",
          "value": "Finishing feed reduced on pocket 2."
        }
      ]
    }
  },
  "isAssetOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Device:3f6e2b9a-0c41-4d7e-a5b8-91c2d4e6f701"
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (no openly licensed MTConnect agent data was found; the public demo agent at demo.mtconnect.org states no licence for its data). It describes a fictitious 3-axis vertical machining centre. Structure: MTConnect 2.8, MTConnect schemas Apache-2.0, AMT - The Association For Manufacturing Technology."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/mtconnect/models/File/context.jsonld"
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
